# 手搓最小 Agent demo（纯 Python 标准库）

不用 langchain / openai SDK / 任何框架。四个文件，约 500 行，看清 Agent 内部到底怎么转。

```
agent_demo/
├── tools.py   Agent 的"手"：工具 schema + 实现 + 危险标记        (~200 行)
├── llm.py     "脑"的统一接口：真实 HTTP 客户端 + 离线 MockLLM    (~170 行)
├── agent.py   主循环：LLM -> 工具 -> 结果回填 -> 再问 LLM         (~140 行)
└── main.py    命令行入口                                          (~100 行)
```

## 30 秒跑起来（不需要 API key）

```powershell
cd c:\ZhaofTools\99_tmp
python agent_demo\main.py --mock            # 会弹人工确认，亲手体会 human-in-the-loop
python agent_demo\main.py --mock --yes      # 全自动跑完
python agent_demo\tools.py                  # 看发给模型的 tools schema 长什么样
```

内置演示任务（关键词触发不同的假计划）：

```powershell
python agent_demo\main.py --mock "帮我算一下 2**10 + 3*7"
python agent_demo\main.py --mock "用 run_python 跑一段 python 代码"   # 触发危险确认
python agent_demo\main.py --mock "删除 workspace/scratch.txt"
python agent_demo\main.py --mock --max-turns 1                        # 看轮次上限强制收尾
python agent_demo\main.py --mock --chat                               # 多轮 REPL
```

## 换成真模型

只需环境变量，`agent.py` / `tools.py` 一行都不用改（这就是 provider 抽象层的意义）：

```powershell
$env:LLM_BASE_URL = "https://api.openai.com/v1"    # 或 DeepSeek/Qwen/Kimi/vLLM/Ollama 的兼容地址
$env:LLM_API_KEY  = "sk-..."
$env:LLM_MODEL    = "gpt-4o-mini"
python agent_demo\main.py "把 workspace 里的文件名统计一下写进 summary.txt"
```

没设 key 时会自动退回 MockLLM，方便随时对照。
前提：模型/网关必须支持 OpenAI 的 `tools` + `tool_calls`（function calling）。
接不通就先打印 `payload` 看字段名差异（部分网关字段不叫 `tools`）。

## 自测（23 项断言，离线可跑）

```powershell
python agent_demo\selftest.py      # 全 PASS 退出码 0
```

覆盖：schema 形状、越权路径拦截、未知工具/错参回喂 ERROR、
确认框 y/n/a/EOF 四种分支、端到端多轮收敛、`tool_call_id` 与
assistant.tool_calls 一一对应、被拒后停手、轮次上限强制收尾、
一轮多个 tool_calls 全部执行。

## Windows 小坑

- 中文乱码：`chcp 65001` 或 `$env:PYTHONIOENCODING='utf-8'`。
- **别用 PowerShell 管道喂确认答案**（`'y' | python ...`）：PowerShell 5.1 管道是
  UTF-16，答案会被解成乱码而落到"默认拒绝"分支（安全但反直觉）。
  要么手动敲，要么 `cmd /c "echo y| python agent_demo\main.py --mock"`。

## Agent 到底怎么转（就是这段循环）

```
messages = [system, user_goal]
for turn in 1..max_turns:
    msg = llm.chat(messages, tools_schemas)      # ① 问模型
    messages.append(assistant msg)
    if not msg.tool_calls:  return msg.content   # ② 没有工具调用 = 收工
    for call in msg.tool_calls:                  # ③ 执行工具（一轮可多个）
        if 危险 and 用户拒绝: result = "REJECTED_BY_USER"
        else:               result = execute(name, args)   # 出错也是字符串
        messages.append({"role":"tool", "tool_call_id":id, "content":result})  # ④ 回填
force_final_summary_without_tools()              # ⑤ 轮次用光 -> 强制收尾
```

三个最容易写错的细节：

1. **工具消息必须带 `tool_call_id`** 和对应的 `role="tool"`，缺了真实模型会直接报错。
2. **工具永远返回字符串，异常也变字符串**。模型看到 `ERROR: ...` 才会自己改参数重试；
   抛异常 = 整个进程死掉。这是 Agent 自愈能力的来源。
3. **assistant 消息要原样保留 `tool_calls`** 再放进 history，否则下一轮模型不知道
   自己刚才调了什么。

## 五道防线（demo 里都已实现，生产环境一个都不能少）

| 防线 | 在哪 | 做法 |
|---|---|---|
| 轮次上限 | `agent.py` `max_turns` | 防无限打转；用光后不带 tools 强制总结 |
| 人工确认 | `agent.py` `_ask_user` | `requires_approval=True` 的工具逐个问；`y/n/a`；EOF 当拒绝 |
| 路径沙箱 | `tools.py` `_safe()` | 文件操作限制在 `agent_demo/workspace/` 内，越权直接 ERROR |
| 危险分级 | `tools.py` 注册处 | `list_dir/read_file/calculator` 放行；`write_file/delete_file/run_python` 需确认 |
| 参数校验 | `tools.py` `execute()` | schema 加 `additionalProperties:false`；签名不符 -> 回喂错误 |

## 往真实项目演进时加什么

- **流式输出 + 增量 tool_call 拼接**：真实 API 是 SSE 分片返回，`arguments` 要逐段拼 JSON。
- **上下文管理**：工具返回值截断（demo 只做了 2000 字符硬截）、历史摘要、超大结果落盘只回引用。
- **并行工具调用**：demo 已顺序支持多 call，真实场景可用线程池并发只读工具。
- **持久化与可观测**：把 messages 落 JSONL，记录每轮 token/耗时/成本，可重放调试。
- **更强的权限模型**：allowlist/denylist、按目录授权、命令白名单、审计日志，
  而不是只靠一次 `input()`。
- **子 Agent / 规划层**：长任务先出 plan，再逐步执行并把 plan 状态写回 prompt。