"""
main.py —— 入口。跑法见 README.md，或先看这几个例子：

  python agent_demo/main.py --tools                 # 只打印工具 schema
  python agent_demo/main.py --mock                  # 离线演示默认任务(会弹确认)
  python agent_demo/main.py --mock --yes            # 离线演示，全自动
  python agent_demo/main.py --mock "帮我算 2**10+3*7"
  python agent_demo/main.py --mock --max-turns 1    # 看轮次上限怎么触发
  python agent_demo/main.py "读一下 greeting.txt"    # 真实模型(需环境变量)
"""

from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # 保证能 import tools/llm/agent

from agent import Agent            # noqa: E402
from llm import MockLLM, make_llm_from_env    # noqa: E402
import tools                       # noqa: E402

DEFAULT_GOAL = "先看看 workspace 目录里有什么，然后把一句问候写进 greeting.txt，最后读回来确认内容。"

EXAMPLES = [
    DEFAULT_GOAL,
    "帮我算一下 2**10 + 3*7 等于多少",
    "用 run_python 跑一段 python 代码，打印 0..100 的求和结果",
    "删除 workspace/scratch.txt",
]


def build_llm(args):
    if args.mock:
        print("[模式] MockLLM —— 假模型，无需网络/API key，只为演示循环")
        return MockLLM()
    try:
        llm = make_llm_from_env()
        print(f"[模式] 真实模型 {llm.model} @ {llm.base_url}")
        return llm
    except RuntimeError as e:
        print(f"[!] {e}\n    改用 MockLLM 继续演示。\n")
        return MockLLM()


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass                        # 老版本/被重定向时忽略

    ap = argparse.ArgumentParser(description="最小可运行 Agent demo（纯标准库）")
    ap.add_argument("goal", nargs="?", help="要交给 Agent 的任务")
    ap.add_argument("--mock", action="store_true", help="用离线假模型，不需要 API key")
    ap.add_argument("--yes", action="store_true", help="自动批准危险操作（无人值守）")
    ap.add_argument("--max-turns", type=int, default=8, help="轮次上限，默认 8")
    ap.add_argument("--quiet", action="store_true", help="少打印过程")
    ap.add_argument("--tools", action="store_true", help="只打印工具 schema 后退出")
    ap.add_argument("--chat", action="store_true", help="进入多轮 REPL")
    args = ap.parse_args()

    if args.tools:
        print(json.dumps(tools.openai_schemas(), ensure_ascii=False, indent=2))
        return 0

    llm = build_llm(args)
    agent = Agent(llm, max_turns=args.max_turns,
                  auto_approve=args.yes, verbose=not args.quiet)

    if args.chat:
        print("\n多轮模式：输入任务，回车执行；直接回车或 quit 退出。")
        while True:
            try:
                goal = input("\n任务> ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if goal.lower() in ("", "quit", "exit", "q"):
                break
            agent.run(goal)
        print("bye")
        return 0

    goal = args.goal or DEFAULT_GOAL
    if not args.goal:
        print("\n未指定任务，用内置演示任务。可选任务：")
        for i, g in enumerate(EXAMPLES, 1):
            print(f"  {i}. {g}")
        print("（也可直接 python agent_demo/main.py --mock \"你的任务\"）")

    final = agent.run(goal)
    print("\n================ 最终回答 ================")
    print(final)
    print(f"（LLM 被调用 {llm.call_count} 次；对话最终 {len(agent.history)} 条消息）")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:           # 被 more/Select-Object 提前关掉管道时别刷栈
        raise SystemExit(0)