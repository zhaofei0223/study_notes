"""
llm.py —— 把"调用大模型"封成一个统一接口。

统一约定：任何 LLM 对象都实现
    llm.chat(messages, tools) -> dict
返回的 assistant 消息形状与 OpenAI 完全一致：
    {"role": "assistant", "content": str|None, "tool_calls": [..]|None}

主循环只认这个形状，所以换模型/换厂商/换成假模型都不用改 agent.py
——这就是 provider 抽象层。
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request


# ----------------------------------------------------------------------
# 1) 真实模型：OpenAI 兼容的 /chat/completions（含 function calling）
#    只用标准库 urllib，不需要 pip install openai
# ----------------------------------------------------------------------
class OpenAICompatLLM:
    """兼容 OpenAI / DeepSeek / Qwen(dashscope) / Kimi / vLLM / Ollama 等."""

    def __init__(self, base_url: str, api_key: str, model: str,
                 temperature: float = 0.0, timeout: int = 90):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.model = model
        self.temperature = temperature
        self.timeout = timeout
        self.call_count = 0          # 统计 LLM 调用次数，方便观察循环

    def chat(self, messages: list[dict], tools: list[dict]) -> dict:
        url = self.base_url + "/chat/completions"
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": self.temperature,
        }
        if tools:
            # 这两个字段就是 function calling / tool use 的开关
            payload["tools"] = tools
            payload["tool_choice"] = "auto"
            # 注意：部分国产网关字段名不同（tools 叫 plugins / 不支持
            # parallel_tool_calls）。接不进模型时先打印 payload 排查。

        req = urllib.request.Request(
            url,
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json",
                     "Authorization": "Bearer " + self.api_key},
            method="POST",
        )

        self.call_count += 1
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                raw = resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            # 服务端报错也当成"一次普通观察"回喂给模型，让它自己调整，
            # 而不是整个进程崩掉 —— Agent 健壮性的常见手法。
            return {"role": "assistant",
                    "content": f"[LLM HTTP {e.code}] {e.read().decode('utf-8','replace')[:400]}",
                    "tool_calls": None}
        except Exception as e:                        # 网络不通 / 超时
            return {"role": "assistant",
                    "content": f"[LLM 网络错误] {e}", "tool_calls": None}

        msg = json.loads(raw)["choices"][0]["message"]
        # 有些实现返回 tool_calls: []，统一成 None 方便主循环判断
        if not msg.get("tool_calls"):
            msg["tool_calls"] = None
        return msg


# ----------------------------------------------------------------------
# 2) 假模型：无网络、无 key，用脚本模拟"模型会先调工具再回答"
#    作用：没有 API 也能看清 Agent 循环到底怎么转。
# ----------------------------------------------------------------------
class MockLLM:
    """按关键词生成一条固定的工具调用计划，逐步演给主循环看."""

    def __init__(self, verbose: bool = True):
        self.verbose = verbose
        self.call_count = 0

    def _plan(self, goal: str) -> list[dict]:
        """根据 goal 里的关键词决定要调哪些工具（这就是"假智能"）."""
        if any(k in goal for k in ("删", "delete", "移除")):
            return [
                {"name": "list_dir", "arguments": {"path": "workspace"}},
                {"name": "delete_file",
                 "arguments": {"path": "workspace/scratch.txt"}},
            ]
        # 注意顺序：先判"代码/python"，否则"帮我算"这类词会先命中 calculator
        if "python" in goal.lower() or "代码" in goal or "run_python" in goal:
            return [{"name": "run_python",
                     "arguments": {"code": "print(sum(range(101)))"}}]
        if any(k in goal for k in ("算", "计算", "sum", "+")):
            return [{"name": "calculator",
                     "arguments": {"expression": "2**10 + 3*7"}}]
        # 默认任务：看目录 -> 写文件(危险,需确认) -> 读回来验证
        return [
            {"name": "list_dir", "arguments": {"path": "workspace"}},
            {"name": "write_file", "arguments": {
                "path": "workspace/greeting.txt",
                "content": "hello from a hand-rolled agent\n第二行：中文也没问题\n"}},
            {"name": "read_file",
             "arguments": {"path": "workspace/greeting.txt"}},
        ]

    def chat(self, messages: list[dict], tools: list[dict]) -> dict:
        self.call_count += 1
        goal = ""
        for m in messages:
            if m.get("role") == "user":
                goal = m.get("content") or ""

        # 主循环轮次用光时会不带 tools 来收尾 -> 必须直接给文本，不许再调工具
        force_final = not tools

        # 用户拒了某个工具 -> 好的 Agent 应立刻停下说明，而不是硬来
        for m in messages:
            if m.get("role") == "tool" and "REJECTED_BY_USER" in (m.get("content") or ""):
                return {"role": "assistant",
                        "content": "有操作被用户拒绝，我到此停止，不会换别的方式绕过。",
                        "tool_calls": None}

        plan = self._plan(goal)
        done = sum(1 for m in messages if m.get("role") == "tool")

        if done < len(plan) and not force_final:
            step = plan[done]
            return {
                "role": "assistant",
                "content": f"[mock 思考] 这一步该调用 {step['name']}",
                "tool_calls": [{
                    "id": f"call_{self.call_count}_{done}",
                    "type": "function",
                    "function": {
                        "name": step["name"],
                        "arguments": json.dumps(step["arguments"],
                                                ensure_ascii=False),
                    },
                }],
            }

        # 计划跑完 -> 输出最终答案（以最后一条工具结果为依据）
        last_tool = ""
        for m in reversed(messages):
            if m.get("role") == "tool":
                last_tool = (m.get("content") or "")[:200]
                break
        return {"role": "assistant",
                "content": f"[mock] {'轮次用光，阶段性收尾' if force_final else '任务完成'}，"
                           f"共调用 {done} 次工具。最后一步工具返回：\n{last_tool}",
                "tool_calls": None}


def make_llm_from_env() -> OpenAICompatLLM:
    """从环境变量拼装真实客户端：LLM_BASE_URL / LLM_API_KEY / LLM_MODEL."""
    base_url = os.environ.get("LLM_BASE_URL", "https://api.openai.com/v1")
    api_key = os.environ.get("LLM_API_KEY", "")
    model = os.environ.get("LLM_MODEL", "gpt-4o-mini")
    if not api_key:
        raise RuntimeError(
            "未检测到 LLM_API_KEY。要么加 --mock 跑离线演示，"
            "要么设置 LLM_BASE_URL / LLM_API_KEY / LLM_MODEL 三个环境变量。")
    return OpenAICompatLLM(base_url, api_key, model)