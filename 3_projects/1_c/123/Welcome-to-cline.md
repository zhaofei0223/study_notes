> [!IMPORTANT]
> 关于网络连通性的问题很多。请务必阅读[[网络设置 FAQ|FAQ-Network-Settings(Eng)]]。

# 1. Cline<sup>SR</sup> 是什么？
- Cline<sup>SR</sup> 是一个运行在 [VSCode](https://code.visualstudio.com/) 与 JetBrains IDE 中的 AI 编程助手。
- 它超越了简单的代码自动补全，提供 Agent 功能。<br>此外，它利用 AI 模型逐步执行复杂的开发任务，并积极辅助开发者的 IDE 与 CLI 工作流。

https://github.sec.samsung.net/AIPP/Cline-SR/assets/13112/249c040d-5da5-427a-bfd8-6fba82b5685f



---

# 2. 支持的 AI 模型
- Cline<sup>SR</sup> 提供 GaussO4.3 与 GaussO3.7 模型。
- GaussO Flash 模型处于 beta 版本，可能不够稳定（自 v1.2.0 起）。

# 3. 上下文窗口（Context Window）
## 如何管理上下文？
- Cline<sup>SR</sup> 支持的 GaussO3.7 模型的上下文窗口大小为 300,000 token。
- 在全部 300,000 token 中，40,000 token 被分配为当前查询的缓冲区。
- 如果对话总量超过 160,000 token，将使用以下算法管理上下文：
1. 保留关键上下文
   - Cline<sup>SR</sup> 中最重要的上下文是与用户的初始对话。
   - 因此，用户与 Cline<sup>SR</sup> 之间的第一组问答始终会被保留。
   - 这对于维持当前任务的上下文至关重要。
2. 保留最近上下文的一半或四分之一
   - 如果对话超过 160,000 token，最近的对话内容会被压缩到一半或四分之一。
   - 首先尝试保留一半的方式；如果仍然超出 token 上限，则保留四分之一。
- 当在当前会话中请求与初始查询不同类型的任务时，建议使用 `Start New Task` 按钮开启新的对话会话。

> [!CAUTION]
> 任何绕过 Cline<sup>SR</sup> 的不当访问行为，或向 Cline<sup>SR</sup> 提出的不合理请求，  
> 为维持服务稳定性，可能在不另行通知的情况下被阻断。

<hr>
<div dir="rtl">
[[在 UMS 网站上签发 Token :point_right:|Token-issuance-on-the-UMS-website]]
</div>
