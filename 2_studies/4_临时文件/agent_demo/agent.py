"""
agent.py —— Agent 的心脏：一个 while 循环。

    while 没结束:
        1. 把完整对话 + 工具 schema 发给 LLM
        2. LLM 返回 tool_calls ? -> 逐个执行（危险的先问人）
           把结果作为 role="tool" 消息追加回对话 -> 回到 1
        3. LLM 返回纯文本      -> 就是最终答案，return

所谓 Agent = LLM(推理) + tools(行动) + loop(把行动结果再喂回去)，
没有更多魔法。轮次上限 max_turns 是防止模型无限打转的保险丝。
"""

from __future__ import annotations

import json

import tools

SYSTEM_PROMPT = """你是一个能使用工具的 Agent。规则：
1) 需要外部信息或要改动文件时，调用工具；不要凭空编造工具返回值。
2) 每次调用后要阅读工具返回，出错(ERROR)就修正参数重试或换方案。
3) 只有不再需要工具时，才输出最终纯文本回答（不带 tool_calls）。
4) 用户拒绝某次操作时，立刻停止该操作，不要绕过。
当前工作目录是 workspace/，所有路径都相对它。"""


def _short(text: str, limit: int = 600) -> str:
    text = str(text)
    return text if len(text) <= limit else text[:limit] + f" ...(共{len(text)}字符)"


class Agent:
    def __init__(self, llm, max_turns: int = 8,
                 auto_approve: bool = False, verbose: bool = True):
        self.llm = llm
        self.max_turns = max_turns          # 保险丝：最多几轮
        self.auto_approve = auto_approve    # --yes：无人值守模式
        self.verbose = verbose
        self.approved_cache: set[str] = set()   # 本次会话已"一直允许"的工具

    # ---------------- 人工确认（human-in-the-loop） ----------------
    def _log(self, s: str) -> None:
        if self.verbose:
            print(s, flush=True)

    def _need_approval(self, tool_name: str) -> bool:
        t = tools.REGISTRY.get(tool_name)
        return bool(t and t.requires_approval)

    def _ask_user(self, tool_name: str, args: dict) -> bool:
        """返回 True=允许执行。非交互环境(EOF)一律当作拒绝，安全优先。"""
        if self.auto_approve or tool_name in self.approved_cache:
            self._log(f"    [自动批准] {tool_name}")
            return True
        preview = json.dumps(args, ensure_ascii=False)
        if len(preview) > 400:
            preview = preview[:400] + " ..."
        self._log("")
        self._log("    +----------------------------------------------")
        self._log(f"    | 危险操作待确认: {tool_name}")
        self._log(f"    | 参数: {preview}")
        self._log("    | 输入 y 允许 / n 拒绝 / a 本会话一直允许该工具")
        self._log("    +----------------------------------------------")
        try:
            ans = input("    确认? [y/N/a] ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            ans = "n"
        if ans == "a":
            self.approved_cache.add(tool_name)
        return ans in ("y", "yes", "a")

    # ---------------- 把 assistant 消息原样塞回 history ----------------
    @staticmethod
    def _assistant_msg_for_history(msg: dict) -> dict:
        out = {"role": "assistant", "content": msg.get("content")}
        if msg.get("tool_calls"):
            out["tool_calls"] = msg["tool_calls"]
        return out

    # ---------------- 主循环 ----------------
    def run(self, goal: str) -> str:
        messages: list[dict] = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": goal},
        ]
        schemas = tools.openai_schemas()
        self.history = messages                  # 供外部查看/落盘/统计
        self._log(f"\n>>> 目标: {goal}")
        self._log(f"    可用工具: {list(tools.REGISTRY)} | 轮次上限: {self.max_turns}")

        for turn in range(1, self.max_turns + 1):
            self._log(f"\n----- 第 {turn}/{self.max_turns} 轮（发给 LLM 的消息数: {len(messages)}）-----")
            msg = self.llm.chat(messages, schemas)
            messages.append(self._assistant_msg_for_history(msg))

            if msg.get("content"):
                self._log(f"  LLM: {_short(msg['content'], 300)}")

            calls = msg.get("tool_calls") or []
            if not calls:                       # 没有工具调用 = 模型认为做完了
                self._log(f"  ==> 收敛，共用了 {turn} 轮")
                return msg.get("content") or "(空回答)"

            # ---- 逐个执行模型要求的工具（一轮可能有多个 = 并行工具调用） ----
            for call in calls:
                fn = call.get("function", {})
                name = fn.get("name", "")
                raw_args = fn.get("arguments") or "{}"
                try:
                    args = json.loads(raw_args) if isinstance(raw_args, str) else raw_args
                except json.JSONDecodeError as e:
                    # 模型吐出非法 JSON 很常见：把错误回喂，让它下一轮重生成
                    messages.append({"role": "tool", "tool_call_id": call.get("id", ""),
                                     "content": f"ERROR: 参数不是合法 JSON ({e}): {raw_args[:200]}"})
                    self._log(f"    [!] {name} 参数 JSON 解析失败，已回喂错误")
                    continue

                self._log(f"    -> 调用工具 {name}  args={_short(json.dumps(args, ensure_ascii=False), 200)}")

                if self._need_approval(name) and not self._ask_user(name, args):
                    result = "REJECTED_BY_USER: 用户拒绝了这次调用，操作未执行。"
                    self._log("    <- 用户拒绝")
                else:
                    result = tools.execute(name, args)
                    self._log(f"    <- 返回: {_short(result, 300)}")

                # 关键一步：结果以 role="tool" + tool_call_id 回填对话
                messages.append({"role": "tool",
                                 "tool_call_id": call.get("id", ""),
                                 "content": str(result)})

        # ---- 轮次用光：不带 tools 再问一次，逼它给个阶段性结论 ----
        self._log(f"\n!!! 达到轮次上限 {self.max_turns}，强制收尾")
        messages.append({"role": "user",
                         "content": "已达最大轮次，请立刻用纯文本总结当前进展与剩余问题，不要再调用工具。"})
        msg = self.llm.chat(messages, [])
        messages.append(self._assistant_msg_for_history(msg))
        final = msg.get("content") or "(无回答)"
        self._log(f"  强制收尾回答: {_short(final, 400)}")
        return final