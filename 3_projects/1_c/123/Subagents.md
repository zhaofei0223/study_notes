使用 Subagents 功能，可以在不占用主 Agent 上下文窗口的情况下，运行并行探索代码库的多个 Agent。

每个 Subagent 都拥有自己的提示词与上下文窗口，可独立探索代码库并向主 Agent 返回报告。
借此可以在保持主 Agent 上下文整洁的同时，快速收集多方面信息。

---

## 启用 Subagents

Subagents 默认处于禁用状态。要启用，请在 `Settings → Feature Settings → Agent` 中开启 `Subagents`。


## 使用 Subagents

Subagents 启用后，Cline<sup>SR</sup> 会自行判断哪些任务适合并行探索，并使用 Subagents。
也可以在提示词中明确请求进行并行调研。

提示词示例：

```
- "Use subagents to explore how authentication works and where the database models are defined"
- "Spin up subagents to investigate the API routes, the test setup, and the deployment config"
- "I'm new to this codebase. Use subagents to map out the main entry points, the routing layer, and the data access patterns"
```

Cline<sup>SR</sup> 会并行运行 Subagents 并汇总结果。

> [!TIP]
> 如果已经明确知道该查看哪些文件，且任务规模较小时，Subagents 反而可能带来不必要的开销。此时请直接向 Cline<sup>SR</sup> 提出请求。


## Subagents 可以做什么

Subagents 是只读的 research Agent。可使用的工具如下：

| 工具 | 用途 |
|------|------|
| `read_file` | 读取文件内容 |
| `list_files` | 列出目录内容 |
| `search_files` | 全文件正则搜索 |
| `list_code_definition_names` | 列出顶层类、函数、方法 |
| `execute_command` | 执行只读命令（`ls`、`grep`、`git log`、`git diff` 等） |
| `use_skill` | 加载并激活技能 |

> [!NOTE]
> Subagents 无法写入文件、应用补丁、访问 MCP 服务器或进行 Web 搜索。此外，它们也不能创建自己的下级 Subagent。
