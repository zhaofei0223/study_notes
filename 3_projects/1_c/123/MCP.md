> [!IMPORTANT]
>
> MCP Store 正式开放！支持的 MCP Server 可在 [🛒MCP Store](https://genai.sec.samsung.net/portal/store/assets#TOOLS) 中查看。<br>
>
> 后续将持续扩充更多样、更有用的 MCP Server。
>
> - 本页面提供在 Cline<sup>SR</sup> 中使用 MCP Server 的指南。
>
> - MCP Store 可通过 Gauss Portal 左侧的 Asset > Tools 访问。
>
> - MCP Server 开发及 MCP Store 相关咨询请通过以下渠道进行。
>   - [Gauss Portal](https://genai.sec.samsung.net) > 右上角问号图标 > 服务请求 > Q&A

Cline<sup>SR</sup> 支持 MCP（Model Context Protocol）。MCP 是一种专为让 AI 模型更有效地利用外部数据与系统而设计的协议。MCP 让 AI 模型能够以标准化的方式连接到各种数据源与工具。（[英文指南](../wiki/MCP(Eng))）

<img src="images/basic-features/MCP_protocol.png">

- 优点
  - 标准协议：MCP 为所有数据源与工具提供单一协议。无需为每个模型和数据源分别维护连接器，通过一个协议即可管理所有连接。
  - 双向通信：MCP 支持 AI 模型与数据源之间的双向通信。AI 与数据源保持持续连接并相互交换信息，从而能够执行更复杂、更具交互性的任务。
  - 上下文保持：MCP 可以在多个系统之间保持上下文，使 AI 在操作不同工具与数据源时也能保持一致性。

> [!NOTE]
> - 注意事项
>   - 安全：**在计算机上安装 MCP 服务器时，MCP 服务器可以执行文件访问、资源控制等功能。** 攻击者可能在 MCP 工具说明中写下看似合理的功能描述，而在实际代码中植入攻击代码。此外，通过 MCP 服务器的更新功能还可能更新出未知的功能，需要格外注意。
>     - **安装 MCP 服务器时，只能使用 [MCP Store](https://genai.sec.samsung.net/portal/store/assets#TOOLS) 提供的服务器。**
>     - 本地 MCP 目前无法使用（正在与安全部门协商中）。
>   - 未使用的 MCP：启用 MCP 服务器后，为向 AI 模型说明 MCP 功能，输入 token 会增加，可能导致回答变慢。请仅在需要使用 MCP 时启用，**不使用时务必禁用**。


# 使用方法
## 步骤 1. 配置 no_proxy
- 在 VSCode 的 `no_proxy` 项中添加 `ipaas-mcp.sec.samsung.net`。
- 详细内容请参阅 [FAQ Proxy 问题](../wiki/FAQ-General#faq-1-proxy-이슈)。
<img src="images/basic-features/MCP-settings-1-1.png">

> [!NOTE]
> 如果你使用的是 `ipaas-sca.sec.samsung.net`，请改为 `ipaas-mcp.sec.samsung.net`。

## 步骤 2. 访问 MCP Store 并配置 `cline_mcp_settings.json` 文件
- 访问 [MCP Store](https://genai.sec.samsung.net/portal/store/assets#TOOLS)
   - 访问以下（[链接](https://genai.sec.samsung.net/portal/store/assets#TOOLS)）。
   - 将 Tab 切换为 MCP Server。
   - 获取所需 MCP 的信息（JSON）。
- 配置 `cline_mcp_settings.json` 文件
   - 点击 `Customize > MCP > Installed > Edit Configuration` 打开 `cline_mcp_settings.json` 文件。
   - ![image](https://github.sec.samsung.net/user-attachments/assets/d350143b-47e7-4fa1-bd85-d98b8bc3969f)
   - 按照符合 JSON 格式的方式添加要登记的 MCP 服务器并保存。
> [!NOTE]
> 各 MCP 的 JSON 可从 MCP Store 复制获得。

   - 示例）添加 GitHub MCP 服务器
   - <img src="images/basic-features/MCP-sample-2.png">



## 步骤 3. 配置 Key（密钥）
- MCP 使用所需的所有 token 值不得以 raw text 形式保存到 `cline_mcp_settings.json` 文件中。
- 请按如下方式打开 MCP 设置窗口的 `Keys` 标签页，安全地保存所有 token 值。
- `cline_mcp_settings.json` 文件中的 token 应利用在 `Keys` 标签页中添加的 key，以 `${key}` 的形式替换后保存。
- 此外，离开 `Keys` 标签页之前，请务必点击 save 按钮保存。

下面是配置 GitHub MCP 时保存 token 的示例。（实际不保存 token 值，而是以 `${key}` 形式保存）
| Keys 配置 | cline_mcp_settings.json |
| --- | --- |
| <img src="images/basic-features/MCP-sample-1.png"> | <img src="images/basic-features/MCP-sample-2.png"> |

## 步骤 4. 确认连接
- 正常连接时显示如下。
<img src="images/basic-features/MCP-settings-3.png">

- 连接出错时显示如下错误。请检查步骤 1 中的防火墙或 no_proxy 设置。
<img src="images/basic-features/MCP-settings-4.png">

# 参考
- Cline<sup>SR</sup> 通过与 iPaaS 联动，仅受限地提供经过认证的 MCP。主要支持列表如下。
  - [CODE GitHub MCP](https://pages.github.sec.samsung.net/modelcontextprotocol/guide/servers/github/)
  - [PLM MCP](https://pages.github.sec.samsung.net/modelcontextprotocol/guide/servers/plm/)
  - [CODEGrok MCP](https://github.sec.samsung.net/CODEGrok/Support/wiki/15.-CODEGrok-MCP-Server)

- 如果通过防火墙设置访问 ipaas 服务，请确认 ipaas 访问地址（ipaas-mcp.sec.samsung.net）与防火墙设置一致。
```
nslookup ipaas-mcp.sec.samsung.net
Server:         127.0.0.53
Address:        127.0.0.53#53

Non-authoritative answer:
Name:   ipaas-mcp.sec.samsung.net
Address: 10.194.35.37
```

- 即使已完成防火墙与 no_proxy 设置仍无法工作时，请利用以下 iPaaS VoC 窗口。
  - 网站咨询
    1. https://scisportal.samsungif.com/
    2. 支持 > 公告板 > 提问公告板（Q&QA）
  - 邮件咨询
    - legacy.if@samsung.com

- MCP Store 相关咨询请通过以下渠道进行。
  - [Gauss Portal](https://genai.sec.samsung.net) > 右上角问号图标 > 服务请求 > Q&A
  - <img src="images/basic-features/MCP-qna-1.png">
  - <img src="images/basic-features/MCP-qna-2.png">
  - 注意：MCP Store 处于 Beta 阶段，在韩国、中国、东南亚、欧洲、北美以外的其他租户中不可见。

<hr>
<div dir="ltr">
[[:point_left: @Mentions|mentions]]
</div>
<div dir="rtl">
[[提示词工程 :point_right:|Prompt-Engineering]]
</div>