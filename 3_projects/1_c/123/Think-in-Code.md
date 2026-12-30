# Think in Code

使用 Think in Code 功能，无需将整个文件加载到主 Agent 的上下文窗口中，即可在沙箱中运行代码并获得所需答案。

在原有方式下，用 `read_file` 读取大文件时，整个文件（数万 token）会堆积到对话上下文中，并在之后每一轮被重复发送，成本不断累积。启用 Think in Code 后，Cline<sup>SR</sup> 会在沙箱中运行代码来处理文件，仅将得出的答案（数十 token）插入上下文。借此可以在保持上下文整洁的同时，高效完成大文件分析或多文件批处理。

---

## 使用 Think in Code

Think in Code 启用后，Cline<sup>SR</sup> 会自行判断哪些任务适合运行代码，并使用沙箱工具。也可以在提示词中明确请求运行代码。

提示词示例：

```
- "이 프로젝트에서 .ts 파일이 몇 개인지 세어줘. 코드를 실행해서 정확한 숫자만 알려줘"
- "apps/vscode/src/shared/api.ts 에서 export된 interface가 총 몇 개인지 세어줘"
- "다음 세 가지를 병렬로 분석해줘: (1) src 하위 TODO/FIXME 주석 개수, (2) 가장 큰 소스 파일 상위 5개, (3) 테스트 파일 개수. ctx_batch_execute를 사용해"
```

| <img src="images/advanced-features/think-in-code-0.png"> | <img src="images/advanced-features/think-in-code-1.png"> |
| --- | --- |
| VSCode 运行画面 | CLI 运行画面 |

工具调用与结果会像原有的 `execute_command` 一样，以 command 行（🔒 Sandbox 标签 + 代码 + 输出）的形式显示。ctx 工具会自动获得批准。

---

## Think in Code 可以做什么

Think in Code 提供 3 种沙箱代码执行工具：

| 工具 | 用途 |
|------|------|
| `ctx_execute` | 在沙箱中单次运行代码（JavaScript / Python / shell） |
| `ctx_execute_file` | 基于文件运行脚本 |
| `ctx_batch_execute` | 将多个命令·脚本并行批量执行 |

> [!NOTE]
> - 运行 Python 时会自动检测项目的 venv（`.venv/bin/python` 或 `.venv\Scripts\python.exe`）。在没有 venv 的 Windows 环境中，可能因缺少 `python3` 命令而运行失败，此时错误会作为工具结果（stderr）返回。
> - 批量执行时，即使部分操作失败，其余结果仍会正常返回。

> [!TIP]
> Think in Code 在需要整文件加载的大文件分析、或需要一次处理多个文件的批量分析中效果最为显著。相反，对于 grep 等简单命令模式匹配即可解决的任务，与原有方式差别不大，此类情况请直接向 Cline<sup>SR</sup> 提出请求。
