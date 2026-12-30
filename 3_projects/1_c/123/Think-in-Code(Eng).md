# 代码中思考（Think in Code）

使用 Think in Code 可以在沙盒中运行代码，只获取你需要的答案，而不是把整个文件加载到主智能体的上下文窗口中。

在传统方式下，使用 `read_file` 读取大文件会把整个文件（数万 token）加载到对话上下文中，并在之后的每一轮对话中重复发送，不断累积成本。启用 Think in Code 后，Cline<sup>SR</sup> 会在沙盒中运行代码来处理文件，只将推导出的答案（几十个 token）插入上下文。这样既能保持上下文整洁，又能高效处理大文件分析或跨多个文件的批量处理。

---

## 使用 Think in Code

启用 Think in Code 后，Cline<sup>SR</sup> 会自行判断任务中何时执行代码有用，并使用沙盒工具。你也可以在提示词中明确要求执行代码。

提示词示例：

```
- "统计这个项目中有多少个 .ts 文件。运行代码并给出精确数字"
- "统计 apps/vscode/src/shared/api.ts 中导出接口的总数"
- "并行分析以下三项：(1) src 下的 TODO/FIXME 注释数量，(2) 最大的 5 个源文件，(3) 测试文件的数量。使用 ctx_batch_execute"
```

| <img src="images/advanced-features/think-in-code-0.png"> | <img src="images/advanced-features/think-in-code-1.png"> |
| --- | --- |
| VSCode | CLI |

工具调用和结果会以命令行的形式展示（🔒 Sandbox 标签 + 代码 + 输出），与现有的 `execute_command` 相同。ctx 工具会自动批准。

---

## Think in Code 能做什么

Think in Code 提供 3 个沙盒代码执行工具：

| 工具 | 用途 |
|------|---------|
| `ctx_execute` | 在沙盒中运行单段代码（JavaScript / Python / shell） |
| `ctx_execute_file` | 运行基于文件的脚本 |
| `ctx_batch_execute` | 以批处理方式并行运行多个命令/脚本 |

> [!NOTE]
> - 运行 Python 时会自动检测项目的 venv（`.venv/bin/python` 或 `.venv\Scripts\python.exe`）。在 Windows 上如果没有 venv，可能因缺少 `python3` 命令而执行失败，错误信息将作为工具结果（stderr）返回。
> - 如果批处理执行中某些操作失败，其余结果仍会正常返回。

> [!TIP]
> Think in Code 最适合需要加载整个文件的大文件分析，或一次处理多个文件的批量分析。对于可以通过 grep 等简单命令行模式匹配解决的任务，与传统方式的差异很小 —— 这种情况下直接向 Cline<sup>SR</sup> 提问即可。
