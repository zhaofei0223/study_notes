"""
tools.py —— Agent 的"手"。

一个工具 = 三样东西：
  1) JSON Schema 描述（喂给模型，模型照着它生成参数）
  2) 真正的 Python 函数
  3) 元信息：危险不危险（决定要不要人工确认）

重要约定：工具函数永远 return 字符串，出错也 return "ERROR: ..."。
返回值要原样塞回对话给模型看，模型看到 ERROR 才有机会自己纠错；
抛异常只会让整个进程挂掉。
"""

from __future__ import annotations

import ast
import json
import operator
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

# 所有文件操作限制在这个目录内 —— 演示"沙箱边界"这个概念
ROOT = Path(__file__).resolve().parent / "workspace"


def _safe(path_str: str) -> Path:
    """把模型给的路径限制在 workspace 内，防越权（prompt injection 的防线之一）."""
    ROOT.mkdir(parents=True, exist_ok=True)
    # 归一化：模型很爱写 "workspace/xxx" 或 "./xxx"，这里都当成相对 ROOT
    s = str(path_str).strip().replace("\\", "/")
    while s.startswith("./"):
        s = s[2:]
    if s == "workspace":
        s = "."
    elif s.startswith("workspace/"):
        s = s[len("workspace/"):]
    p = Path(s)
    p = (ROOT / p).resolve() if not p.is_absolute() else p.resolve()
    if p != ROOT and ROOT not in p.parents:
        raise ValueError(f"越权路径，只允许操作 {ROOT} 之内: {path_str}")
    return p


# ------------------------- 具体工具实现 -------------------------
def tool_list_dir(path: str = ".") -> str:
    p = _safe(path)
    if not p.exists():
        return f"ERROR: 路径不存在: {path}"
    if p.is_file():
        return f"ERROR: 是文件不是目录: {path}"
    items = []
    for c in sorted(p.iterdir(), key=lambda x: (x.is_file(), x.name.lower())):
        items.append(f"{c.name}/" if c.is_dir() else f"{c.name} ({c.stat().st_size}B)")
    return "\n".join(items) if items else "(空目录)"


def tool_read_file(path: str) -> str:
    p = _safe(path)
    if not p.is_file():
        return f"ERROR: 文件不存在: {path}"
    text = p.read_text(encoding="utf-8", errors="replace")
    if len(text) > 2000:
        return text[:2000] + f"\n...[已截断，总长 {len(text)} 字符]"
    return text


def tool_write_file(path: str, content: str) -> str:
    p = _safe(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return f"OK 已写入 {path} ({len(content.encode('utf-8'))} 字节)"


def tool_delete_file(path: str) -> str:
    p = _safe(path)
    if not p.exists():
        return f"ERROR: 文件不存在: {path}"
    p.unlink()
    return f"OK 已删除 {path}"


_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
        ast.Div: operator.truediv, ast.Pow: operator.pow, ast.Mod: operator.mod,
        ast.USub: operator.neg}


def _safe_eval(node):
    """只允许数字与四则运算的 AST 求值（对比 run_python 的全权限）."""
    if isinstance(node, ast.Expression):
        return _safe_eval(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_safe_eval(node.left), _safe_eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_safe_eval(node.operand))
    raise ValueError("不支持的表达式")


def tool_calculator(expression: str) -> str:
    try:
        return str(_safe_eval(ast.parse(expression.strip(), mode="eval")))
    except Exception as e:
        return f"ERROR: 算不了 ({e})"


def tool_run_python(code: str, timeout: int = 10) -> str:
    """真正的"核按钮"：任意代码执行，默认必须人工确认。"""
    try:
        r = subprocess.run([sys.executable, "-c", code], capture_output=True,
                           text=True, timeout=int(timeout),
                           encoding="utf-8", errors="replace")
        out = (r.stdout or "") + (("--- stderr ---\n" + r.stderr) if r.stderr else "")
        return out.strip() or "(无输出)"
    except subprocess.TimeoutExpired:
        return f"ERROR: 超时 {timeout}s"
    except Exception as e:
        return f"ERROR: {e}"


# ------------------------- 注册表 -------------------------
@dataclass
class Tool:
    name: str
    func: object
    description: str
    parameters: dict = field(default_factory=dict)
    requires_approval: bool = False     # 危险 -> 需要人工确认


REGISTRY: dict[str, Tool] = {}


def register(tool: Tool) -> None:
    REGISTRY[tool.name] = tool


register(Tool("list_dir", tool_list_dir, "列出目录下的文件和子目录", {
    "type": "object",
    "properties": {"path": {"type": "string",
                            "description": "相对 workspace 的目录路径，默认 ."}},
}))
register(Tool("read_file", tool_read_file, "读取文本文件内容（UTF-8，超长截断）", {
    "type": "object",
    "properties": {"path": {"type": "string"}},
    "required": ["path"],
}))
register(Tool("write_file", tool_write_file, "创建或覆盖写入文本文件", {
    "type": "object",
    "properties": {"path": {"type": "string"}, "content": {"type": "string"}},
    "required": ["path", "content"],
}, requires_approval=True))
register(Tool("delete_file", tool_delete_file, "删除一个文件（不可撤销）", {
    "type": "object",
    "properties": {"path": {"type": "string"}},
    "required": ["path"],
}, requires_approval=True))
register(Tool("calculator", tool_calculator, "计算算术表达式，如 2**10 + 3*7", {
    "type": "object",
    "properties": {"expression": {"type": "string"}},
    "required": ["expression"],
}))
register(Tool("run_python", tool_run_python, "执行任意 Python 代码，返回 stdout/stderr", {
    "type": "object",
    "properties": {"code": {"type": "string"},
                   "timeout": {"type": "integer", "description": "秒，默认 10"}},
    "required": ["code"],
}, requires_approval=True))


# ------------------------- 给模型的 schema -------------------------
def openai_schemas() -> list[dict]:
    """转成 OpenAI tools 字段要求的形状。"""
    return [{
        "type": "function",
        "function": {
            "name": t.name,
            "description": t.description,
            "parameters": {**t.parameters, "additionalProperties": False},
        },
    } for t in REGISTRY.values()]


def execute(name: str, args: dict) -> str:
    """统一执行入口：任何异常都变成字符串，绝不外抛。"""
    tool = REGISTRY.get(name)
    if tool is None:
        return f"ERROR: 未知工具 {name}，可用: {list(REGISTRY)}"
    if not isinstance(args, dict):
        return "ERROR: 参数必须是 JSON 对象"
    try:
        return str(tool.func(**args))
    except TypeError as e:
        # 参数名/个数不对：把错误回喂，模型下一轮通常能自己改对
        return (f"ERROR: 参数错误 ({e})。该工具接受的参数: "
                f"{list(tool.parameters.get('properties', {}))}")
    except Exception as e:
        return f"ERROR: {type(e).__name__}: {e}"


if __name__ == "__main__":
    print(json.dumps(openai_schemas(), ensure_ascii=False, indent=2))
    print("calculator ->", execute("calculator", {"expression": "2**10 + 3*7"}))
    print("越权测试 ->", execute("read_file", {"path": "../../Windows/win.ini"}))