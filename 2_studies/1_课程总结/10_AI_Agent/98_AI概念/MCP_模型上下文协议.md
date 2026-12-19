

# MCP（Model Context Protocol，模型上下文协议）

**MCP** 是 **Anthropic 于 2024 年 11 月开源推出的一种开放标准协议**，用于在 AI 模型（尤其是 LLM 应用/智能体）与外部数据源、工具之间建立统一的连接方式。常被类比为 **"AI 应用的 USB-C 接口"**。

## 解决什么问题

在 MCP 出现之前，每个 AI 应用要接数据库、文件系统、Slack、GitHub……都得写一套定制的集成代码，形成 **M×N 问题**（M 个应用 × N 个工具）：

```
之前：                          有了 MCP：
App1 ──┬── Tool1               App1 ─┐
App2 ──┼── Tool2               App2 ─┼── MCP 协议 ── MCP Server ── Tool1/2/3...
App3 ──┴── Tool3               App3 ─┘
```

只要工具方实现一个 MCP Server，任何支持 MCP 的 AI 应用都能直接使用。

## 架构：Host / Client / Server

| 角色 | 说明 | 例子 |
|---|---|---|
| **Host** | 宿主 AI 应用，发起连接 | Claude Desktop、Cursor、Cline、VS Code |
| **Client** | 宿主内部的连接器，与 Server 一对一 | 每个 Client 连一个 Server |
| **Server** | 暴露能力给模型的轻量程序 | filesystem server、Postgres server、GitHub server |

通信基于 **JSON-RPC 2.0**，常见传输方式：
- **stdio**：本地进程标准输入输出
- **Streamable HTTP / SSE**：远程服务器（SSE 方式已逐步被 Streamable HTTP 取代）

## Server 向模型暴露的三类能力

1. **Tools（工具）**：模型可调用的函数，如"查数据库""发 HTTP 请求"（模型自主决定调用，即 tool use）
2. **Resources（资源）**：可读取的上下文数据，如文件内容、日志、文档，用 URI 标识
3. **Prompts（提示模板）**：Server 预置的提示词模板/工作流，用户可主动触发

另外还有 **客户端侧能力**：sampling（Server 反向请求模型做补全）、elicitation（向用户追问）、roots（告知工作目录边界）等。

## 典型工作流

1. Host 启动时连接若干 MCP Server，通过 `tools/list` 等发现能力
2. 把可用工具列表注入模型上下文
3. 模型判断需要某工具 → 生成调用请求 → Client 转发给对应 Server
4. Server 执行并返回结果 → 模型整合结果继续推理

## 生态与意义

- **被广泛采用**：OpenAI（2025 年 3 月起）、Google（Gemini/ADK）、Microsoft（Windows 11 AI Foundry、Copilot Studio）等相继宣布支持，逐渐成为事实标准。
- **常见 Server 例子**：Filesystem、Fetch、Git、PostgreSQL、Slack、GitHub、Puppeteer/Playwright 等（Anthropic 官方维护开源参考实现仓库 `modelcontextprotocol/servers`）。
- **价值**：
  - 工具作者只需写一次 Server，可在所有 MCP 客户端复用
  - 上下文与工具接入标准化，便于权限管理、审计、隔离
- **需要注意的风险**：
  - **提示注入（prompt injection）**：第三方 Server 返回的内容可能被恶意构造
  - **供应链信任**：Server 通常拥有本地执行/网络权限，需选择可信来源
  - **上下文膨胀**：注册过多 Server 会占用大量 token

## 与 Function Calling / OpenAI 工具的关系

Function calling 是**模型层面**"调用函数"的能力（模型输出一个 JSON 表示要调用的函数），而 MCP 是**应用与外部系统之间**"如何暴露/发现/传输工具与数据"的**协议层标准**，二者互补：MCP Server 提供的工具，最终仍通过模型的 function calling 能力被触发。

> 补充：A2A（Agent2Agent，Google 发起）关注的是**智能体之间**的协作通信，与 MCP（模型↔工具/数据）定位不同但常配套使用。