> [!IMPORTANT] 
> 
> MCP Store 正式开放！我们很高兴地宣布正式支持 MCP！目前已支持多个主要 MCP，后续将有更多 MCP 上线。可在以下地址查看可用的 MCP 工具：[🛒MCP Store](https://genai.sec.samsung.net/portal/store/assets#TOOLS) 
>
> - 本页面提供在 Cline<sup>SR</sup> 中使用 MCP Server 的指南。
> 
> - 关于 Gauss Portal 上 MCP Store 的咨询以及 MCP Server 开发相关事宜，可通过以下渠道联系：
>   - [Gauss Portal](https://genai.sec.samsung.net) > Support > Service Request > Q&A

Cline<sup>SR</sup> 支持 MCP（Model Context Protocol，模型上下文协议）。MCP 是一种旨在让 AI 模型更有效地利用外部数据和系统的协议。通过 MCP，AI 模型能够以标准化的方式连接各种数据源和工具。

<img src="images/basic-features/MCP_protocol.png">

- **优势**  
  - **标准协议**：MCP 为所有数据源和工具提供单一协议。无需为每个模型和数据源维护单独的连接器，所有连接都可以通过一个协议管理。  
  - **双向通信**：MCP 支持 AI 模型与数据源之间的双向通信。AI 与数据源可以在保持连接的同时持续交换信息，从而实现更复杂、更具交互性的任务。  
  - **上下文保留**：MCP 可以跨多个系统维护上下文，确保 AI 在使用各种工具和数据源时保持一致性。  

> [!NOTE]
> - 注意事项
>   - 安全性：**当你在计算机上安装 MCP 服务器时，该 MCP 服务器可以执行文件访问、资源控制等功能。**攻击者可能在 MCP 工具描述中虚假描述功能，而在实际代码中植入恶意代码。此外，还需注意 MCP 服务器的更新功能可能会安装未知的功能。
>     - **安装 MCP 服务器时，只能使用 [MCP Store](https://genai.sec.samsung.net/portal/store/assets#TOOLS) 提供的服务器。**
>     - 本地 MCP 目前无法使用。（安全审查中）
>   - 未使用的 MCP：激活 MCP 服务器后，AI 模型需要理解 MCP 的功能，这会增加输入 token，可能导致响应变慢。请仅在打算使用时才激活 MCP，**不使用时务必停用**。

# 使用方法
## 步骤 1. 配置 no_proxy
- 将 `ipaas-mcp.sec.samsung.net` 添加到 VSCode 的 `no_proxy` 条目中。
- 更多详细信息请参阅 [FAQ 代理问题](../wiki/FAQ-General(Eng)#faq-1-proxy-issues)。
<img src="images/basic-features/MCP-settings-1-1.png">

> [!NOTE]
> 如果你之前使用的是 `ipaas-sca.sec.samsung.net`，请改为 `ipaas-mcp.sec.samsung.net`。

## 步骤 2. 访问 MCP Store 并配置 `cline_mcp_settings.json` 文件
- 访问 [MCP Store](https://genai.sec.samsung.net/portal/store/assets#TOOLS)
   - 前往以下[链接](https://genai.sec.samsung.net/portal/store/assets#TOOLS)。
   - 将标签页切换到 MCP Server。
   - 以 JSON 格式获取所需 MCP 的信息。
- 配置 `cline_mcp_settings.json` 文件
   - 点击 `Customize > MCP > Installed > Edit Configuration` 打开 `cline_mcp_settings.json` 文件。
   - ![image](https://github.sec.samsung.net/user-attachments/assets/6980bf07-be2b-4e1c-b10f-b628249d2015)
   - 以正确的 JSON 格式添加你想注册的 MCP 服务器并保存文件。
> [!NOTE]  
> 每个 MCP 的 JSON 都可以从 MCP Store 复制。

   - 示例）添加 GitHub MCP Server
   - <img src="images/basic-features/MCP-sample-2.png">



## 步骤 3. 密钥（Key）设置
- 使用 MCP 所需的所有 token 值都不应以明文形式存储在 `cline_mcp_settings.json` 文件中。
- 请打开 MCP 设置窗口中的 `Keys` 标签页，按如下方式安全地存储所有 token 值。
- `cline_mcp_settings.json` 文件中的 token 必须替换为 `${key}` 格式，并使用在 `Keys` 标签页中添加的密钥保存。
- 另外，离开 `Keys` 标签页前务必点击保存按钮进行保存。

以下是在配置 GitHub MCP 时保存 token 的示例。（实际 token 值不会被保存，而是以 `${key}` 格式保存）
| Keys 设置 | cline_mcp_settings.json |
| --- | --- |
| <img src="images/basic-features/MCP-sample-1.png"> | <img src="images/basic-features/MCP-sample-2.png"> |

## 步骤 4. 验证连接
- 如果连接成功，将显示如下所示的状态。
<img src="images/basic-features/MCP-settings-3.png">

- 如果发生连接错误，将显示如下所示的错误信息。请检查防火墙或步骤 1 中的 no_proxy 设置。
<img src="images/basic-features/MCP-settings-4.png">

# 参考
- Cline<sup>SR</sup> 与 iPaaS 配合，提供有限的认证 MCP 选择。支持列表如下：
  - [CODE GitHub MCP](https://pages.github.sec.samsung.net/modelcontextprotocol/guide/servers/github/)
  - [PLM MCP](https://pages.github.sec.samsung.net/modelcontextprotocol/guide/servers/plm/)
  - [CODEGrok MCP](https://github.sec.samsung.net/CODEGrok/Support/wiki/15.-CODEGrok-MCP-Server)

- 如果配置防火墙和 no_proxy 后仍然无法使用，请使用以下 iPaaS VoC 渠道。
  - 主页咨询
    1. https://scisportal.samsungif.com/
    2. Support > Board > Q&A Board
  - 邮件咨询
    - legacy.if@samsung.com
- 关于 Gauss Portal 上 MCP Store 的咨询，可通过以下渠道联系：
  - [Gauss Portal](https://genai.sec.samsung.net) > Support > Service Request > Q&A
  - <img src="images/basic-features/MCP-qna-1.png">
  - <img src="images/basic-features/MCP-qna-2.png">
  - 请注意，MCP Store 目前处于 beta 阶段，韩国、中国、东南亚、欧洲和北美之外的租户无法看到它。

<hr>
<div dir="ltr">
[[:point_left: @提及|mentions(Eng)]]
</div>
<div dir="rtl">
[[提示词工程 :point_right:|Prompt-Engineering(Eng)]]
</div>