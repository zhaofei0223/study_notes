"""
selftest.py —— 离线自测，不需要 API key，直接 python agent_demo/selftest.py

覆盖 Agent 的关键路径：工具执行、危险确认（批准/拒绝/EOF）、越权拦截、
参数错误回喂、轮次上限。用来证明主循环的行为符合 README 的描述。
"""

from __future__ import annotations

import builtins
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import tools                                    # noqa: E402
from agent import Agent                         # noqa: E402
from llm import MockLLM                         # noqa: E402

RESULTS: list[tuple[str, bool, str]] = []


def check(name: str, cond: bool, detail: str = "") -> None:
    RESULTS.append((name, bool(cond), detail))
    print(f"[{'PASS' if cond else 'FAIL'}] {name}" + (f"  <- {detail}" if detail and not cond else ""))


def feed_input(answers: list[str]):
    """把 input() 换成脚本化的回答，模拟人工按键。"""
    real = builtins.input
    queue = list(answers)

    def fake(_prompt=""):
        return queue.pop(0) if queue else "n"
    builtins.input = fake
    return real


def capture(fn, *a, **kw):
    buf = io.StringIO()
    old, sys.stdout = sys.stdout, buf
    try:
        out = fn(*a, **kw)
    finally:
        sys.stdout = old
    return out, buf.getvalue()


def main() -> int:
    # 1. schema 形状正确（真实 API 就靠这个）
    s = tools.openai_schemas()
    names = [x["function"]["name"] for x in s]
    check("schema 数量与注册表一致", len(s) == len(tools.REGISTRY), f"{len(s)} vs {len(tools.REGISTRY)}")
    check("schema 是 OpenAI tools 形状",
          all(x["type"] == "function" and {"name", "description", "parameters"} <= set(x["function"])
              for x in s))
    check("calculator 可执行", tools.execute("calculator", {"expression": "2**10 + 3*7"}) == "1045")

    # 2. 越权路径必须被拦
    r = tools.execute("read_file", {"path": "../../Windows/win.ini"})
    check("越权路径被拦截", r.startswith("ERROR") and "越权" in r, r)

    # 3. 未知工具 / 错误参数 -> 回喂 ERROR 而不是崩溃
    check("未知工具回喂 ERROR", "ERROR" in tools.execute("nope", {}))
    check("错误参数回喂 ERROR", "ERROR" in tools.execute("calculator", {"expr": "1+1"}))
    check("calculator 拒绝非算术表达式", "ERROR" in tools.execute("calculator", {"expression": "__import__('os')"}))

    # 4. 人工确认：批准 / 拒绝 / 非交互 EOF
    a = Agent(MockLLM(), auto_approve=False, verbose=False)
    real = feed_input(["y"])
    check("确认 y -> 允许", a._ask_user("write_file", {"path": "x", "content": "y"}) is True)
    feed_input(["n"])
    check("确认 n -> 拒绝", a._ask_user("write_file", {"path": "x", "content": "y"}) is False)
    feed_input(["a"])
    check("确认 a -> 允许并记住", a._ask_user("run_python", {"code": "print(1)"}) is True)
    check("a 之后同工具不再问", "run_python" in a.approved_cache)
    builtins.input = real

    def raise_eof(_prompt=""):
        raise EOFError

    builtins.input = raise_eof                    # 模拟非交互/管道关闭
    check("非交互 EOF -> 一律拒绝", Agent(MockLLM(), verbose=False)._ask_user("delete_file", {}) is False)
    builtins.input = real
    check("安全工具不弹确认", a._need_approval("list_dir") is False
          and a._need_approval("delete_file") is True)

    # 5. 端到端：自动批准跑完默认任务
    out, log = capture(lambda: Agent(MockLLM(), max_turns=8, auto_approve=True, verbose=True).run(
        "先看看 workspace 里有什么，再写 greeting.txt，最后读回来确认"))
    check("端到端默认任务收敛", "任务完成" in out, out[:120])
    check("轮数 > 1 说明确实走了循环", "第 2/" in log and "第 3/" in log)

    ag = Agent(MockLLM(), auto_approve=True, verbose=False)
    ag.run("先看看 workspace 里有什么，再写 greeting.txt，最后读回来确认")
    tool_msgs = [m for m in ag.history if m["role"] == "tool"]
    asst_msgs = [m for m in ag.history if m["role"] == "assistant"]
    check("每条 tool 消息都有 tool_call_id", all(m.get("tool_call_id") for m in tool_msgs))
    check("tool_call_id 与 assistant 的调用一一对应",
          sorted(m["tool_call_id"] for m in tool_msgs)
          == sorted(c["id"] for m in asst_msgs for c in (m.get("tool_calls") or [])))
    check("assistant 历史保留了 tool_calls",
          any(m.get("tool_calls") for m in asst_msgs))
    check("对话最终落在 assistant 文本上", asst_msgs[-1].get("tool_calls") is None)

    # 6. 端到端：用户拒绝 -> Agent 立刻停手
    real = feed_input(["n"])
    out2, _ = capture(lambda: Agent(MockLLM(), verbose=False).run(
        "先看看 workspace 里有什么，再写 greeting.txt，最后读回来确认"))
    builtins.input = real
    check("被拒后 Agent 停手不绕过", "拒绝" in out2, out2[:120])

    # 7. 轮次上限 -> 强制收尾且不再请求工具
    ag3 = Agent(MockLLM(), max_turns=1, auto_approve=True, verbose=False)
    out3, _ = capture(lambda: ag3.run("先看看 workspace 里有什么，再写 greeting.txt，最后读回来确认"))
    check("轮次上限触发强制收尾", "轮次用光" in out3, out3[:120])
    check("收尾时不带 tools（模型无从再调工具）",
          ag3.history[-1]["role"] == "assistant" and not ag3.history[-1].get("tool_calls"))

    # 8. 并行工具调用：一轮多个 call 也要逐个执行
    class MultiCallLLM(MockLLM):
        def chat(self, messages, tools_):
            done = sum(1 for m in messages if m.get("role") == "tool")
            if done == 0:
                return {"role": "assistant", "content": "一次调两个",
                        "tool_calls": [{"id": f"c{i}", "type": "function",
                                        "function": {"name": "calculator",
                                                     "arguments": json.dumps({"expression": e})}}
                                       for i, e in enumerate(["1+1", "3*3"])]}
            return {"role": "assistant", "content": "结束", "tool_calls": None}

    ag4 = Agent(MultiCallLLM(), auto_approve=True, verbose=False)
    capture(lambda: ag4.run("并行测试"))
    got = [m["content"] for m in ag4.history if m["role"] == "tool"]
    check("一轮多个 tool_calls 全部执行", got == ["2", "9"], str(got))

    bad = sum(1 for _, ok, _ in RESULTS if not ok)
    print(f"\n合计 {len(RESULTS)} 项，失败 {bad} 项")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())