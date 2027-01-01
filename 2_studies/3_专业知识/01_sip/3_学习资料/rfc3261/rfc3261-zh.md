# RFC 3261：SIP：会话发起协议

> 原文：`RFC 3261 — SIP: Session Initiation Protocol`，Network Working Group，Standards Track，2002 年 6 月。
> 废弃：RFC 2543。译文依据 `rfc3261.txt` 原文逐段翻译，章节编号与原文严格对应。

```text
Network Working Group                                       J. Rosenberg
Request for Comments: 3261                                   dynamicsoft
Obsoletes: 2543                                           H. Schulzrinne
Category: Standards Track                                    Columbia U.
                                                            G. Camarillo
                                                                Ericsson
                                                             A. Johnston
                                                                WorldCom
                                                             J. Peterson
                                                                 Neustar
                                                               R. Sparks
                                                             dynamicsoft
                                                              M. Handley
                                                                    ICIR
                                                             E. Schooler
                                                                    AT&T
                                                               June 2002
```

## 本备忘录的状态

本文档为互联网社区规定了一项互联网标准跟踪协议，并请求对改进之处进行讨论和建议。有关该协议的标准化状态与现行版本，请参阅当前版的《Internet Official Protocol Standards》（STD 1）。本备忘录的分发不受限制。

## 版权声明

Copyright (C) The Internet Society (2002). All Rights Reserved.

## 摘要

本文档描述会话发起协议（Session Initiation Protocol，SIP），它是一种应用层控制（信令）协议，用于创建、修改和终止包含一个或多个参与者的会话。这些会话包括互联网电话呼叫、多媒体分发以及多媒体会议。

用于创建会话的 SIP 邀请携带会话描述，使参与者能够就一组兼容的媒体类型达成一致。SIP 利用称为代理服务器的网元，将请求路由至用户当前所在位置、对用户进行服务认证与授权、实施运营商的呼叫路由策略，并向用户提供功能特性。SIP 还提供注册功能，允许用户上传其当前位置供代理服务器使用。SIP 运行在若干种不同的传输协议之上。

## 译者说明与翻译约定

1. **忠实性**：本译文严格对应 RFC 3261 英文原文，不增补原文中不存在的规范性要求，也不省略原文内容。所有规范性条款均以原文章节号为准。
2. **保留原文的内容**：协议方法名（INVITE、ACK、CANCEL、BYE、REGISTER、OPTIONS）、头字段名称（Via、From、To、Call-ID、CSeq、Contact、Record-Route 等）、状态码与原因短语（`401 Unauthorized`、`200 OK` 等）、URI scheme、ABNF 产生式与语法规则、定时器名称（T1、T2、T4、Timer A–K）、角色缩写（UAC、UAS、UA、B2BUA、TU）、Option Tag、参数名与报文字面量一律保留英文原文。代码块中的报文示例、ABNF 语法、图形与表格按原文保留，不作翻译，以保证协议语法精确。
3. **RFC 2119 规范性关键词**：按 BCP 14 / RFC 2119 的通行中译：

| 英文 | 中文译法 | 含义 |
| --- | --- | --- |
| MUST / REQUIRED / SHALL | 必须 | 绝对要求 |
| MUST NOT / SHALL NOT | 不得 | 绝对禁止 |
| SHOULD / RECOMMENDED | 应当 / 推荐 | 一般情况下必须满足，但存在合理例外 |
| SHOULD NOT / NOT RECOMMENDED | 不建议 / 不推荐 | 一般情况下不得采用，但存在合理例外 |
| MAY / OPTIONAL | 可以 / 可选 | 真正可选 |

4. **术语一致性**：全文采用统一术语，主要对照见下表；英文原文中的章节引用（如 "Section 17.1.1.2"）、参考文献编号（如 `[2]`）保留原形式。
5. **译者注**：仅在必要时以「译者注」显式标注，与原文正文区分。

## 核心术语对照表

| 英文术语 | 中文译法 | 说明 |
| --- | --- | --- |
| Address-of-Record (AOR) | 记录地址（AOR） | 指向位置服务的 SIP/SIPS URI，通常即用户的「公开地址」 |
| Back-to-Back User Agent (B2BUA) | 背靠背用户代理（B2BUA） | 同时扮演 UAS 与 UAC 并维护对话状态的逻辑实体 |
| Call | 呼叫 | 对端之间通信的非正式称谓 |
| Call Leg | 呼叫支路 | dialog 的旧称，RFC 3261 不再使用 |
| Call Stateful Proxy | 呼叫有状态代理 | 从初始 INVITE 到终止 BYE 全程保留对话状态的代理 |
| Client | 客户端 | 发送 SIP 请求、接收 SIP 响应的网元 |
| Conference | 会议 | 包含多个参与者的多媒体会话 |
| Core | 核心 | 特定类型 SIP 实体的专有功能集合 |
| Dialog | 对话 | 两个 UA 之间持续一段时间的点对点 SIP 关系 |
| Downstream | 下游 | 事务内请求由 UAC 流向 UAS 的方向 |
| Final Response | 最终响应 | 终止 SIP 事务的响应（2xx–6xx） |
| Header / Header Field | 头 / 头字段 | SIP 消息中承载信息的部分 / 头中的组成项 |
| Header Field Row / Value | 头字段行 / 头字段值 | 头字段的具体行 / 单个值 |
| Home Domain | 归属域 | 为 SIP 用户提供服务的域 |
| Informational Response | 信息性响应 | 同临时响应 |
| Provisional Response | 临时响应 | 指示处理进展但不终止事务的响应（1xx） |
| Initiator / Calling Party / Caller | 发起方 / 主叫方 / 主叫用户 | 用 INVITE 发起会话（及对话）的一方 |
| Invitee / Called Party / Callee | 被邀请方 / 被叫方 / 被叫用户 | 接收 INVITE 以建立新会话的一方 |
| Location Service | 位置服务 | 保存 AOR 到联系地址绑定关系的数据库 |
| Loop | 环路 | 请求再次到达同一代理且处理决策不变的错误情形 |
| Loose Routing / Loose Router | 松散路由 / 松散路由器 | 按本规范处理 Route 头字段的路由机制 |
| Message | 消息 | SIP 网元间按协议发送的数据，分为请求与响应 |
| Method | 方法 | 请求期望在服务器上调用的主功能 |
| Outbound Proxy | 出站代理 | 接收客户端请求的首选代理，未必由 Request-URI 解析得到 |
| Parallel Search | 并行查找 | 代理同时向多个可能位置发出请求 |
| Sequential Search | 顺序查找 | 代理逐个尝试联系地址，待前一个产生最终响应后再试下一个 |
| Proxy / Proxy Server | 代理 / 代理服务器 | 代表其他客户端发出请求的中介实体 |
| Recursion | 递归 | 客户端依据 3xx 响应的 Contact 头字段发起新请求 |
| Redirect Server | 重定向服务器 | 生成 3xx 响应、指引客户端联系另一组 URI 的 UAS |
| Registrar | 注册服务器 | 接收 REGISTER 请求并将信息写入位置服务的服务器 |
| Regular Transaction | 常规事务 | 方法非 INVITE、ACK、CANCEL 的事务 |
| Request / Response | 请求 / 响应 | 客户端发往服务器的消息 / 服务器返回客户端的消息 |
| Ringback | 回铃音 | 主叫侧应用播放的提示被叫正在振铃的信号音 |
| Route Set | 路由集 | 发送请求时必须经过的有序 SIP/SIPS URI 集合 |
| Server | 服务器 | 接收请求、提供服务并返回响应的网元 |
| Session | 会话 | 一组多媒体发送方、接收方及其间的数据流 |
| SIP Transaction | SIP 事务 | 客户端与服务器间从首个请求到最终响应的全部消息 |
| Spiral | 螺旋 | 请求再次到达同一代理但会导致不同处理决策的合法情形 |
| Stateful Proxy | 有状态代理 | 维护客户端及服务器事务状态机的代理 |
| Stateless Proxy | 无状态代理 | 不维护事务状态机、逐条转发消息且不重传的代理 |
| Strict Routing | 严格路由 | RFC 2543 的 Route 处理规则，本规范不采用 |
| Target Refresh Request | 目标刷新请求 | 对话内可修改远端目标的请求 |
| Transaction User (TU) | 事务用户（TU） | 位于事务层之上的协议处理层 |
| Upstream | 上游 | 事务内响应由 UAS 流回 UAC 的方向 |
| URL-encoded | URL 编码 | 按 RFC 2396 第 2.4 节编码的字符串 |
| User Agent (UA) | 用户代理（UA） | 可同时充当 UAC 与 UAS 的逻辑实体 |
| User Agent Client (UAC) | 用户代理客户端（UAC） | 创建新请求并使用客户端事务状态机发送的逻辑实体 |
| User Agent Server (UAS) | 用户代理服务端（UAS） | 对 SIP 请求生成响应的逻辑实体 |
| UAC Core / UAS Core | UAC 核心 / UAS 核心 | 位于事务层与传输层之上的 UAC/UAS 处理功能集合 |
| Binding | 绑定 | AOR 与联系地址之间的关联 |
| Contact Address | 联系地址 | 可直接到达用户的 URI |
| Transaction Layer / Transport Layer | 事务层 / 传输层 | SIP 分层架构中的事务处理层 / 网络传输层 |

# 1 引言

互联网上有许多应用需要创建和管理会话，其中会话被视作一组参与者之间的数据交换。这些应用的实现之所以复杂，是因为参与者的实际行为：用户可能在多个端点之间移动、可能有多个可寻址的名称、可能使用若干不同的媒体进行通信——有时还是同时进行的。已经有许多协议被制定出来，用于承载各种形式的实时多媒体会话数据，例如语音、视频或文本消息。会话发起协议（Session Initiation Protocol，SIP）与这些协议协同工作：它使互联网端点（称为用户代理）能够相互发现，并就它们希望共享的会话特征达成一致。为了定位潜在的会话参与者并实现其他功能，SIP 使得构建一类网络主机（称为代理服务器）的基础设施成为可能，用户代理可以向其发送注册、会话邀请及其他请求。SIP 是一个灵活、通用的工具，用于创建、修改和终止会话，其工作独立于底层传输协议，也不依赖于所建立会话的类型。

# 2 SIP 功能概览

SIP 是一种应用层控制协议，能够建立、修改和终止多媒体会话（会议），例如互联网电话呼叫。SIP 还可以邀请参与者加入已经存在的会话（如组播会议）。媒体可以被添加到现有会话中，也可以从现有会话中移除。SIP 透明地支持名称映射与重定向服务，从而支持个人移动性 [27]——无论用户处于何种网络位置，都可以保持一个对外可见的统一标识符。

SIP 支持建立和终止多媒体通信的五个方面：

- **用户定位（User location）**：确定用于通信的端系统；
- **用户可用性（User availability）**：确定被叫方是否愿意参与通信；
- **用户能力（User capabilities）**：确定要使用的媒体及媒体参数；
- **会话建立（Session setup）**：「振铃」，并在主叫方与被叫方两端建立会话参数；
- **会话管理（Session management）**：包括会话的转接与终止、修改会话参数以及调用服务。

SIP 并非垂直一体化的通信系统。相反，它是可以与其他 IETF 协议组合使用、以构建完整多媒体架构的一个组件。典型的这类架构会包含如下协议：用于传输实时数据并提供 QoS 反馈的实时传输协议（Real-time Transport Protocol，RTP，RFC 1889 [28]）、用于控制流媒体传送的实时流协议（Real-Time Streaming Protocol，RTSP，RFC 2326 [29]）、用于控制通往公共交换电话网（PSTN）网关的媒体网关控制协议（Media Gateway Control Protocol，MEGACO，RFC 3015 [30]），以及用于描述多媒体会话的会话描述协议（Session Description Protocol，SDP，RFC 2327 [1]）。因此，应当将 SIP 与其他协议配合使用，以便向用户提供完整服务。然而，SIP 的基本功能与运行并不依赖其中任何一个协议。

SIP 本身不提供服务，而是提供可用于实现各种服务的原语。例如，SIP 可以定位用户并将一个不透明对象投递到其当前位置。如果利用这一原语投递以 SDP 编写的会话描述，端点之间便能就会话参数达成一致；如果用同一原语同时投递主叫照片与会话描述，则可以轻松实现「来电显示」服务。如本例所示，单个原语通常可用于提供多种不同服务。

SIP 不提供会议控制服务（如发言权控制或投票），也不规定会议应当如何管理。SIP 可用于发起一个使用其他会议控制协议的会话。由于 SIP 消息及其建立的会话可能穿过完全不同的网络，SIP 既不能、也不提供任何形式的网络资源预留能力。

所提供服务的性质使安全尤为重要。为此，SIP 提供一套安全服务，包括拒绝服务防护、认证（用户到用户以及代理到用户）、完整性保护，以及加密与隐私服务。

SIP 同时支持 IPv4 和 IPv6。

# 3 术语

本文档中，关键词 "MUST"、"MUST NOT"、"REQUIRED"、"SHALL"、"SHALL NOT"、"SHOULD"、"SHOULD NOT"、"RECOMMENDED"、"NOT RECOMMENDED"、"MAY" 和 "OPTIONAL" 应按 BCP 14、RFC 2119 [2] 所述解释，并用以标明符合 SIP 规范的实现所需满足的要求级别。

# 4 操作概览

本节通过简单示例介绍 SIP 的基本操作。本节属于教程性质，不包含任何规范性声明。

第一个示例展示 SIP 的基本功能：定位端点、发出通信意愿信令、协商会话参数以建立会话，以及会话建立后将其拆除。

图 1 给出两个用户 Alice 与 Bob 之间 SIP 消息交换的典型示例。（每条消息均以字母 "F" 加一个编号标注，供正文引用。）在本例中，Alice 使用其 PC 上的 SIP 应用（称为软电话）通过互联网呼叫 Bob 的 SIP 电话。图中还显示了两台分别代表 Alice 与 Bob 协助建立会话的 SIP 代理服务器。这种典型布局通常称为「SIP 梯形」，如图 1 中虚线所示的几何形状。

Alice 使用 Bob 的 SIP 身份「呼叫」Bob，该身份是一种称为 SIP URI 的统一资源标识符（URI）。SIP URI 定义于 Section 19.1，其形式与电子邮件地址相似，通常包含用户名和主机名。本例中为 `sip:bob@biloxi.com`，其中 `biloxi.com` 是 Bob 的 SIP 服务提供商的域。Alice 的 SIP URI 为 `sip:alice@atlanta.com`。Alice 可能键入了 Bob 的 URI，也可能点击了超链接或地址簿中的条目。SIP 还提供一种安全的 URI，称为 SIPS URI，例如 `sips:bob@biloxi.com`。呼叫 SIPS URI 可保证从主叫方到被叫方所在域的全部 SIP 消息均使用安全的加密传输（即 TLS）承载；从该域起，请求仍以安全方式发送至被叫方，但具体安全机制取决于被叫方所在域的策略。

SIP 基于类似 HTTP 的请求/响应事务模型。每个事务由一条调用服务器上特定方法（或功能）的请求以及至少一条响应组成。在本例中，事务始于 Alice 的软电话向 Bob 的 SIP URI 发送 INVITE 请求。INVITE 是 SIP 方法之一，用于指定请求方（Alice）希望服务器（Bob）执行的动作。INVITE 请求包含若干头字段。头字段是具名属性，为消息提供附加信息。INVITE 中出现的头字段包括该呼叫的唯一标识符、目的地址、Alice 的地址，以及关于 Alice 希望与 Bob 建立的会话类型的信息。该 INVITE（图 1 中的消息 F1）可能如下所示：

```text
                     atlanta.com  . . . biloxi.com
                 .      proxy              proxy     .
               .                                       .
       Alice's  . . . . . . . . . . . . . . . . . . . .  Bob's
      softphone                                        SIP Phone
         |                |                |                |
         |    INVITE F1   |                |                |
         |--------------->|    INVITE F2   |                |
         |  100 Trying F3 |--------------->|    INVITE F4   |
         |<---------------|  100 Trying F5 |--------------->|
         |                |<-------------- | 180 Ringing F6 |
         |                | 180 Ringing F7 |<---------------|
         | 180 Ringing F8 |<---------------|     200 OK F9  |
         |<---------------|    200 OK F10  |<---------------|
         |    200 OK F11  |<---------------|                |
         |<---------------|                |                |
         |                       ACK F12                    |
         |------------------------------------------------->|
         |                   Media Session                  |
         |<================================================>|
         |                       BYE F13                    |
         |<-------------------------------------------------|
         |                     200 OK F14                   |
         |------------------------------------------------->|
         |                                                  |

         Figure 1: SIP session setup example with SIP trapezoid
```

```text
      INVITE sip:bob@biloxi.com SIP/2.0
      Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bK776asdhds
      Max-Forwards: 70
      To: Bob <sip:bob@biloxi.com>
      From: Alice <sip:alice@atlanta.com>;tag=1928301774
      Call-ID: a84b4c76e66710@pc33.atlanta.com
      CSeq: 314159 INVITE
      Contact: <sip:alice@pc33.atlanta.com>
      Content-Type: application/sdp
      Content-Length: 142
```

```text
      (Alice's SDP not shown)
```

文本编码消息的第一行包含方法名（INVITE），其后的各行是头字段列表。本例仅包含必需的最小头字段集合。各头字段简述如下：

Via 包含 Alice 期望接收该请求响应的地址（`pc33.atlanta.com`），还包含一个标识此事务的 `branch` 参数。

To 包含显示名（Bob）以及请求最初指向的 SIP 或 SIPS URI（`sip:bob@biloxi.com`）。显示名的描述见 RFC 2822 [3]。

From 同样包含显示名（Alice）以及指明请求发起者的 SIP 或 SIPS URI（`sip:alice@atlanta.com`）。该头字段还带有一个 `tag` 参数，其值为软电话添加到 URI 中的随机字符串（`1928301774`），用于标识目的。

Call-ID 包含此呼叫的全局唯一标识符，由随机字符串与软电话的主机名或 IP 地址组合生成。To tag、From tag 与 Call-ID 三者组合起来完整定义了 Alice 与 Bob 之间的点对点 SIP 关系，称为对话（dialog）。

CSeq（Command Sequence，命令序列）包含一个整数和一个方法名。对话内每发出一个新请求，CSeq 编号递增，是传统的序列号。

Contact 包含一个 SIP 或 SIPS URI，表示可直接联系 Alice 的路由，通常由「用户名@完全限定域名（FQDN）」构成。虽然推荐使用 FQDN，但许多端系统没有注册域名，因此允许使用 IP 地址。Via 头字段告知其他网元将响应发往何处，而 Contact 头字段则告知其他网元将后续请求发往何处。

Max-Forwards 用于限制请求到达目的地之前可经过的跳数。它由一个整数构成，每经过一跳减一。

Content-Type 包含消息体的类型描述（本例未展示）。

Content-Length 包含消息体的八位组（字节）数。

SIP 头字段的完整集合定义于 Section 20。

会话的细节（例如媒体类型、编解码器或采样率）不使用 SIP 描述。相反，SIP 消息的消息体包含以某种其他协议格式编码的会话描述，其中一种格式是会话描述协议（SDP，RFC 2327 [1]）。该 SDP 消息（示例中未展示）由 SIP 消息承载，其方式类似于电子邮件消息携带文档附件，或 HTTP 消息携带网页。

由于软电话既不知道 Bob 的位置，也不知道 `biloxi.com` 域中 SIP 服务器的地址，因此软电话将 INVITE 发往服务于 Alice 所在域 `atlanta.com` 的 SIP 服务器。`atlanta.com` SIP 服务器的地址既可能在 Alice 的软电话中预先配置，也可能通过例如 DHCP 自动发现。

`atlanta.com` SIP 服务器是一类称为代理服务器的 SIP 服务器。代理服务器接收 SIP 请求并代表请求方转发。在本例中，代理服务器收到 INVITE 请求后，向 Alice 的软电话回送 `100 (Trying)` 响应。`100 (Trying)` 表示 INVITE 已被收到，代理正在代其将 INVITE 路由至目的地。SIP 响应使用三位数字代码加一段描述性短语。该响应包含与 INVITE 相同的 To、From、Call-ID、CSeq 以及 Via 中的 `branch` 参数，使 Alice 的软电话能够将此响应与已发送的 INVITE 关联起来。`atlanta.com` 代理服务器通过某种特定类型的 DNS（域名服务）查询找到服务于 `biloxi.com` 域的 SIP 服务器（见 [4]），从而获得 `biloxi.com` 代理服务器的 IP 地址，并将 INVITE 请求转发（代理）至该处。转发请求之前，`atlanta.com` 代理服务器追加一个包含自身地址的 Via 头字段值（该 INVITE 的第一个 Via 中已有 Alice 的地址）。`biloxi.com` 代理服务器收到 INVITE 后，向 `atlanta.com` 代理服务器回送 `100 (Trying)` 响应，表明已收到 INVITE 并正在处理请求。该代理服务器查询一个通常称为位置服务的数据库，其中包含 Bob 当前的 IP 地址（下一节将说明该数据库如何被填充）。随后 `biloxi.com` 代理服务器在 INVITE 中再追加一个包含自身地址的 Via 头字段值，并将其代理至 Bob 的 SIP 电话。

Bob 的 SIP 电话收到 INVITE 后，向 Bob 提示来自 Alice 的呼入，以便 Bob 决定是否接听，即 Bob 的电话振铃。Bob 的 SIP 电话以 `180 (Ringing)` 响应指示这一状态，该响应沿两个代理以相反方向回传。每个代理依据 Via 头字段确定响应的发送目标，并从顶部移除自身地址。其结果是，尽管路由初始 INVITE 时需要 DNS 与位置服务查询，但 `180 (Ringing)` 响应无需查询、也无需代理维护状态即可返回主叫方。这一设计还有一个理想特性：凡是见到 INVITE 的每个代理，也会见到该 INVITE 的所有响应。

当 Alice 的软电话收到 `180 (Ringing)` 响应时，可能通过音频回铃音或在 Alice 屏幕上显示消息，将此信息呈现给 Alice。

在本例中，Bob 决定接听呼叫。当他拿起听筒时，其 SIP 电话发送 `200 (OK)` 响应，表示呼叫已接听。`200 (OK)` 的消息体包含 Bob 愿意与 Alice 建立的会话类型所对应的 SDP 媒体描述。由此形成 SDP 消息的两阶段交换：Alice 向 Bob 发送一个，Bob 再向 Alice 回送一个。这种两阶段交换提供了基本的协商能力，基于简单的 SDP 提供/应答（offer/answer）模型。如果 Bob 不愿接听或正忙于另一通呼叫，则会发送错误响应而非 `200 (OK)`，从而不会建立媒体会话。SIP 响应代码的完整清单见 Section 21。Bob 发出的 `200 (OK)`（图 1 中的消息 F9）可能如下所示：

```text
      SIP/2.0 200 OK
      Via: SIP/2.0/UDP server10.biloxi.com
         ;branch=z9hG4bKnashds8;received=192.0.2.3
      Via: SIP/2.0/UDP bigbox3.site3.atlanta.com
         ;branch=z9hG4bK77ef4c2312983.1;received=192.0.2.2
      Via: SIP/2.0/UDP pc33.atlanta.com
         ;branch=z9hG4bK776asdhds ;received=192.0.2.1
      To: Bob <sip:bob@biloxi.com>;tag=a6c85cf
      From: Alice <sip:alice@atlanta.com>;tag=1928301774
      Call-ID: a84b4c76e66710@pc33.atlanta.com
      CSeq: 314159 INVITE
      Contact: <sip:bob@192.0.2.4>
      Content-Type: application/sdp
      Content-Length: 131
```

```text
      (Bob's SDP not shown)
```

响应的第一行包含响应代码（200）和原因短语（OK），其余各行是头字段。Via、To、From、Call-ID 和 CSeq 头字段从 INVITE 请求复制而来。（共有三个 Via 头字段值：一个由 Alice 的 SIP 电话添加，一个由 `atlanta.com` 代理添加，一个由 `biloxi.com` 代理添加。）Bob 的 SIP 电话在 To 头字段中加入了一个 `tag` 参数。该 tag 将被两端一并纳入对话，并出现在此呼叫后续的所有请求与响应中。Contact 头字段包含一个可直接到达 Bob 的 SIP 电话的 URI。Content-Type 与 Content-Length 指向携带 Bob 的 SDP 媒体信息的消息体（未展示）。

除本例所示的 DNS 与位置服务查询外，代理服务器还可以作出灵活的「路由决策」来决定将请求发往何处。例如，如果 Bob 的 SIP 电话返回 `486 (Busy Here)` 响应，`biloxi.com` 代理服务器可以将 INVITE 代理至 Bob 的语音信箱服务器。代理服务器也可以同时向多个位置发送 INVITE，这种并行查找称为分叉（forking）。

在本例中，`200 (OK)` 沿两个代理回传并被 Alice 的软电话接收，软电话随即停止回铃音并指示呼叫已接听。最后，Alice 的软电话向 Bob 的 SIP 电话发送确认消息 ACK，以确认收到最终响应（`200 (OK)`）。本例中 ACK 由 Alice 的软电话直接发往 Bob 的 SIP 电话，绕过了两台代理。这是因为双方端点已通过 INVITE/200 (OK) 交换从 Contact 头字段获知了对方地址，而在发送初始 INVITE 时这些信息尚不可知。两台代理所执行的查询不再需要，因此代理退出了呼叫流程。至此完成了用于建立 SIP 会话的 INVITE/200/ACK 三次握手。会话建立的完整细节见 Section 13。

Alice 与 Bob 的媒体会话现已开始，双方按 SDP 交换中商定的格式发送媒体包。一般而言，端到端媒体包与 SIP 信令消息经过不同的路径。

会话期间，Alice 或 Bob 均可决定改变媒体会话的特征。这通过发送携带新媒体描述的 re-INVITE 来实现。该 re-INVITE 引用既有对话，使对方知道这是要修改现有会话而非建立新会话。对方发送 `200 (OK)` 接受变更，请求方再以 ACK 响应 `200 (OK)`。如果对方不接受变更，则发送诸如 `488 (Not Acceptable Here)` 的错误响应，该响应同样会收到 ACK。但 re-INVITE 的失败不会导致现有呼叫失败——会话继续按此前协商的特征进行。会话修改的完整细节见 Section 14。

呼叫结束时，Bob 先挂断并生成 BYE 消息。该 BYE 再次绕过代理，直接路由至 Alice 的软电话。Alice 以 `200 (OK)` 响应确认收到 BYE，从而终止会话与 BYE 事务。此处不发送 ACK——ACK 仅用于响应对 INVITE 请求的响应。INVITE 之所以需要这种特殊处理，原因将在后文讨论，涉及 SIP 的可靠性机制、振铃电话被接听可能耗费的时间以及分叉。正因如此，SIP 中的请求处理常被划分为 INVITE 与非 INVITE 两类，后者指除 INVITE 之外的所有方法。会话终止的完整细节见 Section 15。

Section 24.2 完整描述了图 1 所示的全部消息。

在某些情况下，让 SIP 信令路径中的代理在会话持续期间看到端点之间的全部消息是有用的。例如，如果 `biloxi.com` 代理希望在初始 INVITE 之后仍留在 SIP 消息路径中，它会在 INVITE 中加入一个必需的路由头字段 Record-Route，其中包含一个解析到该代理主机名或 IP 地址的 URI。Bob 的 SIP 电话以及（由于 Record-Route 头字段在 `200 (OK)` 中被回传）Alice 的软电话都会收到此信息，并在对话存续期间加以保存。此后 `biloxi.com` 代理服务器将接收并代理 ACK、BYE 以及对 BYE 的 `200 (OK)`。每个代理可以独立决定接收后续消息，这些消息将穿过所有选择接收它们的代理。这一能力常用于提供通话中功能的代理。

注册（Registration）是 SIP 中另一项常见操作。注册是 `biloxi.com` 服务器获知 Bob 当前位置的一种方式。在初始化时以及按固定周期，Bob 的 SIP 电话向 `biloxi.com` 域中称为 SIP 注册服务器（registrar）的服务器发送 REGISTER 消息。REGISTER 消息将 Bob 的 SIP 或 SIPS URI（`sip:bob@biloxi.com`）与他当前登录的机器（在 Contact 头字段中以 SIP 或 SIPS URI 传达）关联起来。注册服务器将该关联（也称为绑定，binding）写入称为位置服务的数据库，供 `biloxi.com` 域中的代理使用。通常，某域的注册服务器与该域的代理部署在同一处。需要明确的重要概念是：SIP 各类服务器之间的区别是逻辑上的，而非物理上的。

Bob 并不限于从单一设备注册。例如，他家中的 SIP 电话和办公室的 SIP 电话都可以发送注册。这些信息一并存储在位置服务中，使代理能够执行多种类型的查找来定位 Bob。同样，同一设备上也可以同时注册多个用户。

位置服务只是一个抽象概念。它通常包含这样的信息：代理输入一个 URI，即可获得零个或多个 URI，从而得知将请求发往何处。注册是生成此类信息的一种方式，但并非唯一方式；管理员可按需配置任意映射函数。

最后需要指出，在 SIP 中，注册用于路由入站 SIP 请求，对授权出站请求不起任何作用。授权与认证在 SIP 中要么按请求逐一通过质询/响应（challenge/response）机制处理，要么使用 Section 26 讨论的更低层方案处理。

本注册示例的完整 SIP 消息细节见 Section 24.1。

SIP 的其他操作（例如使用 OPTIONS 查询 SIP 服务器或客户端的能力，或使用 CANCEL 取消未决请求）将在后续章节介绍。

# 5 协议结构

SIP 采用分层协议结构，这意味着其行为通过一组相对独立、彼此仅松散耦合的处理阶段来描述。出于表述目的，协议行为被描述为若干层，以便在单一章节中描述各网元共有的功能。这并不以任何方式限定实现方式。当我们说某个网元「包含」某一层时，是指它符合该层所定义的规则集合。

并非协议规定的每个网元都包含全部层次。此外，SIP 规定的网元是逻辑网元，而非物理网元；一个物理实现可以选择扮演不同的逻辑网元，甚至可以逐事务切换角色。

SIP 的最底层是语法与编码层，其编码采用扩充巴科斯-诺尔范式（augmented Backus-Naur Form，BNF）语法规定。完整 BNF 见 Section 25，SIP 消息结构概览见 Section 7。

第二层是传输层。它定义客户端如何发送请求、接收响应，以及服务器如何通过网络接收请求、发送响应。所有 SIP 网元都包含传输层。传输层描述见 Section 18。

第三层是事务层。事务是 SIP 的一个基本组成部分。事务是指由客户端事务（借助传输层）发往服务器事务的一条请求，以及由服务器事务发回客户端的对该请求的所有响应。事务层负责应用层重传、响应与请求的匹配以及应用层超时。用户代理客户端（UAC）完成的任何任务都通过一系列事务实现。事务的讨论见 Section 17。用户代理与有状态代理都包含事务层，无状态代理不包含事务层。事务层有客户端组件（称为客户端事务）和服务器组件（称为服务器事务），各自以有限状态机表示，用于加工处理特定请求。

事务层之上称为事务用户（transaction user，TU）。除无状态代理外，每个 SIP 实体都是事务用户。当 TU 希望发送请求时，它创建一个客户端事务实例，并将请求连同目标 IP 地址、端口及所用传输协议一起传递给该实例。创建客户端事务的 TU 也可以取消该事务。当客户端取消事务时，它请求服务器停止进一步处理、回退至事务发起之前的状态，并针对该事务生成特定的错误响应。这通过 CANCEL 请求完成；CANCEL 自身构成一个独立事务，但引用待取消的事务（Section 9）。

SIP 网元（即用户代理客户端与服务端、无状态与有状态代理以及注册服务器）各自包含一个核心（core），以彼此区分。除无状态代理的核心外，所有核心都是事务用户。尽管 UAC 与 UAS 核心的行为取决于具体方法，但存在适用于所有方法的通用规则（Section 8）：对 UAC 而言，这些规则支配请求的构造；对 UAS 而言，则支配请求的处理与响应的生成。由于注册在 SIP 中扮演重要角色，处理 REGISTER 的 UAS 被赋予专门名称「注册服务器」。Section 10 描述 REGISTER 方法的 UAC 与 UAS 核心行为；Section 11 描述用于确定 UA 能力的 OPTIONS 方法的 UAC 与 UAS 核心行为。

某些其他请求在对话内发送。对话（dialog）是两个用户代理之间持续一段时间的点对点 SIP 关系，它便于消息排序以及用户代理之间请求的正确路由。本规范中定义建立对话的唯一方法是 INVITE 方法。当 UAC 发送位于对话上下文中的请求时，除遵循 Section 8 讨论的通用 UAC 规则外，还需遵循对话内请求的规则。Section 12 讨论对话，给出对话的建立与维护规程，以及对话内请求的构造。

SIP 中最重要的方法是 INVITE，用于在参与者之间建立会话。会话是一组参与者及其之间为通信目的而存在的媒体流集合。Section 13 讨论如何发起会话，从而产生一个或多个 SIP 对话；Section 14 讨论如何通过对话内的 INVITE 请求修改会话特征；最后，Section 15 讨论如何终止会话。

Section 8、10、11、12、13、14 和 15 的规程完全针对 UA 核心（Section 9 描述的取消机制同时适用于 UA 核心与代理核心）。Section 16 讨论代理网元，它负责促进用户代理之间的消息路由。

# 6 定义

以下术语对 SIP 具有特殊意义。

- **Address-of-Record（记录地址，AOR）**：记录地址（AOR）是指向某个带有位置服务之域的 SIP 或 SIPS URI，该位置服务可将此 URI 映射为用户可能所在的另一个 URI。通常，位置服务通过注册来填充。AOR 常被视为用户的「公开地址」。
- **Back-to-Back User Agent（背靠背用户代理，B2BUA）**：背靠背用户代理（B2BUA）是一种逻辑实体，它接收请求并以用户代理服务端（UAS）身份处理该请求。为确定应如何应答该请求，它又作为用户代理客户端（UAC）生成请求。与代理服务器不同，它维护对话状态，并且必须参与在其所建立对话上发送的所有请求。由于它是 UAC 与 UAS 的串联，其行为无需额外显式定义。
- **Call（呼叫）**：呼叫是对端之间某种通信的非正式称谓，通常为多媒体会话而建立。
- **Call Leg（呼叫支路）**：对话 `[31]` 的另一种名称；本规范不再使用。
- **Call Stateful（呼叫有状态）**：若代理从发起 INVITE 到终止 BYE 请求期间一直为某对话保留状态，则称其为呼叫有状态代理。呼叫有状态代理必定是事务有状态代理，但反之未必成立。
- **Client（客户端）**：客户端是发送 SIP 请求并接收 SIP 响应的任何网元。客户端可以直接与自然人用户交互，也可以不交互。用户代理客户端与代理都是客户端。
- **Conference（会议）**：包含多个参与者的多媒体会话（见下文）。
- **Core（核心）**：核心指特定类型 SIP 实体专有的功能，即有状态或无状态代理、用户代理或注册服务器各自专有的功能。除无状态代理的核心外，所有核心都是事务用户。
- **Dialog（对话）**：对话是两个 UA 之间持续一段时间的点对点 SIP 关系。对话由 SIP 消息建立，例如对 INVITE 请求的 2xx 响应。对话由呼叫标识符、本地 tag 与远端 tag 标识。在 RFC 2543 中，对话曾称为呼叫支路（call leg）。
- **Downstream（下游）**：事务内消息转发的一个方向，指请求从用户代理客户端流向用户代理服务端的方向。
- **Final Response（最终响应）**：终止 SIP 事务的响应，与不终止事务的临时响应相对。所有 2xx、3xx、4xx、5xx 与 6xx 响应均为最终响应。
- **Header（头）**：头是 SIP 消息中承载关于该消息之信息的组成部分，其结构为一系列头字段。
- **Header Field（头字段）**：SIP 消息头的组成项。一个头字段可以出现为一个或多个头字段行。头字段行由头字段名称与零个或多个头字段值构成；同一给定头字段行中的多个头字段值以逗号分隔。某些头字段只能有单个头字段值，因而总是只出现为单行头字段。
- **Header Field Value（头字段值）**：单个值；一个头字段由零个或多个头字段值组成。
- **Home Domain（归属域）**：为 SIP 用户提供服务的域。典型情况下，即注册记录地址（AOR）的 URI 中出现的域。
- **Informational Response（信息性响应）**：同临时响应。
- **Initiator, Calling Party, Caller（发起方、主叫方、主叫用户）**：以 INVITE 请求发起会话（及对话）的一方。主叫方自发送建立对话的初始 INVITE 起，直至该对话终止，一直保持此角色。
- **Invitation（邀请）**：即 INVITE 请求。
- **Invitee, Invited User, Called Party, Callee（被邀请方、被邀请用户、被叫方、被叫用户）**：为建立新会话而接收 INVITE 请求的一方。被叫方自收到 INVITE 起，直至该 INVITE 建立的对话终止，一直保持此角色。
- **Location Service（位置服务）**：SIP 重定向服务器或代理服务器用来获取被叫方可能位置信息的服务。它包含记录地址键到零个或多个联系地址的绑定列表。这些绑定可通过多种方式创建和删除；本规范定义了一种更新绑定的 REGISTER 方法。
- **Loop（环路）**：到达某代理、被转发后又回到同一代理的请求。当它第二次到达时，其 Request-URI 与第一次完全相同，且影响代理运行的其他头字段也未改变，因此代理将对该请求作出与第一次相同的处理决策。环路请求属于错误，协议中描述了检测与处理它的规程。
- **Loose Routing（松散路由）**：若代理遵循本规范定义的 Route 头字段处理规程，则称其为松散路由。这些规程将请求的目的地（位于 Request-URI 中）与沿途需要经过的代理集合（位于 Route 头字段中）分离开来。符合这些机制的代理也称为松散路由器（loose router）。
- **Message（消息）**：作为协议一部分在 SIP 网元之间发送的数据。SIP 消息要么是请求，要么是响应。
- **Method（方法）**：请求期望在服务器上调用的主功能。方法承载于请求消息本身之中。例如 INVITE 和 BYE。
- **Outbound Proxy（出站代理）**：接收客户端请求的代理，即使它可能不是由 Request-URI 解析得到的服务器。通常，UA 会手工配置出站代理，或通过自动配置协议获知一个出站代理。
- **Parallel Search（并行查找）**：在并行查找中，代理收到入站请求后向可能的用户位置发出多个请求。与顺序查找（发出一个请求并等待最终响应后再发下一个）不同，并行查找无需等待先前请求的结果即可发出请求。
- **Provisional Response（临时响应）**：服务器用来指示处理进展、但不终止 SIP 事务的响应。1xx 响应是临时响应，其他响应均视为最终响应。
- **Proxy, Proxy Server（代理、代理服务器）**：为代表其他客户端发出请求而同时充当服务器与客户端的中介实体。代理服务器主要承担路由角色，即确保请求被发往「更靠近」目标用户的另一个实体。代理还可用于实施策略（例如确认用户是否被允许发起呼叫）。代理在转发请求之前会解析并在必要时重写请求消息的特定部分。
- **Recursion（递归）**：当客户端针对 3xx 响应向该响应 Contact 头字段中的一个或多个 URI 生成新请求时，称为在 3xx 响应上进行递归。
- **Redirect Server（重定向服务器）**：对其收到的请求生成 3xx 响应、指引客户端联系另一组 URI 的用户代理服务端。
- **Registrar（注册服务器）**：接收 REGISTER 请求，并将这些请求中携带的信息写入其所管辖域的位置服务的服务器。
- **Regular Transaction（常规事务）**：方法不是 INVITE、ACK 或 CANCEL 的任何事务。
- **Request（请求）**：由客户端发往服务器、用于调用特定操作的 SIP 消息。
- **Response（响应）**：由服务器发往客户端、用于指示客户端所发请求状态的 SIP 消息。
- **Ringback（回铃音）**：由主叫方应用产生的信号音，指示被叫方正被提示（振铃）。
- **Route Set（路由集）**：有序 SIP 或 SIPS URI 的集合，表示发送特定请求时必须经过的代理列表。路由集既可通过 Record-Route 等头字段学习获得，也可通过配置获得。
- **Server（服务器）**：接收请求以提供服务并向这些请求回送响应的网元。服务器的例子包括代理、用户代理服务端、重定向服务器与注册服务器。
- **Sequential Search（顺序查找）**：在顺序查找中，代理服务器按顺序逐个尝试联系地址，只有前一个产生最终响应后才继续尝试下一个。2xx 或 6xx 类最终响应总是终止顺序查找。
- **Session（会话）**：引自 SDP 规范：「多媒体会话是一组多媒体发送方与接收方，以及从发送方流向接收方的数据流。多媒体会议是多媒体会话的一个例子。」（RFC 2327 [1]）（SDP 所定义的会话可包含一个或多个 RTP 会话。）按此定义，被叫方可以被不同呼叫多次邀请加入同一会话。若使用 SDP，会话由 SDP 的用户名、会话 ID、网络类型、地址类型以及 origin 字段中的地址元素拼接起来定义。
- **SIP Transaction（SIP 事务）**：发生在客户端与服务器之间，包含从客户端发往服务器的首个请求，直至服务器发回客户端的最终（非 1xx）响应之间的全部消息。若请求为 INVITE 且最终响应为非 2xx，事务还包括对该响应的 ACK。对 INVITE 请求的 2xx 响应所发送的 ACK 属于一个独立事务。
- **Spiral（螺旋）**：被路由至某代理、继续转发后又再次到达该代理，但此次与原始请求存在差异、从而导致不同处理决策的 SIP 请求。典型情况下，这意味着该请求的 Request-URI 与上次到达时不同。与环路不同，螺旋不是错误状态。典型成因是呼叫转移：用户呼叫 `joe@example.com`，`example.com` 代理将其转发至 Joe 的 PC，后者又将其转发至 `bob@example.com`，该请求被代理回 `example.com` 代理。但这并非环路，因为请求的目标已变为另一个用户，故视为螺旋，是合法状态。
- **Stateful Proxy（有状态代理）**：在处理请求期间维护本规范定义的客户端与服务器事务状态机的逻辑实体，也称事务有状态代理。有状态代理的行为在 Section 16 中进一步定义。（事务）有状态代理与呼叫有状态代理并非同一概念。
- **Stateless Proxy（无状态代理）**：处理请求时不维护本规范定义的客户端或服务器事务状态机的逻辑实体。无状态代理将收到的每个请求向下游转发、将收到的每个响应向上游转发。
- **Strict Routing（严格路由）**：若代理遵循 RFC 2543 及本 RFC 此前多个工作草案版本的 Route 处理规则，则称其为严格路由。该规则导致在存在 Route 头字段时代理会破坏 Request-URI 的内容。本规范不采用严格路由行为，而采用松散路由行为。执行严格路由的代理也称严格路由器（strict router）。
- **Target Refresh Request（目标刷新请求）**：对话内发送的目标刷新请求，定义为能够修改对话远端目标的请求。
- **Transaction User (TU)（事务用户）**：位于事务层之上的协议处理层。事务用户包括 UAC 核心、UAS 核心与代理核心。
- **Upstream（上游）**：事务内响应从用户代理服务端流回用户代理客户端的消息转发方向。
- **URL-encoded（URL 编码）**：按 RFC 2396 第 2.4 节 [5] 编码的字符串。
- **User Agent Client (UAC)（用户代理客户端）**：创建新请求并使用客户端事务状态机制发送该请求的逻辑实体。UAC 角色仅在该事务持续期间有效。换言之，若某段软件发起一个请求，则它在该事务期间充当 UAC；若它随后收到一个请求，则针对该事务的处理扮演用户代理服务端角色。
- **UAC Core（UAC 核心）**：位于事务层与传输层之上的、UAC 所需处理功能的集合。
- **User Agent Server (UAS)（用户代理服务端）**：对 SIP 请求生成响应的逻辑实体。该响应接受、拒绝或重定向该请求。此角色仅在该事务持续期间有效。换言之，若某段软件对请求作出响应，则它在该事务期间充当 UAS；若它随后生成一个请求，则针对该事务的处理扮演用户代理客户端角色。
- **UAS Core（UAS 核心）**：位于事务层与传输层之上的、UAS 所需处理功能的集合。
- **User Agent (UA)（用户代理）**：可同时充当用户代理客户端与用户代理服务端的逻辑实体。

UAC 与 UAS 角色，以及代理与重定向服务器的角色，都是逐事务定义的。例如，发起呼叫的用户代理在发送初始 INVITE 请求时充当 UAC，在收到来自被叫方的 BYE 请求时充当 UAS。类似地，同一段软件可以对一个请求充当代理服务器，而对下一个请求充当重定向服务器。

上述定义的代理、位置服务器与注册服务器均为逻辑实体；实现**可以**将它们合并到单个应用中。

# 7 SIP 消息

SIP 是基于文本的协议，使用 UTF-8 字符集（RFC 2279 [7]）。

一条 SIP 消息要么是客户端发往服务器的请求，要么是服务器发往客户端的响应。

请求（Section 7.1）与响应（Section 7.2）消息都采用 RFC 2822 [3] 的基本格式，尽管其字符集与具体语法有所不同（例如，SIP 允许出现并非合法 RFC 2822 头字段的头字段）。两类消息均由起始行、一个或多个头字段、表示头字段结束的空行以及可选的消息体组成。

```text
         generic-message  =  start-line
                             *message-header
                             CRLF
                             [ message-body ]
         start-line       =  Request-Line / Status-Line
```

起始行、每个消息头行以及空行**必须**以回车换行序列（CRLF）结束。注意，即使没有消息体，空行也**必须**存在。

除上述字符集差异外，SIP 的消息与头字段语法在很大程度上与 HTTP/1.1 相同。此处不再重复其语法与语义，而是使用 `[HX.Y]` 指代现行 HTTP/1.1 规范（RFC 2616 [8]）的 Section X.Y。

但 SIP 并非 HTTP 的扩展。

## 7.1 请求

SIP 请求以 Request-Line 作为起始行以示区别。Request-Line 包含方法名、Request-URI 和协议版本，各元素之间以单个空格（SP）分隔。

Request-Line 以 CRLF 结束。除行尾的 CRLF 序列外，不得出现 CR 或 LF。任何元素中均不得出现线性空白（LWS）。

```text
         Request-Line  =  Method SP Request-URI SP SIP-Version CRLF
```

- **Method（方法）**：本规范定义六种方法：REGISTER 用于注册联系信息；INVITE、ACK 与 CANCEL 用于建立会话；BYE 用于终止会话；OPTIONS 用于查询服务器能力。以标准跟踪 RFC 文档化的 SIP 扩展可以定义其他方法。
- **Request-URI**：Request-URI 是 Section 19.1 所述的 SIP 或 SIPS URI，或者是通用 URI（RFC 2396 [5]），指明本请求所寻址的用户或服务。Request-URI **不得**包含未转义的空格或控制字符，也**不得**用 "<>" 括起来。

```text
           SIP elements MAY support Request-URIs with schemes other than
           "sip" and "sips", for example the "tel" URI scheme of RFC
           2806 [9].  SIP elements MAY translate non-SIP URIs using any
           mechanism at their disposal, resulting in SIP URI, SIPS URI,
           or some other scheme.
```

- **SIP-Version（SIP 版本）**：请求与响应消息均包含所用 SIP 版本，并遵循 `[H3.1]` 关于版本排序、一致性要求与版本号升级的规定（其中 HTTP 替换为 SIP，HTTP/1.1 替换为 SIP/2.0）。为符合本规范，发送 SIP 消息的应用**必须**包含值为 `"SIP/2.0"` 的 SIP-Version。SIP-Version 字符串不区分大小写，但实现**必须**发送大写形式。

```text
           Unlike HTTP/1.1, SIP treats the version number as a literal
           string.  In practice, this should make no difference.
```

## 7.2 响应

SIP 响应以 Status-Line 作为起始行以示区别于请求。Status-Line 由协议版本、数字 Status-Code 及其关联的文本短语组成，各元素之间以单个 SP 分隔。

除末尾的 CRLF 序列外，不得出现 CR 或 LF。

```text
      Status-Line  =  SIP-Version SP Status-Code SP Reason-Phrase CRLF
```

Status-Code 是三位整数的结果代码，指示理解与满足请求的尝试结果。Reason-Phrase 旨在对 Status-Code 给出简短文字描述。Status-Code 供自动程序使用，而 Reason-Phrase 面向人类用户。客户端无需检查或显示 Reason-Phrase。

尽管本规范为原因短语给出了建议措辞，实现**可以**选用其他文本，例如采用请求的 Accept-Language 头字段所指示的语言。

Status-Code 的第一位定义响应类别，后两位不承担分类作用。因此，状态码介于 100 与 199 之间的任何响应称为「1xx 响应」，介于 200 与 299 之间的称为「2xx 响应」，以此类推。SIP/2.0 允许第一位取六个值：

- 1xx：临时（Provisional）—— 已收到请求，正在继续处理；
- 2xx：成功（Success）—— 动作已被成功接收、理解并接受；
- 3xx：重定向（Redirection）—— 需要采取进一步动作才能完成请求；
- 4xx：客户端错误（Client Error）—— 请求含有错误语法，或无法在此服务器上满足；
- 5xx：服务器错误（Server Error）—— 服务器未能满足一个看起来有效的请求；
- 6xx：全局失败（Global Failure）—— 请求无法在任何服务器上得到满足。

Section 21 定义这些类别并描述各个具体代码。

## 7.3 头字段

SIP 头字段在语法与语义上均类似于 HTTP 头字段。特别是，SIP 头字段遵循 `[H4.2]` 关于 message-header 的语法以及将头字段延续到多行的规则。不过，HTTP 中对后者的规定依赖于隐式空白与折行；本规范符合 RFC 2234 [10]，仅使用显式空白与折行作为语法的组成部分。

`[H4.2]` 还规定，同名且值为逗号分隔列表的多个头字段可合并为一个头字段。这同样适用于 SIP，但具体规则因语法不同而有所差异：具体而言，任何语法形式为

```text
      header  =  "header-name" HCOLON header-value *(COMMA header-value)
```

的 SIP 头，都允许将同名的多个头字段合并为逗号分隔列表。除头字段值为 `"*"` 的情形外，Contact 头字段允许逗号分隔列表。

### 7.3.1 头字段格式

头字段遵循与 RFC 2822 [3] Section 2.2 所给通用头格式相同的格式。每个头字段由字段名、冒号（":"）和字段值组成。

```text
      field-name: field-value
```

Section 25 中规定的 message-header 形式语法允许冒号两侧存在任意数量的空白；然而，实现应避免在字段名与冒号之间加入空格，并在冒号与字段值之间使用单个空格（SP）。

```text
      Subject:            lunch
      Subject      :      lunch
      Subject            :lunch
      Subject: lunch
```

因此，以上形式均有效且等价，但最后一种是首选形式。

头字段可以通过在每一个额外行前加至少一个 SP 或水平制表符（HT）来延续到多行。换行符与下一行开头的空白被视为单个 SP 字符。因此，以下形式等价：

```text
      Subject: I know you're there, pick up the phone and talk to me!
      Subject: I know you're there,
               pick up the phone
               and talk to me!
```

具有不同字段名的头字段之间的相对顺序并不重要。然而，**推荐**将代理处理所需的头字段（例如 Via、Route、Record-Route、Proxy-Require、Max-Forwards 和 Proxy-Authorization）置于消息靠前位置，以利于快速解析。同名头字段行之间的相对顺序则很重要。当且仅当某头字段的整个字段值被定义为逗号分隔列表（即遵循 Section 7.3 所定义的语法）时，消息中**可以**出现多个同名头字段行。必须能够将多个这样的头字段行合并为一个 `"field-name: field-value"` 对，方法是将后续每个字段值以逗号分隔追加到第一个字段值之后，且不得改变消息语义。此规则的例外是 WWW-Authenticate、Authorization、Proxy-Authenticate 和 Proxy-Authorization 头字段：这些名称的头字段行**可以**在消息中出现多行，但由于其语法不遵循 Section 7.3 所列的一般形式，**不得**合并为单个头字段行。

实现**必须**能够以「每行单值」与「逗号分隔值」两种形式的任意组合来处理同名的多个头字段行。

以下各组头字段行有效且彼此等价：

```text
      Route: <sip:alice@atlanta.com>
      Subject: Lunch
      Route: <sip:bob@biloxi.com>
      Route: <sip:carol@chicago.com>
```

```text
      Route: <sip:alice@atlanta.com>, <sip:bob@biloxi.com>
      Route: <sip:carol@chicago.com>
      Subject: Lunch
```

```text
      Subject: Lunch
      Route: <sip:alice@atlanta.com>, <sip:bob@biloxi.com>,
             <sip:carol@chicago.com>
```

以下每一块均有效，但彼此不等价：

```text
      Route: <sip:alice@atlanta.com>
      Route: <sip:bob@biloxi.com>
      Route: <sip:carol@chicago.com>
```

```text
      Route: <sip:bob@biloxi.com>
      Route: <sip:alice@atlanta.com>
      Route: <sip:carol@chicago.com>
```

```text
      Route: <sip:alice@atlanta.com>,<sip:carol@chicago.com>,
             <sip:bob@biloxi.com>
```

头字段值的格式按各字段名分别定义。它要么是 TEXT-UTF8 八位组构成的不透明序列，要么是空白、token、分隔符与带引号字符串的某种组合。许多现有头字段遵循如下一般形式：一个值后跟以分号分隔的「参数名=参数值」对序列：

```text
         field-name: field-value *(;parameter-name=parameter-value)
```

尽管一个头字段值可以附加任意数量的参数对，但任何给定的参数名**不得**出现超过一次。

比较头字段时，字段名始终不区分大小写。除特定头字段定义另有说明外，字段值、参数名与参数值均不区分大小写；token 始终不区分大小写；除另有规定外，以带引号字符串表示的值区分大小写。例如，

```text
      Contact: <sip:alice@atlanta.com>;expires=3600
```

等价于

```text
      CONTACT: <sip:alice@atlanta.com>;ExPiReS=3600
```

而

```text
      Content-Disposition: session;handling=optional
```

等价于

```text
      content-disposition: Session;HANDLING=OPTIONAL
```

以下两个头字段则**不**等价：

```text
      Warning: 370 devnull "Choose a bigger pipe"
      Warning: 370 devnull "CHOOSE A BIGGER PIPE"
```

### 7.3.2 头字段分类

某些头字段只在请求或只在响应中有意义，分别称为请求头字段与响应头字段。如果某头字段出现在与其类别不符的消息中（例如响应中出现请求头字段），**必须**将其忽略。Section 20 定义各头字段的分类。

### 7.3.3 紧凑形式

SIP 提供一种以缩写形式表示常见头字段名的机制。当消息本来会大到无法由可用传输承载时（例如使用 UDP 时超过最大传输单元 MTU），该机制可能很有用。这些紧凑形式定义于 Section 20。任何时候**可以**用紧凑形式替代头字段名的长形式而不改变消息语义；同一条消息中一个头字段名**可以**同时以长形式与短形式出现。实现**必须**接受每个头名称的长形式与短形式。

## 7.4 消息体

请求（包括本规范扩展所定义的新请求）**可以**包含消息体，除非另有说明。消息体的解释取决于请求方法。

对于响应消息，请求方法与响应状态码共同决定任何消息体的类型与解释。所有响应**可以**包含消息体。

### 7.4.1 消息体类型

消息体的互联网媒体类型**必须**由 Content-Type 头字段给出。如果消息体经过压缩等任何编码，**必须**通过 Content-Encoding 头字段指明；否则**必须**省略 Content-Encoding。适用时，消息体的字符集作为 Content-Type 头字段值的一部分指明。

RFC 2046 [11] 定义的 `"multipart"` MIME 类型**可以**用于消息体之中。若远端实现通过不含 multipart 的 Accept 头字段提出要求，则发送包含 multipart 消息体请求的实现**必须**以非 multipart 消息体的形式发送会话描述。

SIP 消息**可以**包含二进制消息体或消息体部分。当发送方未提供显式 charset 参数时，`"text"` 类型的媒体子类型默认字符集定义为 `"UTF-8"`。

### 7.4.2 消息体长度

以字节为单位的消息体长度由 Content-Length 头字段提供。Section 20.14 详细描述该头字段的必要内容。

HTTP/1.1 的 `"chunked"` 传输编码**不得**用于 SIP。（注：chunked 编码会修改消息体，以便将其作为一系列各自带有长度指示的数据块进行传输。）

## 7.5 SIP 消息的成帧

与 HTTP 不同，SIP 实现可以使用 UDP 或其他不可靠的数据报协议，每个这样的数据报携带一条请求或一条响应。关于不可靠传输使用的限制见 Section 18。

在面向流的传输上处理 SIP 消息的实现**必须**忽略起始行之前出现的任何 CRLF `[H4.1]`。

- Content-Length 头字段值用于在流中定位每条 SIP 消息的结束位置。当 SIP 消息通过面向流的传输发送时，该字段总是会出现。

# 8 用户代理的通用行为

用户代理代表一个端系统，包含生成请求的用户代理客户端（UAC）与响应请求的用户代理服务端（UAS）。UAC 能够基于某种外部激励（用户点击按钮，或 PSTN 线路上的信号）生成请求并处理响应；UAS 能够接收请求，并基于用户输入、外部激励、程序执行结果或其他机制生成响应。

当 UAC 发送请求时，请求经过若干代理服务器，由这些代理将请求转发至 UAS。当 UAS 生成响应时，响应被转发回 UAC。

UAC 与 UAS 的规程主要取决于两个因素：其一，请求或响应位于对话之内还是之外；其二，请求所用的方法。对话在 Section 12 中详细讨论；它表示用户代理之间的点对点关系，由 INVITE 等特定 SIP 方法建立。

本节讨论处理对话外请求时与具体方法无关的 UAC 与 UAS 行为规则，当然也包括那些自身建立对话的请求。

对话外请求与响应的安全规程见 Section 26。具体而言，存在使 UAS 与 UAC 能够相互认证的机制；还通过使用 S/MIME 对消息体加密，支持有限的一组隐私功能。

## 8.1 UAC 行为

本节涵盖对话外的 UAC 行为。

### 8.1.1 生成请求

UAC 构造的有效 SIP 请求**至少必须**包含以下头字段：To、From、CSeq、Call-ID、Max-Forwards 和 Via；这些头字段在所有 SIP 请求中都是强制性的。这六个头字段是 SIP 消息的基本构件，共同提供了大部分关键的消息路由服务，包括消息寻址、响应路由、限制消息传播、消息排序以及事务的唯一标识。除这些头字段外，还必须有强制的请求行，其中包含方法、Request-URI 与 SIP 版本。

对话外发送的请求示例包括建立会话的 INVITE（Section 13）与查询能力的 OPTIONS（Section 11）。

#### 8.1.1.1 Request-URI

消息的初始 Request-URI **应当**设为 To 字段中的 URI 值。一个显著例外是 REGISTER 方法，其 Request-URI 的设置见 Section 10。出于隐私或便利原因，也可能不宜将这两个字段设为相同值（特别是当发起 UA 预期 Request-URI 会在传输途中被改写时）。

在某些特殊情况下，预先存在的路由集会影响消息的 Request-URI。预先存在的路由集是一组有序 URI，标识一条服务器链，UAC 将把对话外的出站请求发往该链。通常，它们由用户或服务提供商在 UA 上手工配置，或通过其他非 SIP 机制配置。当提供商希望为 UA 配置出站代理时，**推荐**通过为其提供一个只含单个 URI（即出站代理 URI）的预先存在路由集来实现。

当存在预先存在的路由集时，**必须**遵循 Section 12.2.1.1 中详细说明的填充 Request-URI 与 Route 头字段的规程（即使没有对话），并以期望的 Request-URI 作为远端目标 URI。

#### 8.1.1.2 To

To 头字段首先指明请求期望的「逻辑」接收者，即本请求所针对的用户或资源的记录地址。它未必是请求的最终接收者。To 头字段**可以**包含 SIP 或 SIPS URI，在适当情况下也可使用其他 URI scheme（例如 tel URL，RFC 2806 [9]）。所有 SIP 实现**必须**支持 SIP URI scheme；任何支持 TLS 的实现**必须**支持 SIPS URI scheme。To 头字段允许包含显示名。

UAC 可通过多种方式获知如何为特定请求填充 To 头字段。通常用户会通过人机界面给出 To 头字段，例如手工输入 URI 或从地址簿中选取。用户常常不会输入完整 URI，而只输入一串数字或字母（例如 `"bob"`）。如何解释该输入由 UA 自行决定。用该字符串构成 SIP URI 的用户部分，意味着 UA 希望该名称在 SIP URI 中 @ 号右侧（RHS）的域内解析（例如 `sip:bob@example.com`）；用其构成 SIPS URI 的用户部分，则意味着 UA 希望以安全方式通信，且该名称同样在 @ 号右侧的域内解析。该 RHS 常常是请求方的归属域，使归属域能够处理出站请求。这对需要由归属域解释用户部分的「快速拨号」等功能很有用。当 UA 不希望指定由哪个域来解释用户输入的电话号码时，可使用 tel URL；相反，请求经过的每个域都将获得解释机会。例如，机场中的用户可能登录并通过机场的出站代理发送请求；若其输入 `"411"`（美国本地查号台号码），则应由机场的出站代理而非用户的归属域进行解释和处理。在这种情况下，`tel:411` 是正确选择。

对话外请求**不得**包含 To tag；请求 To 字段中的 tag 用于标识对话的对端。既然尚未建立对话，就不应存在 tag。

关于 To 头字段的更多信息见 Section 20.39。以下是有效 To 头字段的示例：

```text
      To: Carol <sip:carol@chicago.com>
```

#### 8.1.1.3 From

From 头字段指明请求发起者的逻辑身份，可能是用户的记录地址。与 To 头字段一样，它包含 URI，并可包含显示名。SIP 网元依据它确定对请求应用哪些处理规则（例如自动呼叫拒接）。因此，From URI **不应**包含 IP 地址或运行 UA 主机的 FQDN，因为它们不是逻辑名称。

From 头字段允许包含显示名。如果要隐藏客户端身份，UAC **应当**使用显示名 `"Anonymous"`，并配以一个语法正确但无实际意义的 URI（例如 `sip:thisis@anonymous.invalid`）。

通常，特定 UA 生成的请求中填充 From 头字段的值由用户或用户本地域的管理员预先配置。如果某个 UA 由多个用户使用，它可能具有可切换的配置文件，每个配置文件包含对应用户身份的 URI。请求接收方可以认证请求发起者，以确认其身份确如 From 头字段所声称（认证详见 Section 22）。

From 字段**必须**包含由 UAC 选择的新 `"tag"` 参数。选择 tag 的细节见 Section 19.3。

关于 From 头字段的更多信息见 Section 20.20。示例：

```text
      From: "Bob" <sips:bob@biloxi.com> ;tag=a48s
      From: sip:+12125551212@phone2net.com;tag=887s
      From: Anonymous <sip:c8oqz84zk7z@privacy.org>;tag=hyh8
```

#### 8.1.1.4 Call-ID

Call-ID 头字段用作将一系列消息归组在一起的唯一标识符。对话中任一方 UA 发送的所有请求与响应中，它**必须**相同；同一 UA 的每次注册中，它**应当**相同。

在 UAC 于任何对话之外创建的新请求中，除特定方法行为另有规定外，Call-ID 头字段**必须**由 UAC 选为在时空上全局唯一的标识符。所有 SIP UA 都必须具备某种手段，保证其生成的 Call-ID 不会被其他 UA 无意中生成。注意，当请求在某些要求修改请求的失败响应（例如认证质询）之后重试时，这些重试请求不视为新请求，因此无需新的 Call-ID 头字段；见 Section 8.1.3.5。

**推荐**在生成 Call-ID 时使用密码学随机标识符（RFC 1750 [12]）。实现**可以**使用 `"localid@host"` 形式。Call-ID 区分大小写，仅按字节逐字节比较。

- 使用密码学随机标识符可为会话劫持提供一定防护，并降低无意中发生 Call-ID 冲突的可能性。

选择请求的 Call-ID 头字段值不需要预配置或人机界面。

关于 Call-ID 头字段的更多信息见 Section 20.8。

示例：

```text
      Call-ID: f81d4fae-7dec-11d0-a765-00a0c91e6bf6@foo.bar.com
```

若 UAC 希望坚持要求 UAS 理解某个扩展，且 UAC 将把该扩展应用于请求以处理该请求，则**必须**在请求中插入 Require 头字段，列出该扩展的 option tag。若 UAC 希望将某个扩展应用于请求，并坚持要求沿途经过的所有代理都理解该扩展，则**必须**在请求中插入 Proxy-Require 头字段，列出该扩展的 option tag。

与 Supported 头字段一样，Require 与 Proxy-Require 头字段中的 option tag **必须**仅指向标准跟踪 RFC 中定义的扩展。

#### 8.1.1.5 CSeq

CSeq 头字段用于标识并排序事务。它由一个序列号与方法组成。方法**必须**与该请求的方法一致。对于对话之外的非 REGISTER 请求，序列号值为任意值。序列号值**必须**可表示为 32 位无符号整数，且**必须**小于 `2**31`。只要遵循上述准则，客户端**可以**使用任意机制选择 CSeq 头字段值。

Section 12.2.1.1 讨论对话内请求的 CSeq 构造。

示例：

```text
      CSeq: 4711 INVITE
```

#### 8.1.1.6 Max-Forwards

Max-Forwards 头字段用于限制请求在到达目的地之前可经过的跳数。它由一个整数组成，每经过一跳减一。若请求到达目的地之前 Max-Forwards 值降至 0，则将以 `483 (Too Many Hops)` 错误响应拒绝该请求。

UAC **必须**在其发起的每个请求中插入 Max-Forwards 头字段，其值**应当**为 70。选择该数值是为了足够大，以保证在无环路时请求不会在任何 SIP 网络中被丢弃，同时又不至于在确实出现环路时消耗过多代理资源。较小的值应谨慎使用，且仅用于 UA 已知其拓扑的网络中。

#### 8.1.1.7 Via

Via 头字段指明事务所用的传输，并标识响应应发送到的位置。仅在选定将用于到达下一跳的传输之后（可能涉及 `[4]` 中的规程），才添加 Via 头字段值。

UAC 创建请求时，**必须**在该请求中插入 Via。头字段中的协议名与协议版本**必须**分别为 `SIP` 与 `2.0`。Via 头字段值**必须**包含 branch 参数，该参数用于标识该请求创建的事务，客户端与服务器均使用此参数。

对于 UA 发送的所有请求，branch 参数值在时空上**必须**唯一。此规则的例外是 CANCEL 以及对非 2xx 响应的 ACK：如下所述，CANCEL 请求将具有与其所取消请求相同的 branch 参数值；如 Section 17.1.1.3 所述，对非 2xx 响应的 ACK 也将具有与其所确认响应对应之 INVITE 相同的 branch ID。

- branch ID 参数的唯一性（便于将其用作事务 ID）并非 RFC 2543 的一部分。

遵循本规范的网元插入的 branch ID **必须**始终以字符 `"z9hG4bK"` 开头。这 7 个字符用作 magic cookie（认为 7 个字符足以确保较旧的 RFC 2543 实现不会选取这样的值），使收到请求的服务器能够判定该 branch ID 是按本规范所述方式构造的（即全局唯一）。除此要求之外，branch token 的确切格式由实现定义。

Via 头字段的 `maddr`、`ttl` 与 `sent-by` 组件将在请求由传输层（Section 18）处理时设置。

代理对 Via 的处理见 Section 16.6 第 8 项与 Section 16.7 第 3 项。

#### 8.1.1.8 Contact

Contact 头字段提供可用于在后续请求中联系该特定 UA 实例的 SIP 或 SIPS URI。在任何可能导致建立对话的请求中，Contact 头字段**必须**存在且恰好包含一个 SIP 或 SIPS URI。对于本规范定义的方法，这仅包括 INVITE 请求。对于这些请求，Contact 的作用域是全局的：即 Contact 头字段值包含 UA 希望接收请求的 URI，且该 URI **必须**即使在对话之外的后续请求中使用也保持有效。

若 Request-URI 或最顶层 Route 头字段值包含 SIPS URI，则 Contact 头字段**必须**也包含 SIPS URI。

关于 Contact 头字段的更多信息见 Section 20.10。

#### 8.1.1.9 Supported 与 Require

若 UAC 支持可由服务器应用于响应的 SIP 扩展，则 UAC **应当**在请求中包含 Supported 头字段，列出这些扩展的 option tag（Section 19.2）。

所列 option tag **必须**仅指向标准跟踪 RFC 中定义的扩展。这是为了防止服务器坚持要求客户端实现非标准的、厂商定义的功能才能获得服务。实验性与信息性 RFC 定义的扩展明确排除在请求中 Supported 头字段的使用之外，因为它们也常被用于记录厂商定义的扩展。

若 UAC 希望坚持要求 UAS 理解某个扩展（UAC 将把它应用于请求以处理该请求），则**必须**在请求中插入 Require 头字段，列出该扩展的 option tag。若 UAC 希望将某个扩展应用于请求，并坚持要求沿途经过的所有代理都理解该扩展，则**必须**在请求中插入 Proxy-Require 头字段，列出该扩展的 option tag。

与 Supported 头字段一样，Require 与 Proxy-Require 头字段中的 option tag **必须**仅指向标准跟踪 RFC 中定义的扩展。

#### 8.1.1.10 其他消息组件

创建新请求并正确构造上述头字段后，再添加其他可选头字段以及特定于方法的头字段。

SIP 请求**可以**包含 MIME 编码的消息体。无论请求包含何种类型的消息体，都必须构造特定头字段以描述消息体内容；关于这些头字段的更多信息见 Sections 20.11 至 20.15。

### 8.1.2 发送请求

随后计算请求的目标地址。除非本地策略另有规定，目标**必须**按如下方式应用 `[4]` 所述的 DNS 规程来确定：如果路由集中的第一个元素指示的是严格路由器（导致按 Section 12.2.1.1 所述构造请求），则这些规程**必须**应用于请求的 Request-URI；否则，应用于请求中的第一个 Route 头字段值（若存在），若无 Route 头字段则应用于请求的 Request-URI。这些规程产生一组有序的「地址、端口、传输协议」尝试项。无论使用哪个 URI 作为 `[4]` 规程的输入，只要 Request-URI 指定的是 SIPS 资源，UAC **必须**如同输入 URI 为 SIPS URI 一样执行 `[4]` 的规程。

本地策略**可以**指定另一组待尝试的目标地址。如果 Request-URI 包含 SIPS URI，则任何备用目标**必须**使用 TLS 联系；除此之外，若请求不含 Route 头字段，则对备用目标没有限制。这提供了一种替代预先存在路由集来指定出站代理的简单方式。但不**推荐**用这种方式配置出站代理；**应当**改用仅含单个 URI 的预先存在路由集。如果请求包含 Route 头字段，请求**应当**发送至从其最顶层值推导出的位置，但**可以**发往 UA 确信会遵循本文档（而非 RFC 2543）中 Route 与 Request-URI 策略的任何服务器。特别地，配置了出站代理的 UAC **应当**尝试将请求发送至第一个 Route 头字段值所指示的位置，而不是采取将所有消息发往出站代理的策略。

- 这确保了不添加 Record-Route 头字段值的出站代理会退出后续请求的路径，并使无法解析首个 Route URI 的端点能够将该任务委托给出站代理。

UAC **应当**遵循 `[4]` 中针对有状态元素的规程，逐一尝试各个地址直至联系到某台服务器。每次尝试构成一个独立事务，因此每次都携带不同的最顶层 Via 头字段值及新的 `branch` 参数；此外，Via 头字段中的 `transport` 值设为针对目标服务器所确定的传输协议。

### 8.1.3 处理响应

响应首先由传输层处理，再向上传送至事务层。事务层完成处理后将响应向上传送至 TU。TU 中的大部分响应处理与具体方法相关，但也存在一些与方法无关的通用行为。

#### 8.1.3.1 事务层错误

某些情况下，事务层返回的并非 SIP 消息，而是事务层错误。当收到事务层的超时错误时，**必须**将其视为收到了 `408 (Request Timeout)` 状态码。如果传输层报告致命传输错误（通常是由于 UDP 中的致命 ICMP 错误或 TCP 连接失败），该状况**必须**视为 `503 (Service Unavailable)` 状态码。

#### 8.1.3.2 无法识别的响应

UAC **必须**将其无法识别的任何最终响应视为等同于该类别的 x00 响应代码，并且**必须**能够处理所有类别的 x00 响应代码。例如，若 UAC 收到无法识别的响应代码 431，可以安全地认定其请求存在问题，并将其当作收到 `400 (Bad Request)` 响应代码来处理。对于除 100 之外无法识别的任何临时响应，UAC **必须**将其视为 `183 (Session Progress)`。UAC **必须**能够处理 100 与 183 响应。

#### 8.1.3.3 Via

如果响应中出现多个 Via 头字段值，UAC **应当**丢弃该消息。

- 在请求发起者之前还出现额外的 Via 头字段值，说明该消息被错误路由或可能已损坏。

#### 8.1.3.4 处理 3xx 响应

收到重定向响应（例如状态码 301）时，客户端**应当**使用 Contact 头字段中的 URI，基于被重定向的请求构造一个或多个新请求。该过程类似于 Sections 16.5 与 16.6 中详述的代理对 3xx 类响应的递归。客户端以一个仅包含一个 URI（原请求的 Request-URI）的初始目标集开始。如果客户端希望基于针对该请求的 3xx 类响应构造新请求，则将待尝试的 URI 放入目标集。在本规范的限制下，客户端可自行选择将哪些 Contact URI 放入目标集。与代理递归一样，处理 3xx 类响应的客户端**不得**将任一给定 URI 多次加入目标集。若原请求的 Request-URI 为 SIPS URI，客户端**可以**选择递归至非 SIPS URI，但**应当**告知用户正被重定向至不安全的 URI。

- 任何新请求本身都可能收到包含原始 URI 作为 contact 的 3xx 响应；两个位置也可能被配置为相互重定向。将任一给定 URI 只放入目标集一次，可防止无限重定向环路。

随着目标集增长，客户端**可以**按任意顺序向其中的 URI 生成新请求。常见机制是按 Contact 头字段值中的 `"q"` 参数值排序。向这些 URI 发出的请求**可以**串行或并行生成。一种做法是串行处理 q 值递减的各个组，并并行处理每个 q 值组内的 URI；另一种做法是仅按 q 值递减顺序串行处理，对 q 值相同的 contact 任意选择。

若联系列表中的某个地址导致失败（定义见下一段），网元便移至列表中的下一个地址，直至列表耗尽；若列表耗尽，则该请求失败。

失败**应当**通过失败响应代码（大于 399 的代码）检测；对于网络错误，客户端事务将把任何传输层失败报告给事务用户。注意，某些响应代码（详见 8.1.3.5）表明请求可以重试；重试的请求不应视为失败。

收到某个特定联系地址的失败后，客户端**应当**尝试下一个联系地址，这会涉及创建一个新的客户端事务以投递新请求。

为基于 3xx 响应中的联系地址创建请求，UAC **必须**将目标集中的完整 URI 复制到 Request-URI，但 `"method-param"` 与 `"header"` URI 参数除外（这些参数的定义见 Section 19.1.1）。它使用 `"header"` 参数为新请求创建头字段值，并按 Section 19.1.5 的准则覆盖与被重定向请求关联的头字段值。

注意，某些情况下联系地址中传达的头字段可能改为追加到原被重定向请求中已有的头字段之后。一般规则是：若该头字段可接受逗号分隔的值列表，则新头字段值**可以**追加到原被重定向请求中的任何现有值之后；若该头字段不接受多个值，则原被重定向请求中的值**可以**被联系地址中传达的头字段值覆盖。例如，若返回的联系地址值如下：

```text
      sip:user@host?Subject=foo&Call-Info=<http://www.foo.com>
```

则原被重定向请求中的任何 Subject 头字段都会被覆盖，而 HTTP URL 仅追加到任何现有的 Call-Info 头字段值之后。

**推荐** UAC 复用原被重定向请求中使用的 To、From 与 Call-ID，但 UAC **也可以**例如为新请求更新 Call-ID 头字段值。

最后，新请求构造完成后，使用新的客户端事务发送，因此按 Section 8.1.1.7 所述，最顶层 Via 字段中**必须**具有新的 branch ID。

在所有其他方面，收到重定向响应后发送的请求**应当**复用原请求的头字段与消息体。

某些情况下，依据收到的状态码与是否存在过期时间间隔，Contact 头字段值可能在 UAC 处临时或永久缓存；见 Sections 21.3.2 与 21.3.3。

#### 8.1.3.5 处理 4xx 响应

若干 4xx 响应代码要求 UA 进行特定处理，且与方法无关。

若收到 `401 (Unauthorized)` 或 `407 (Proxy Authentication Required)` 响应，UAC **应当**遵循 Section 22.2 与 Section 22.3 的授权规程，携带凭据重试请求。

若收到 `413 (Request Entity Too Large)` 响应（Section 21.4.11），说明请求包含的消息体长于 UAS 愿意接受的长度。如可能，UAC **应当**通过省略消息体或使用更短消息体的方式重试请求。

若收到 `415 (Unsupported Media Type)` 响应（Section 21.4.13），说明请求包含 UAS 不支持的媒体类型。UAC **应当**重试发送请求，此次仅使用响应中 Accept 头字段所列类型的内容、响应中 Accept-Encoding 头字段所列编码以及响应中 Accept-Language 所列语言。

若收到 `416 (Unsupported URI Scheme)` 响应（Section 21.4.14），说明 Request-URI 使用了服务器不支持的 URI scheme。客户端**应当**改用 SIP URI 重试请求。

若收到 `420 (Bad Extension)` 响应（Section 21.4.15），说明请求包含 Require 或 Proxy-Require 头字段，其中列出了代理或 UAS 不支持的特性的 option-tag。UAC **应当**省略响应中 Unsupported 头字段所列的扩展后重试请求。

上述所有情形中，重试均通过构造带适当修改的新请求完成。该新请求构成一个独立事务，**应当**具有与前次请求相同的 Call-ID、To 与 From，但 CSeq 应包含比前次大 1 的新序列号。

对于其他 4xx 响应（包括尚未定义的响应），能否重试取决于具体方法与使用场景。

## 8.2 UAS 行为

当 UAS 处理对话外请求时，需遵循一组与方法无关的处理规则。关于 UAS 如何判断请求位于对话内还是对话外，见 Section 12。

注意，请求处理是原子性的：若接受请求，则**必须**执行与之关联的全部状态变更；若拒绝请求，则**不得**执行任何状态变更。

UAS **应当**按本节后续步骤的顺序处理请求（即先认证，再检查方法、头字段，依次贯穿本节其余部分）。

### 8.2.1 方法检查

一旦请求通过认证（或跳过认证），UAS **必须**检查请求的方法。如果 UAS 识别但不支持该方法，**必须**生成 `405 (Method Not Allowed)` 响应；生成响应的规程见 Section 8.2.6。UAS 还**必须**在 `405 (Method Not Allowed)` 响应中加入 Allow 头字段。Allow 头字段**必须**列出生成该消息的 UAS 所支持的方法集合。Allow 头字段见 Section 20.5。

若该方法受服务器支持，则继续处理。

### 8.2.2 头字段检查

如果 UAS 不理解请求中的某个头字段（即该头字段既未在本规范中定义，也不在任何受支持的扩展中定义），服务器**必须**忽略该头字段并继续处理消息。对于处理请求并非必需的畸形头字段，UAS **应当**予以忽略。

#### 8.2.2.1 To 与 Request-URI

To 头字段标识由 From 字段所标识用户指定请求的原始接收者。由于呼叫转移或其他代理操作，该原始接收者未必是处理此请求的 UAS。当 To 头字段不是 UAS 自身身份时，UAS **可以**自行决定采用何种策略以决定是否接受请求。不过，**推荐** UAS 即使不识别 To 头字段中的 URI scheme（例如 `tel:` URI），或 To 头字段并未指向该 UAS 的已知或当前用户，也接受请求。反之，若 UAS 决定拒绝请求，**应当**生成状态代码为 `403 (Forbidden)` 的响应，并交给服务器事务发送。

但 Request-URI 标识的是将要处理该请求的 UAS。如果 Request-URI 使用 UAS 不支持的 scheme，UAS **应当**以 `416 (Unsupported URI Scheme)` 响应拒绝请求。如果 Request-URI 未标识 UAS 愿意接受其请求的某个地址，UAS **应当**以 `404 (Not Found)` 响应拒绝请求。典型情况下，使用 REGISTER 方法将其记录地址绑定到特定联系地址的 UA，会收到 Request-URI 等于该联系地址的请求。收到的 Request-URI 的其他潜在来源包括 UA 发送的用于建立或刷新对话的请求与响应中的 Contact 头字段。

#### 8.2.2.2 合并的请求

如果请求的 To 头字段中没有 tag，UAS 核心**必须**针对进行中的事务核对该请求。如果 From tag、Call-ID 与 CSeq 与某个进行中事务的对应值完全一致，但按 Section 17.2.3 的匹配规则该请求并不匹配该事务，则 UAS 核心**应当**生成 `482 (Loop Detected)` 响应并交给服务器事务。

- 同一请求经由不同路径多次到达 UAS，最可能由分叉引起。UAS 处理收到的第一个此类请求，对其余请求响应 `482 (Loop Detected)`。

#### 8.2.2.3 Require

假定 UAS 判定自身是处理该请求的适当网元，则检查请求中的 Require 头字段（若存在）。

Require 头字段由 UAC 用于告知 UAS：为正确处理请求，UAC 期望 UAS 支持哪些 SIP 扩展，其格式见 Section 20.32。如果 UAS 不理解 Require 头字段中列出的某个 option-tag，**必须**生成状态代码为 `420 (Bad Extension)` 的响应；UAS 还**必须**加入 Unsupported 头字段，并在其中列出请求 Require 头字段中它不理解的那些选项。

注意，Require 与 Proxy-Require **不得**用于 SIP CANCEL 请求，也不得用于为非 2xx 响应发送的 ACK 请求；若这些请求中出现这些头字段，**必须**予以忽略。

针对 2xx 响应的 ACK 请求**必须**仅包含初始请求中已有的那些 Require 与 Proxy-Require 值。

示例：

```text
      UAC->UAS:   INVITE sip:watson@bell-telephone.com SIP/2.0
                  Require: 100rel
```

```text
      UAS->UAC:   SIP/2.0 420 Bad Extension
                  Unsupported: 100rel
```

- 此行为确保当双方都理解所有选项时客户端与服务器的交互不会被拖延，仅在选项不被理解时才放慢（如上例）。对于匹配良好的客户端-服务器对，交互可快速进行，省去协商机制通常所需的一次往返。此外，当客户端要求服务器不理解的特性时，它也消除了歧义。某些特性（如呼叫处理字段）仅对端系统有意义。

### 8.2.3 内容处理

假定 UAS 理解客户端要求的任何扩展，UAS 检查消息体以及描述它的头字段。如果存在某个消息体，其类型（由 Content-Type 指示）、语言（由 Content-Language 指示）或编码（由 Content-Encoding 指示）不被理解，且该消息体部分并非可选（由 Content-Disposition 头字段指示），则 UAS **必须**以 `415 (Unsupported Media Type)` 响应拒绝请求。如果请求包含 UAS 不支持的类型消息体，该响应**必须**包含 Accept 头字段，列出它能理解的所有消息体类型；如果请求包含 UAS 不理解的编码，响应**必须**包含 Accept-Encoding 头字段，列出 UAS 理解的编码；如果请求包含 UAS 不理解的语言内容，响应**必须**包含 Accept-Language 头字段，指示 UAS 理解的语言。除这些检查外，消息体的处理取决于方法与类型。关于内容相关头字段处理的更多信息见 Section 7.4 以及 Sections 20.11 至 20.15。

### 8.2.4 应用扩展

希望在生成响应时应用某些扩展的 UAS，除非请求的 Supported 头字段中已表明支持该扩展，否则**不得**这样做。如果不支持所需扩展，服务器**应当**仅依赖基本 SIP 以及客户端支持的任何其他扩展。在极少数情况下，若服务器没有该扩展便无法处理请求，服务器**可以**发送 `421 (Extension Required)` 响应。该响应表明若不借助特定扩展就无法生成正确响应，所需扩展**必须**包含在响应的 Require 头字段中。此行为**不推荐**，因为它通常会破坏互操作性。

应用于非 421 响应的任何扩展**必须**列在响应所含的 Require 头字段中。当然，服务器**不得**应用请求 Supported 头字段中未列出的扩展。因此，响应中的 Require 头字段只会包含标准跟踪 RFC 中定义的 option tag。

### 8.2.5 处理请求

假定前面各小节的检查全部通过，UAS 的处理转入方法特定逻辑。Section 10 涵盖 REGISTER 请求，Section 11 涵盖 OPTIONS 请求，Section 13 涵盖 INVITE 请求，Section 15 涵盖 BYE 请求。

### 8.2.6 生成响应

当 UAS 希望构造对请求的响应时，遵循以下各小节详述的通用规程；可能还需要针对具体响应代码的额外行为（本节未详述）。

与创建响应相关的所有规程完成后，UAS 将响应交回其收到该请求的服务器事务。

#### 8.2.6.1 发送临时响应

生成响应时有一条基本与方法无关的准则：UAS **不应**针对非 INVITE 请求发出临时响应，而**应当**尽快针对非 INVITE 请求生成最终响应。

生成 `100 (Trying)` 响应时，请求中存在的任何 Timestamp 头字段**必须**复制到此 `100 (Trying)` 响应中。如果生成响应存在延迟，UAS **应当**在响应的 Timestamp 值中加入延迟值，该值**必须**包含发送响应与收到请求之间的时间差（以秒为单位）。

#### 8.2.6.2 头字段与 tag

响应的 From 字段**必须**等于请求的 From 头字段；响应的 Call-ID 头字段**必须**等于请求的 Call-ID 头字段；响应的 CSeq 头字段**必须**等于请求的 CSeq 字段；响应中的 Via 头字段值**必须**等于请求中的 Via 头字段值，且**必须**保持相同顺序。

如果请求的 To 头字段中含有 tag，则响应中的 To 头字段**必须**与请求中的相同。但如果请求的 To 头字段不含 tag，则响应 To 头字段中的 URI **必须**等于请求 To 头字段中的 URI；此外，UAS **必须**在响应的 To 头字段中加入一个 tag（`100 (Trying)` 响应除外，其中 tag **可以**存在）。这用于标识作出响应的 UAS，并可能构成对话 ID 的组成部分。对该请求的所有响应（无论最终还是临时，同样除 `100 (Trying)` 外）**必须**使用相同的 tag。tag 的生成规程定义于 Section 19.3。

### 8.2.7 无状态 UAS 行为

无状态 UAS 是不维护事务状态的 UAS。它正常答复请求，但在发送响应后丢弃通常会被 UAS 保留的任何状态。如果无状态 UAS 收到某请求的重传，它会重新生成响应并重发，就像答复该请求的首次实例一样。除非对相同请求的处理总能产生相同响应，否则 UAS 不能采用无状态方式，例如无状态注册服务器便被排除在外。无状态 UAS 不使用事务层：它直接从传输层接收请求，并直接向传输层发送响应。

无状态 UAS 角色主要用于处理发放质询响应的未认证请求。若以有状态方式处理未认证请求，恶意的大量未认证请求洪泛可能创建大量事务状态，拖慢甚至完全停止 UAS 的呼叫处理，从而实际上造成拒绝服务；更多信息见 Section 26.1.5。

无状态 UAS 最重要的行为如下：

- 无状态 UAS **不得**发送临时（1xx）响应。
- 无状态 UAS **不得**重传响应。
- 无状态 UAS **必须**忽略 ACK 请求。
- 无状态 UAS **必须**忽略 CANCEL 请求。
- 响应的 To 头字段中的 tag **必须**以无状态方式生成——即对同一请求始终生成相同的 tag。关于 tag 构造见 Section 19.3。

在所有其他方面，无状态 UAS 的行为与有状态 UAS 相同。UAS 可以针对每个新请求选择有状态或无状态模式运行。

## 8.3 重定向服务器

在某些架构中，可能希望通过依赖重定向来减轻负责路由请求的代理服务器处理负载，并提高信令路径的健壮性。

重定向允许服务器在给客户端的响应中回推某请求的路由信息，从而使自身退出该事务后续消息交互的循环，同时仍协助定位请求目标。当请求发起者收到重定向时，会依据收到的 URI 发送新请求。通过将 URI 从网络核心传播至网络边缘，重定向带来可观的网络可扩展性。

重定向服务器在逻辑上由服务器事务层与一个可访问某种位置服务的事务用户构成（关于注册服务器与位置服务的更多信息见 Section 10）。该位置服务实质上是一个数据库，保存单个 URI 与一组一个或多个可找到该 URI 目标的替代位置之间的映射。

重定向服务器自身不发出任何 SIP 请求。收到非 CANCEL 请求后，服务器要么拒绝该请求，要么从位置服务收集替代位置列表并返回一个 3xx 类最终响应。对于格式良好的 CANCEL 请求，它**应当**返回 2xx 响应，从而结束该 SIP 事务。重定向服务器在整个 SIP 事务期间维护事务状态；检测重定向服务器之间的转发环路是客户端的职责。

当重定向服务器对请求返回 3xx 响应时，它将（一个或多个）替代位置列表填入 Contact 头字段。还可以为 Contact 头字段值提供 `"expires"` 参数，以指示 Contact 数据的有效期。

Contact 头字段包含给出待尝试的新位置或用户名的 URI，也可以仅指定附加传输参数。`301 (Moved Permanently)` 或 `302 (Moved Temporarily)` 响应也可能给出与初始请求所针对的相同位置与用户名，但指定附加传输参数（例如不同的服务器或组播地址），或将 SIP 传输从 UDP 改为 TCP、反之亦然。

然而，重定向服务器**不得**将请求重定向到与 Request-URI 相同的 URI；相反，只要该 URI 不指向自身，服务器**可以**将请求代理至目标 URI，也**可以**以 404 拒绝。

- 如果客户端使用出站代理，而该代理实际执行重定向，则可能产生无限重定向环路。

注意，Contact 头字段值**可以**指向与最初被调用的资源不同的资源。例如，连接到 PSTN 网关的 SIP 呼叫可能需要播放特殊提示音，如「您所拨打的号码已变更」。Contact 响应头字段可包含任何合适的 URI，指示在何处可联系到被叫方，不限于 SIP URI，例如电话、传真或 irc（若已定义）的 URI，或 `mailto:`（RFC 2368 [32]）URL。将 SIPS URI 重定向至非 SIPS URI 的影响与限制见 Section 26.4.4。

Contact 头字段值的 `"expires"` 参数指示该 URI 的有效时长，参数值为以秒为单位的数字。若未提供该参数，则由 Expires 头字段的值决定 URI 的有效时长。畸形值**应当**视为等同于 3600。

- 这提供了与 RFC 2543 适度的向后兼容：RFC 2543 允许在该头字段中使用绝对时间；若收到绝对时间，将视为畸形并默认取 3600。

重定向服务器**必须**忽略不理解的特性（包括无法识别的头字段、Require 中任何未知的 option tag，甚至方法名），并继续对所涉请求执行重定向。

# 9 取消请求

上一节讨论了所有方法的通用 UA 行为：生成请求与处理响应。本节讨论一个通用方法 CANCEL。

顾名思义，CANCEL 请求用于取消客户端先前发送的请求。具体而言，它要求 UAS 停止处理该请求，并针对该请求生成错误响应。CANCEL 对 UAS 已给出最终响应的请求无效。因此，CANCEL 最适用于服务器可能需要很长时间才能响应的请求，尤其是 INVITE 请求——生成响应可能耗时较长。在这种用法下，收到针对某 INVITE 的 CANCEL 但尚未发送最终响应的 UAS 会「停止振铃」，并以特定错误响应（`487`）答复该 INVITE。

CANCEL 请求既可由代理构造发送，也可由用户代理客户端构造发送。Section 15 讨论 UAC 在什么条件下会 CANCEL 一个 INVITE 请求，Section 16.10 讨论代理对 CANCEL 的使用。

有状态代理会自行对 CANCEL 作出响应，而非简单转发其从下游网元收到的响应。因此 CANCEL 被称为「逐跳（hop-by-hop）」请求，因为它在每一跳有状态代理处都会得到响应。

## 9.1 客户端行为

**不应**发送 CANCEL 请求去取消除 INVITE 之外的请求。

- 由于非 INVITE 请求会被立即响应，针对非 INVITE 请求发送 CANCEL 总会产生竞态条件。

构造 CANCEL 请求使用以下规程：CANCEL 请求中的 Request-URI、Call-ID、To、CSeq 的数字部分以及 From 头字段**必须**与被取消请求中的对应字段完全相同（包括 tag）；客户端构造的 CANCEL **必须**只有一个 Via 头字段值，且与被取消请求中最顶层 Via 值相匹配。对这些头字段使用相同的值使 CANCEL 能够与其所取消的请求相匹配（匹配方式见 Section 9.2）。但 CSeq 头字段的方法部分**必须**为 `CANCEL`，从而使其能够被识别并作为独立事务处理（见 Section 17）。

如果被取消的请求包含 Route 头字段，则 CANCEL 请求**必须**包含该 Route 头字段的值。

- 这是为了使无状态代理能够正确路由 CANCEL 请求。

CANCEL 请求**不得**包含任何 Require 或 Proxy-Require 头字段。

CANCEL 构造完成后，客户端**应当**检查是否已收到被取消请求（下文称「原始请求」）的任何响应（临时或最终）。

如果尚未收到临时响应，则**不得**发送 CANCEL 请求；相反，客户端**必须**等待临时响应到达后再发送请求。如果原始请求已生成最终响应，则**不应**发送 CANCEL，因为 CANCEL 对已生成最终响应的请求无效，发送它实际上毫无作用。当客户端决定发送 CANCEL 时，为 CANCEL 创建一个客户端事务，并将 CANCEL 请求连同目标地址、端口与传输协议一起传入。CANCEL 的目标地址、端口与传输协议**必须**与发送原始请求时所用者完全相同。

- 若允许在收到前一个请求的响应之前发送 CANCEL，服务器就可能先收到 CANCEL 而非原始请求。

注意，对应于原始请求的事务与 CANCEL 事务将各自独立结束。但取消请求的 UAC 不能依赖收到原始请求的 `487 (Request Terminated)` 响应，因为符合 RFC 2543 的 UAS 不会生成这样的响应。如果在 `64*T1` 秒内（T1 定义见 Section 17.1.1.1）原始请求没有最终响应，客户端**应当**视原始事务已取消，并**应当**销毁处理原始请求的客户端事务。

## 9.2 服务器行为

CANCEL 方法请求服务器侧的 TU 取消一个未决事务。TU 通过取得 CANCEL 请求，并假定其请求方法不是 CANCEL 或 ACK，然后应用 Section 17.2.3 的事务匹配规程来确定待取消的事务；匹配到的事务即为待取消者。

服务器对 CANCEL 请求的处理取决于服务器类型：无状态代理会转发它；有状态代理可能响应它并自行生成一些 CANCEL 请求；UAS 会响应它。代理对 CANCEL 的处理见 Section 16.10。

UAS 首先按 Section 8.2 所述的通用 UAS 处理流程处理 CANCEL 请求。但由于 CANCEL 是逐跳请求且不能重新提交，服务器无法通过质询它来获取 Authorization 头字段中的正确凭据。另请注意，CANCEL 请求不含 Require 头字段。

如果 UAS 按上述规程未找到与 CANCEL 匹配的事务，**应当**以 `481 (Call Leg/Transaction Does Not Exist)` 响应 CANCEL。如果原始请求的事务仍然存在，UAS 收到 CANCEL 后的行为取决于它是否已为原始请求发送最终响应：若已发送，则 CANCEL 对原始请求的处理、任何会话状态以及为原始请求生成的响应均无影响；若尚未发送最终响应，则行为取决于原始请求的方法。若原始请求是 INVITE，UAS **应当**立即以 `487 (Request Terminated)` 响应 INVITE；CANCEL 对本规范定义的其他任何方法的事务处理均无影响。

无论原始请求的方法为何，只要 CANCEL 匹配到现有事务，UAS 就以 `200 (OK)` 响应 CANCEL 请求本身。该响应按 Section 8.2.6 所述规程构造，并注意对 CANCEL 的响应中的 To tag 与对原始请求响应中的 To tag **应当**相同。对 CANCEL 的响应交给服务器事务以发送。

# 10 注册

## 10.1 概览

SIP 提供发现能力。如果用户希望与另一用户发起会话，SIP 必须发现目标用户当前可到达的主机。这一发现过程通常由代理服务器与重定向服务器等 SIP 网元完成：它们负责接收请求、依据对用户位置的了解确定发送目标，再将请求发往该处。为此，SIP 网元查询一种称为位置服务的抽象服务，该服务为特定域提供地址绑定：将入站 SIP 或 SIPS URI（例如 `sip:bob@biloxi.com`）映射到一个或多个在某种意义上「更接近」目标用户的 URI（例如 `sip:bob@engineering.biloxi.com`）。最终，代理会查询位置服务，将收到的 URI 映射到目标接收者当前所在的 UA。

注册在特定域的位置服务中创建绑定，把一个记录地址（AOR）URI 与一个或多个联系地址关联起来。于是，当该域的代理收到 Request-URI 与该记录地址匹配的请求时，会将请求转发至注册到该记录地址的联系地址。一般只有在针对该记录地址的请求会被路由至该域时，才在该域的位置服务中注册该记录地址才有意义；大多数情况下，这意味着注册的域需要与记录地址 URI 中的域一致。

建立位置服务内容的方式有很多种，其中之一是管理手段：在上例中，可通过访问企业数据库得知 Bob 属于工程部门。但 SIP 也提供了让 UA 显式创建绑定的机制，即注册。

注册涉及向一种称为注册服务器（registrar）的特殊 UAS 发送 REGISTER 请求。注册服务器充当某域位置服务的前端，依据 REGISTER 请求的内容读写映射；随后通常由负责该域请求路由的代理服务器查询该位置服务。

整个注册过程的示意图见图 2。注意，注册服务器与代理服务器是可以由网络中同一设备扮演的逻辑角色；为清晰起见，图中将二者分开表示。还请注意，若二者是独立网元，UA 可能需要通过代理服务器才能到达注册服务器。

SIP 不强制规定实现位置服务的特定机制。唯一要求是：某域的注册服务器**必须**能够向该位置服务读写数据，而该域的代理或重定向服务器**必须**能够读取同一数据。注册服务器**可以**与同一域的某个 SIP 代理服务器部署在同一处。

## 10.2 构造 REGISTER 请求

REGISTER 请求用于添加、删除和查询绑定。REGISTER 请求可在记录地址与一个或多个联系地址之间添加新绑定；经适当授权的第三方也可代表特定记录地址执行注册；客户端还可以删除先前绑定，或查询某记录地址当前有效的绑定。

除另有说明外，REGISTER 请求的构造与发送 REGISTER 请求的客户端行为，与 Section 8.1 和 Section 17.1 所述的通用 UAC 行为相同。

REGISTER 请求不建立对话。UAC **可以**按 Section 8.1 所述基于预先存在的路由集在 REGISTER 请求中加入 Route 头字段。Record-Route 头字段在 REGISTER 请求或响应中无意义，若出现**必须**予以忽略。特别是，UAC **不得**依据对 REGISTER 请求的任何响应中是否存在 Record-Route 头字段来创建新的路由集。

除 Contact 外，以下头字段**必须**包含在 REGISTER 请求中；Contact 头字段**可以**包含：

- **Request-URI**：Request-URI 指明本次注册所针对的位置服务所属域（例如 `"sip:chicago.com"`）。SIP URI 的 `"userinfo"` 与 `"@"` 组成部分**不得**出现。
- **To**：To 头字段包含要创建、查询或修改其注册的记录地址。To 头字段与 Request-URI 字段通常不同，因为前者包含用户名。该记录地址**必须**是 SIP URI 或 SIPS URI。
- **From**：From 头字段包含负责本次注册者的记录地址。除非是第三方注册，其值必须与 To 头字段相同。
- **Call-ID**：来自同一 UAC 发往特定注册服务器的注册**应当**全部使用相同的 Call-ID 头字段值。

  若同一客户端使用不同的 Call-ID 值，注册服务器将无法检测延迟到达的 REGISTER 请求是否乱序。

- **CSeq**：CSeq 值保证 REGISTER 请求的正确排序。对于具有相同 Call-ID 的每个 REGISTER 请求，UA **必须**将 CSeq 值加一。
- **Contact**：REGISTER 请求**可以**包含带零个或多个地址绑定值的 Contact 头字段。

在收到注册服务器对前一次请求的最终响应，或前一次 REGISTER 请求超时之前，UA **不得**发送新的注册（即包含新 Contact 头字段值，而非重传）。

```text
                                                  bob
                                               +----+
                                               | UA |
                                               |    |
                                               +----+
                                                  |
                                                  |3)INVITE
                                                  |   carol@chicago.com
         chicago.com        +--------+            V
         +---------+ 2)Store|Location|4)Query +-----+
         |Registrar|=======>| Service|<=======|Proxy|sip.chicago.com
         +---------+        +--------+=======>+-----+
               A                      5)Resp      |
               |                                  |
               |                                  |
     1)REGISTER|                                  |
               |                                  |
            +----+                                |
            | UA |<-------------------------------+
   cube2214a|    |                            6)INVITE
            +----+                    carol@cube2214a.chicago.com
             carol

                      Figure 2: REGISTER example
```

以下 Contact 头字段参数在 REGISTER 请求中具有特殊含义：

- **action**：RFC 2543 的 `"action"` 参数已废弃，UAC **不应**使用 `"action"` 参数。
- **expires**：`"expires"` 参数指示 UA 希望该绑定有效的时长，值为以秒为单位的数字。若未提供此参数，则改用 Expires 头字段的值。实现**可以**将大于 `2**32-1`（4294967295 秒，约 136 年）的值视为等同于 `2**32-1`；畸形值**应当**视为等同于 3600。

### 10.2.1 添加绑定

发往注册服务器的 REGISTER 请求包含记录地址对应的 SIP 请求应被转发至的联系地址；记录地址位于 REGISTER 请求的 To 头字段中。

请求的 Contact 头字段值通常由标识特定 SIP 端点的 SIP 或 SIPS URI 构成（例如 `"sip:carol@cube2214a.chicago.com"`），但**可以**使用任何 URI scheme。例如，SIP UA 可以选择将电话号码（使用 tel URL，RFC 2806 [9]）或电子邮件地址（使用 mailto URL，RFC 2368 [32]）注册为某记录地址的 Contact。

例如，记录地址为 `"sip:carol@chicago.com"` 的 Carol 会向 `chicago.com` 域的 SIP 注册服务器注册；随后 `chicago.com` 域中的代理服务器便利用这些注册将发往 Carol 记录地址的请求路由至她的 SIP 端点。

客户端在注册服务器建立绑定后，**可以**按需发送后续注册，以添加新绑定或修改现有绑定。对 REGISTER 请求的 2xx 响应会在 Contact 头字段中包含已在该注册服务器上为该记录地址注册的全部绑定列表。

如果 REGISTER 请求 To 头字段中的记录地址是 SIPS URI，则请求中的任何 Contact 头字段值**应当**也为 SIPS URI。客户端只有在联系地址所代表资源的安全性由其他手段保证时，才应在 SIPS 记录地址下注册非 SIPS URI；这可能适用于调用 SIP 之外协议的 URI，或由 TLS 之外协议保护的 SIP 设备。

注册无需更新所有绑定；典型情况下，UA 只更新自身的联系地址。

#### 10.2.1.1 设置联系地址的过期时间间隔

客户端发送 REGISTER 请求时，**可以**建议一个过期时间间隔，表明希望注册有效的时长（实际时间间隔由注册服务器依据本地策略选定，见 Section 10.3）。客户端有两种方式建议绑定的过期时间间隔：Expires 头字段，或 `"expires"` Contact 头字段参数。后者允许在单个 REGISTER 请求给出多个绑定时逐一建议过期时间，而前者为所有不含 `"expires"` 参数的 Contact 头字段值建议过期时间。

如果 REGISTER 中两种表达建议过期时间的方式都不存在，则表明客户端希望由服务器自行选择。

#### 10.2.1.2 联系地址之间的优先偏好

如果 REGISTER 请求中发送了多个 Contact，则注册 UA 意图将这些 Contact 头字段值中的所有 URI 与 To 字段中的记录地址关联。该列表可通过 Contact 头字段中的 `"q"` 参数排定优先级。`"q"` 参数表示相对于该记录地址的其他绑定而言，对该特定 Contact 头字段值的相对偏好。代理服务器如何使用该偏好指示见 Section 16.6。

### 10.2.2 删除绑定

注册属于软状态，若不刷新就会过期，但也可以显式删除。客户端可按 Section 10.2.1 所述尝试影响注册服务器选择的过期时间间隔。UA 通过在 REGISTER 请求中为某联系地址指定过期时间间隔 `"0"` 来请求立即删除该绑定。UA **应当**支持此机制，以便在过期时间间隔到来之前删除绑定。

REGISTER 专用的 Contact 头字段值 `"*"` 适用于所有注册，但**不得**使用，除非同时存在值为 `"0"` 的 Expires 头字段。

- 使用 `"*"` Contact 头字段值使注册 UA 无需知道各绑定的精确值，即可删除与某记录地址关联的所有绑定。

### 10.2.3 获取绑定

对任何 REGISTER 请求的成功响应都包含现有绑定的完整列表，无论请求是否包含 Contact 头字段。如果 REGISTER 请求不含 Contact 头字段，则绑定列表保持不变。

### 10.2.4 刷新绑定

每个 UA 负责刷新自己先前建立的绑定；UA **不应**刷新由其他 UA 建立的绑定。

来自注册服务器的 `200 (OK)` 响应包含枚举全部当前绑定的 Contact 字段列表。UA 使用 Section 19.1.4 的比较规则逐一比对每个联系地址，判断是否为自己创建：若是，则依据 `expires` 参数（若无则依据 Expires 字段值）更新过期时间间隔；随后 UA 在过期时间间隔到来之前，为其每个绑定发出 REGISTER 请求，**可以**将多次更新合并到一个 REGISTER 请求中。

UA **应当**在单次启动周期内对所有注册使用相同的 Call-ID。除非被重定向，注册刷新**应当**发往与原始注册相同的网络地址。

### 10.2.5 设置内部时钟

如果 REGISTER 请求的响应包含 Date 头字段，客户端**可以**利用该头字段获知当前时间，以校准任何内部时钟。

### 10.2.6 发现注册服务器

UA 可通过三种方式确定发送注册的目标地址：配置、使用记录地址、以及组播。UA 可以通过本规范范围之外的配置方式获知注册服务器地址。如果没有配置注册服务器地址，UA **应当**使用记录地址的主机部分作为 Request-URI，并运用常规 SIP 服务器定位机制 `[4]` 将请求发往该处。例如，用户 `"sip:carol@chicago.com"` 的 UA 将 REGISTER 请求寻址至 `"sip:chicago.com"`。

最后，UA 也可以配置为使用组播。组播注册发往知名的「所有 SIP 服务器」组播地址 `"sip.mcast.net"`（IPv4 为 `224.0.1.75`）。尚未分配知名的 IPv6 组播地址；必要时将另行文档化。SIP UA **可以**监听该地址，借此获知其他本地用户的位置（见 `[33]`），但不对该请求作出响应。

- 在某些环境中组播注册可能并不合适，例如多家企业共享同一局域网时。

### 10.2.7 发送请求

REGISTER 方法构造完成且消息目标确定后，UAC 遵循 Section 8.1.2 所述规程将 REGISTER 交给事务层。

如果事务层因 REGISTER 未得到响应而返回超时错误，UAC **不应**立即向同一注册服务器重试注册。

- 立即重试很可能同样超时；等待一段合理时间让导致超时的状况得以纠正，可减少不必要的网络负载。规范不强制规定具体时间间隔。

### 10.2.8 错误响应

如果 UA 收到 `423 (Interval Too Brief)` 响应，则**可以**在将 REGISTER 请求中所有联系地址的过期时间间隔设为大于或等于该 `423 (Interval Too Brief)` 响应 Min-Expires 头字段中的值之后，重试注册。

## 10.3 处理 REGISTER 请求

注册服务器是一种响应 REGISTER 请求、并维护可供其管理域内代理服务器与重定向服务器访问的绑定列表的 UAS。注册服务器按 Section 8.2 与 Section 17.2 处理请求，但只接受 REGISTER 请求。注册服务器**不得**生成 6xx 响应。

注册服务器**可以**视情况重定向 REGISTER 请求。常见用法是：监听组播接口的注册服务器以 `302 (Moved Temporarily)` 响应将组播 REGISTER 请求重定向至自身的单播接口。

如果 REGISTER 请求中包含 Record-Route 头字段，注册服务器**必须**予以忽略；注册服务器**不得**在对 REGISTER 请求的任何响应中包含 Record-Route 头字段。

- 注册服务器可能收到这样一个请求：它经过了某个把 REGISTER 当作未知请求处理并添加了 Record-Route 头字段值的代理。

注册服务器必须（例如通过配置）知晓自己为哪些域维护绑定。REGISTER 请求**必须**按接收顺序处理，也**必须**原子地处理，即某个 REGISTER 请求要么完全处理、要么完全不处理。每条 REGISTER 消息**必须**独立于任何其他注册或绑定变更进行处理。

收到 REGISTER 请求时，注册服务器遵循以下步骤：

1. 注册服务器检查 Request-URI，确定自己是否能够访问该 Request-URI 所标识域的绑定。若不能，且该服务器同时充当代理服务器，则服务器**应当**按 Section 16 所述的代理消息通用行为，将请求转发至所寻址的域。
2. 为保证注册服务器支持任何必要的扩展，注册服务器**必须**按 Section 8.2.2 中对 UAS 所述处理 Require 头字段值。
3. 注册服务器**应当**对 UAC 进行认证。SIP 用户代理的认证机制见 Section 22；注册行为绝不覆盖 SIP 的通用认证框架。如果没有可用的认证机制，注册服务器**可以**将 From 地址视为请求发起者所声明的身份。
4. 注册服务器**应当**判定已认证用户是否有权修改该记录地址的注册。例如，注册服务器可以查询授权数据库，该数据库将用户名映射到该用户有权修改绑定的记录地址列表。如果已认证用户无权修改绑定，注册服务器**必须**返回 `403 (Forbidden)` 并跳过其余步骤。

   在支持第三方注册的架构中，一个实体可能负责更新与多个记录地址关联的注册。

5. 注册服务器从请求的 To 头字段中提取记录地址。如果该记录地址对 Request-URI 中的域无效，注册服务器**必须**发送 `404 (Not Found)` 响应并跳过其余步骤。随后**必须**将该 URI 转换为规范形式：删除所有 URI 参数（包括 `user-param`），并将所有转义字符转换为未转义形式；结果用作绑定列表的索引。
6. 注册服务器检查请求是否包含 Contact 头字段。若不包含，则跳至最后一步。若包含，则检查是否存在某个 Contact 字段值含有特殊值 `"*"` 以及 Expires 字段。如果请求还有其他 Contact 字段或过期时间不为零，则请求无效，服务器**必须**返回 `400 (Invalid Request)` 并跳过其余步骤。若有效，注册服务器检查 Call-ID 是否与每个绑定所存储的值一致：若不一致，**必须**删除该绑定；若一致，则仅当请求中的 CSeq 高于该绑定所存储的值时才**必须**删除该绑定，否则**必须**中止更新且请求失败。
7. 注册服务器现在依次处理 Contact 头字段中的每个联系地址。对每个地址，按如下方式确定过期时间间隔：

   - 若字段值含有 `"expires"` 参数，则**必须**取该值作为请求的过期时间。
   - 若无此参数，但请求含有 Expires 头字段，则**必须**取该值作为请求的过期时间。
   - 若两者皆无，则**必须**取本地配置的默认值作为请求的过期时间。

   注册服务器**可以**选择小于所请求过期时间间隔的值。当且仅当所请求的过期时间间隔大于零、小于一小时且小于注册服务器配置的最小值时，注册服务器**可以**以 `423 (Interval Too Brief)` 响应拒绝该注册；该响应**必须**包含 Min-Expires 头字段，说明注册服务器愿意接受的最小过期时间间隔，然后跳过其余步骤。

   允许注册服务器设定注册时间间隔，可防止过于频繁的注册刷新，同时限制其需维护的状态并降低注册过期的可能性。注册的过期时间间隔常用于创建服务，例如「随我转移」服务中用户可能只在某终端短时在线。因此，注册服务器应当接受短时注册；只有当时间间隔短到刷新会损害注册服务器性能时才应拒绝请求。

   随后，注册服务器使用 URI 比较规则在当前绑定列表中搜索每个地址。若绑定不存在，则暂时添加；若绑定已存在，则检查 Call-ID 值：若现有绑定中的 Call-ID 与请求中的不同，则过期时间为零时**必须**删除该绑定，否则更新它；若相同，则注册服务器比较 CSeq 值：若高于现有绑定的 CSeq，则**必须**按上述方式更新或删除该绑定，否则**必须**中止更新且请求失败。

   该算法确保来自同一 UA 的乱序请求被忽略。

   每条绑定记录保存请求中的 Call-ID 与 CSeq 值。

   当且仅当所有绑定更新与添加均成功时，绑定更新**必须**提交（即对代理或重定向服务器可见）。若其中任何一项失败（例如后端数据库提交失败），请求**必须**以 `500 (Server Error)` 响应失败，且所有暂定的绑定更新**必须**撤销。

8. 注册服务器返回 `200 (OK)` 响应。该响应**必须**包含枚举全部当前绑定的 Contact 头字段值；每个 Contact 值**必须**带有 `"expires"` 参数，指示由注册服务器选定的过期时间间隔。响应**应当**包含 Date 头字段。

# 11 能力查询

SIP 方法 OPTIONS 允许 UA 向另一 UA 或代理服务器查询其能力，使客户端无需「振铃」对方即可发现受支持的方法、内容类型、扩展、编解码器等信息。例如，在客户端向 INVITE 插入某个尚不确定目标 UAS 是否支持的选项之前，可以先用 OPTIONS 查询目标 UAS，查看该选项是否在 Supported 头字段中返回。所有 UA **必须**支持 OPTIONS 方法。

OPTIONS 请求的目标由 Request-URI 标识，可以是另一 UA 或某台 SIP 服务器。如果 OPTIONS 寻址至代理服务器，则 Request-URI 的设置不带用户部分，与 REGISTER 请求的 Request-URI 设置方式类似。

此外，收到 Max-Forwards 头字段值为 0 的 OPTIONS 请求的服务器，**可以**无论 Request-URI 为何都对该请求作出响应。

- 此行为在 HTTP/1.1 中很常见；可用于「traceroute」式功能：通过发送一系列 Max-Forwards 值递增的 OPTIONS 请求，检查各跳服务器的能力。

与通用 UA 行为一样，如果 OPTIONS 未得到响应，事务层可能返回超时错误，这可能表明目标不可达因而不可用。

OPTIONS 请求**可以**作为已建立对话的一部分发送，以查询对端在后续对话中可能使用的能力。

## 11.1 OPTIONS 请求的构造

OPTIONS 请求按 Section 8.1.1 讨论的 SIP 请求标准规则构造。

OPTIONS 中**可以**出现 Contact 头字段。

**应当**包含 Accept 头字段，指示 UAC 希望在响应中收到的消息体类型；典型情况下设为描述 UA 媒体能力的格式，例如 SDP（`application/sdp`）。

对 OPTIONS 请求的响应被认为其作用域限于原始请求中的 Request-URI。不过，只有当 OPTIONS 作为已建立对话的一部分发送时，才能保证后续请求会由生成 OPTIONS 响应的服务器收到。

OPTIONS 请求示例：

```text
      OPTIONS sip:carol@chicago.com SIP/2.0
      Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKhjhs8ass877
      Max-Forwards: 70
      To: <sip:carol@chicago.com>
      From: Alice <sip:alice@atlanta.com>;tag=1928301774
      Call-ID: a84b4c76e66710
      CSeq: 63104 OPTIONS
      Contact: <sip:alice@pc33.atlanta.com>
      Accept: application/sdp
      Content-Length: 0
```

## 11.2 OPTIONS 请求的处理

对 OPTIONS 的响应按 Section 8.2.6 讨论的 SIP 响应标准规则构造。所选响应代码**必须**与该请求若为 INVITE 时应选的代码相同：即若 UAS 准备接受呼叫则返回 `200 (OK)`，若 UAS 忙则返回 `486 (Busy Here)`，等等。这使得 OPTIONS 请求可用于判定 UAS 的基本状态，从而指示其是否会接受 INVITE 请求。

在对话内收到的 OPTIONS 请求会生成与对话外构造完全相同的 `200 (OK)` 响应，且对对话没有任何影响。

由于代理对 OPTIONS 与 INVITE 请求的处理方式不同，OPTIONS 的这种用法存在局限：分叉的 INVITE 可能导致返回多个 `200 (OK)` 响应，而分叉的 OPTIONS 只会产生单个 `200 (OK)` 响应，因为代理按非 INVITE 方式处理它。规范性细节见 Section 16.7。

如果 OPTIONS 的响应由代理服务器生成，代理返回 `200 (OK)`，列出服务器的能力；该响应不含消息体。

Allow、Accept、Accept-Encoding、Accept-Language 与 Supported 头字段**应当**出现在对 OPTIONS 请求的 `200 (OK)` 响应中。如果响应由代理生成，则**应当**省略 Allow 头字段，因为代理与方法无关，列出允许方法会产生歧义。Contact 头字段**可以**出现在 `200 (OK)` 响应中，语义与 3xx 响应中相同，即可以列出一组替代名称与联系用户的方法。也可以出现 Warning 头字段。

**可以**发送消息体，其类型由 OPTIONS 请求中的 Accept 头字段决定（若不含 Accept 头字段，默认为 `application/sdp`）。如果所列类型中包含能够描述媒体能力的类型，UAS **应当**在响应中包含相应消息体。在 `application/sdp` 情形下构造此类消息体的细节见 `[13]`。

UAS 生成的 OPTIONS 响应示例（对应 Section 11.1 的请求）：

```text
      SIP/2.0 200 OK
      Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKhjhs8ass877
       ;received=192.0.2.4
      To: <sip:carol@chicago.com>;tag=93810874
      From: Alice <sip:alice@atlanta.com>;tag=1928301774
      Call-ID: a84b4c76e66710
      CSeq: 63104 OPTIONS
      Contact: <sip:carol@chicago.com>
      Contact: <mailto:carol@chicago.com>
      Allow: INVITE, ACK, CANCEL, OPTIONS, BYE
      Accept: application/sdp
      Accept-Encoding: gzip
      Accept-Language: en
      Supported: foo
      Content-Type: application/sdp
      Content-Length: 274
```

```text
      (SDP not shown)
```

# 12 对话

用户代理的一个关键概念是对话（dialog）。对话表示两个用户代理之间持续一段时间的点对点 SIP 关系，便于用户代理之间的消息排序以及双方请求的正确路由，并代表解释 SIP 消息的上下文。Section 8 讨论了对话外请求与响应与方法无关的 UA 处理；本节讨论如何利用这些请求与响应建立对话，以及随后如何在对话内发送后续请求与响应。

每个 UA 用一个对话 ID 标识对话，对话 ID 由 Call-ID 值、本地 tag 与远端 tag 组成。参与对话的各 UA 所持有的对话 ID 并不相同：具体而言，一个 UA 的本地 tag 与对端 UA 的远端 tag 相同。这些 tag 是不透明令牌，便于生成唯一的对话 ID。

对话 ID 也与所有响应以及任何 To 字段中带 tag 的请求相关联。计算消息对话 ID 的规则取决于该 SIP 网元是 UAC 还是 UAS：对 UAC，对话 ID 的 Call-ID 取自消息的 Call-ID，远端 tag 取自消息 To 字段中的 tag，本地 tag 取自消息 From 字段中的 tag（这些规则对请求与响应均适用）；对 UAS，对话 ID 的 Call-ID 取自消息的 Call-ID，远端 tag 取自消息 From 字段中的 tag，本地 tag 取自消息 To 字段中的 tag。

对话包含对话内后续消息传输所需的状态：对话 ID、本地序列号（用于排序该 UA 发往对端的请求）、远端序列号（用于排序对端发往该 UA 的请求）、本地 URI、远端 URI、远端目标、名为 `"secure"` 的布尔标志，以及路由集（有序 URI 列表）。路由集是向对端发送请求时需要经过的服务器列表。对话还可以处于「早期（early）」状态：当它由临时响应创建时即处于该状态，随后在收到 2xx 最终响应时转换到「已确认（confirmed）」状态；对于其他响应，或该对话始终未收到任何响应时，早期对话终止。

## 12.1 对话的创建

对话通过针对特定方法的请求生成非失败响应而创建。在本规范中，只有带 To tag 的 2xx 与 101–199 响应（且请求为 INVITE）会建立对话。由非最终响应建立的对话处于「早期」状态，称为早期对话。扩展**可以**定义创建对话的其他方式。Section 13 给出特定于 INVITE 方法的更多细节；此处描述不依赖方法的对话状态创建过程。

UA **必须**按下述方式为对话 ID 各组成部分赋值。

### 12.1.1 UAS 行为

当 UAS 以建立对话的响应（例如对 INVITE 的 2xx）答复请求时，UAS **必须**将请求中的所有 Record-Route 头字段值复制到响应中（包括 URI、URI 参数以及任何 Record-Route 头字段参数，无论 UAS 是否识别它们），且**必须**保持这些值的顺序。UAS **必须**在响应中加入 Contact 头字段，其中包含 UAS 希望后续对话内请求（对于 INVITE，还包括对 2xx 响应的 ACK）联系它的地址。通常该 URI 的主机部分为主机的 IP 地址或 FQDN。Contact 头字段中提供的 URI **必须**是 SIP 或 SIPS URI。如果发起对话的请求在 Request-URI、最顶层 Record-Route 头字段值（若有）或 Contact 头字段（若无 Record-Route）中包含 SIPS URI，则响应中的 Contact 头字段**必须**是 SIPS URI。该 URI **应当**具有全局作用域（即同一 URI 可用于该对话之外的消息）；同样，INVITE 中 Contact 头字段的 URI 作用域也不限于该对话，因此即使在该对话之外也可用于发往 UAC 的消息。

随后 UAS 构造对话状态，该状态**必须**在对话存续期间维护。

如果请求经 TLS 到达，且 Request-URI 包含 SIPS URI，则 `"secure"` 标志设为 TRUE。

路由集**必须**设为请求中 Record-Route 头字段的 URI 列表，按顺序取值并保留所有 URI 参数；若请求中无 Record-Route 头字段，则路由集**必须**设为空集。该路由集（即使为空）将覆盖该对话后续请求任何预先存在的路由集。远端目标**必须**设为请求 Contact 头字段中的 URI。

远端序列号**必须**设为请求 CSeq 头字段中的序列号值；本地序列号**必须**为空。对话 ID 的呼叫标识符部分**必须**设为请求中的 Call-ID 值；对话 ID 的本地 tag 部分**必须**设为对该请求响应中 To 字段的 tag（总是包含 tag），远端 tag 部分**必须**设为请求 From 字段中的 tag。UAS **必须**准备接收 From 字段中无 tag 的请求，此时视该 tag 值为 null。

- 这是为保持与 RFC 2543 的向后兼容，RFC 2543 并不强制要求 From tag。

远端 URI **必须**设为 From 字段中的 URI，本地 URI **必须**设为 To 字段中的 URI。

### 12.1.2 UAC 行为

当 UAC 发送可建立对话的请求（例如 INVITE）时，**必须**在请求的 Contact 头字段中提供具有全局作用域的 SIP 或 SIPS URI（即同一 SIP URI 可用于该对话之外的消息）。如果请求具有含 SIPS URI 的 Request-URI 或最顶层 Route 头字段值，则 Contact 头字段**必须**包含 SIPS URI。

当 UAC 收到建立对话的响应时，构造对话状态，该状态**必须**在对话存续期间维护。

如果请求经 TLS 发送，且 Request-URI 包含 SIPS URI，则 `"secure"` 标志设为 TRUE。

路由集**必须**设为响应中 Record-Route 头字段的 URI 列表，按**逆序**取值并保留所有 URI 参数；若响应中无 Record-Route 头字段，则路由集**必须**设为空集。该路由集（即使为空）将覆盖该对话后续请求任何预先存在的路由集。远端目标**必须**设为响应 Contact 头字段中的 URI。

本地序列号**必须**设为请求 CSeq 头字段中的序列号值；远端序列号**必须**为空（在对端 UA 于对话内发送请求时建立）。对话 ID 的呼叫标识符部分**必须**设为请求中的 Call-ID 值；对话 ID 的本地 tag 部分**必须**设为请求 From 字段中的 tag，远端 tag 部分**必须**设为响应 To 字段中的 tag。UAC **必须**准备接收 To 字段中无 tag 的响应，此时视该 tag 值为 null。

- 这是为保持与 RFC 2543 的向后兼容，RFC 2543 并不强制要求 To tag。

远端 URI **必须**设为 To 字段中的 URI，本地 URI **必须**设为 From 字段中的 URI。

## 12.2 对话内的请求

两个 UA 之间建立对话后，任一方**可以**按需在对话内发起新事务。发送请求的 UA 在该事务中充当 UAC 角色，接收请求的 UA 充当 UAS 角色；注意，这些角色可能与建立对话的事务中双方所担任的角色不同。

对话内请求**可以**包含 Record-Route 与 Contact 头字段，但这些请求不会导致对话的路由集被修改，尽管它们可能修改远端目标 URI：具体而言，非目标刷新请求不修改对话的远端目标 URI，而目标刷新请求会修改。对于由 INVITE 建立的对话，本规范定义的目标刷新请求只有 re-INVITE（见 Section 14）；其他扩展可为以其他方式建立的对话定义不同的目标刷新请求。

- 注意，ACK **不是**目标刷新请求。

目标刷新请求只更新对话的远端目标 URI，而不更新由 Record-Route 构成的路由集；更新后者会与符合 RFC 2543 的系统产生严重的向后兼容问题。

### 12.2.1 UAC 行为

#### 12.2.1.1 生成请求

对话内请求使用对话状态中保存的许多组件来构造。

- 请求 To 字段中的 URI **必须**设为对话状态中的远端 URI；请求 To 头字段中的 tag **必须**设为对话 ID 的远端 tag。
- 请求的 From URI **必须**设为对话状态中的本地 URI；请求 From 头字段中的 tag **必须**设为对话 ID 的本地 tag。若远端或本地 tag 的值为 null，则分别**必须**从 To 或 From 头字段中省略 tag 参数。

  在后续请求中沿用原始请求 To 与 From 字段中的 URI，是为了与 RFC 2543 向后兼容，RFC 2543 使用这些 URI 进行对话标识。本规范中仅使用 tag 进行对话标识；预计在本规范后续修订版中将废弃在对话内请求中强制回显原始 To 与 From URI 的做法。

- 请求的 Call-ID **必须**设为对话的 Call-ID。
- 对话内请求在每个方向上**必须**包含严格单调递增且连续的 CSeq 序列号（逐次加一），当然 ACK 与 CANCEL 除外，它们的编号等于被确认或被取消的请求。因此，若本地序列号非空，则**必须**将其加一，并将该值放入 CSeq 头字段；若本地序列号为空，则**必须**按 Section 8.1.1.5 的准则选择初始值。CSeq 头字段值中的方法字段**必须**与请求的方法一致。

  以 32 位长度而言，客户端可在单次呼叫中每秒生成一个请求、持续约 136 年才需要回绕。选择初始序列号时，应确保同一呼叫内的后续请求不会回绕。非零初始值允许客户端使用基于时间的初始序列号，例如客户端可取 32 位秒级时钟的 31 个最高有效位作为初始序列号。

UAC 使用远端目标与路由集构造请求的 Request-URI 与 Route 头字段。

- 若路由集为空，UAC **必须**将远端目标 URI 放入 Request-URI，且**不得**向请求添加 Route 头字段。
- 若路由集非空，且路由集中第一个 URI 含有 `lr` 参数（见 Section 19.1.1），UAC **必须**将远端目标 URI 放入 Request-URI，并**必须**包含 Route 头字段，按顺序列出路由集的所有值（包括所有参数）。
- 若路由集非空且第一个 URI 不含 `lr` 参数，UAC **必须**将路由集中的第一个 URI 放入 Request-URI，并剥离 Request-URI 中不允许出现的参数；UAC **必须**添加 Route 头字段，按顺序列出路由集其余的值（包括所有参数），然后将远端目标 URI 作为 Route 头字段的最后一个值。

例如，若远端目标为 `sip:user@remoteua`，路由集为：

```text
      <sip:proxy1>,<sip:proxy2>,<sip:proxy3;lr>,<sip:proxy4>
```

则请求将构造为如下 Request-URI 与 Route 头字段：

```text
   METHOD sip:proxy1
   Route: <sip:proxy2>,<sip:proxy3;lr>,<sip:proxy4>,<sip:user@remoteua>
```

- 若路由集第一个 URI 不含 `lr` 参数，则所指示的代理不理解本文档所述路由机制，将按 RFC 2543 的规定操作：转发消息时用收到的第一个 Route 头字段值替换 Request-URI。将原始 Request-URI 置于 Route 头字段末尾，可使其信息越过严格路由器而得以保留（当请求到达松散路由器时，它会重新成为 Request-URI）。

UAC **应当**在对话内任何目标刷新请求中包含 Contact 头字段；除非需要更改，其 URI **应当**与对话内先前请求所用者相同。若 `"secure"` 标志为 true，则该 URI **必须**是 SIPS URI。如 Section 12.2.2 所述，目标刷新请求中的 Contact 头字段会更新远端目标 URI，使 UA 在对话期间地址发生变化时能提供新的联系地址。

但非目标刷新请求不影响对话的远端目标 URI。

请求的其余部分按 Section 8.1.1 所述构造。

请求构造完成后，使用与对话外请求相同的规程（Section 8.1.2）计算服务器地址并发送请求。

- Section 8.1.2 的规程通常使请求发往最顶层 Route 头字段值或（无 Route 头字段时）Request-URI 所指示的地址；在一定限制下，它们允许将请求发往备用地址（例如未体现在路由集中的默认出站代理）。

#### 12.2.1.2 处理响应

UAC 将从事务层收到对该请求的响应。如果客户端事务返回超时，则视为 `408 (Request Timeout)` 响应。

UAC 收到对话内请求的 3xx 响应时的行为，与对话外发送请求时相同，见 Section 8.1.3.4。

- 但注意，UAC 尝试替代位置时，仍使用该对话的路由集来构造请求的 Route 头字段。

当 UAC 收到针对目标刷新请求的 2xx 响应时，若响应中存在 Contact 头字段，**必须**用其 URI 替换对话的远端目标 URI。

如果对话内请求的响应为 `481 (Call/Transaction Does Not Exist)` 或 `408 (Request Timeout)`，UAC **应当**终止该对话；若请求完全未收到任何响应（客户端事务会向 TU 报告超时），UAC **应当**同样终止对话。

- 对于由 INVITE 发起的对话，终止对话即发送 BYE。

### 12.2.2 UAS 行为

对话内发送的请求与其他任何请求一样都是原子性的：若 UAS 接受某请求，则执行与其关联的全部状态变更；若拒绝，则不执行任何状态变更。

- 注意，某些请求（如 INVITE）会影响多项状态。

UAS 从事务层接收请求。如果请求 To 头字段中带 tag，UAS 核心计算该请求对应的对话标识符，并与现有对话比较；若匹配，则为对话内请求。此时，UAS 首先应用 Section 8.2 讨论的对话外请求处理规则。

如果请求 To 头字段中带 tag，但对话标识符与任何现有对话都不匹配，则 UAS 可能曾崩溃并重启，或收到了发往另一个（可能已失败的）UAS 的请求（UAS 可以构造 To tag，使某个 UAS 能识别出该 tag 原本属于自己正在提供恢复服务的那个 UAS）；另一种可能是入站请求被简单错误路由。基于 To tag，UAS **可以**接受或拒绝该请求。对可接受的 To tag 接受请求可提供健壮性，使对话即便经历崩溃也能持续。希望支持此能力的 UA 必须考虑若干问题，例如即使在重启之间也要选择单调递增的 CSeq 序列号、重建路由集，以及接受超出范围的 RTP 时间戳与序列号。

如果 UAS 因不希望重建对话而拒绝请求，**必须**以 `481 (Call/Transaction Does Not Exist)` 状态码响应请求并交给服务器事务。

不改变对话任何状态的请求（例如 OPTIONS 请求）也可能在对话内收到，此时按对话外收到的情形处理。

如果远端序列号为空，**必须**将其设为请求 CSeq 头字段值中的序列号；如果远端序列号非空但请求的序列号低于远端序列号，则请求乱序，**必须**以 `500 (Server Internal Error)` 响应拒绝。如果远端序列号非空且请求的序列号高于远端序列号，则请求有序。CSeq 序列号高于远端序列号超过 1 是可能的，这并非错误状态，UAS **应当**准备接收并处理 CSeq 值比前一收到请求高出 1 以上的请求。随后 UAS **必须**将远端序列号设为请求 CSeq 头字段值中的序列号。

- 如果代理对 UAC 生成的请求发起质询，UAC 必须携带凭据重新提交请求，重新提交的请求将具有新的 CSeq 编号；UAS 从未见到第一个请求，因而会注意到 CSeq 编号空间中存在空缺，这种空缺不代表任何错误状态。

当 UAS 收到目标刷新请求时，若请求中存在 Contact 头字段，**必须**用其 URI 替换对话的远端目标 URI。

## 12.3 对话的终止

与方法无关的是：若对话外请求生成非 2xx 最终响应，则由对该请求的临时响应所创建的任何早期对话均告终止。终止已确认对话的机制与方法相关：本规范中，BYE 方法终止会话及其关联的对话，详见 Section 15。

# 13 发起会话

## 13.1 概览

当用户代理客户端希望发起会话（例如音频、视频或游戏）时，它构造 INVITE 请求，请求服务器建立会话。该请求可能被代理转发，最终到达一个或多个可能接受邀请的 UAS。这些 UAS 通常需要询问用户是否接受邀请；一段时间后，UAS 可通过发送 2xx 响应接受邀请（即建立会话）；若邀请未被接受，则依据拒绝原因发送 3xx、4xx、5xx 或 6xx 响应。在发送最终响应之前，UAS 还可以发送临时响应（1xx），向 UAC 通报联系被叫用户的进展。

在可能收到零个、一个或多个临时响应之后，UAC 将收到一个或多个 2xx 响应或一个非 2xx 最终响应。由于等待 INVITE 最终响应可能耗时较长，INVITE 事务的可靠性机制不同于其他请求（如 OPTIONS）。一旦收到最终响应，UAC 需要为收到的每个最终响应发送 ACK；发送 ACK 的步骤取决于响应类型：对 300–699 之间的最终响应，ACK 处理在事务层完成并遵循一套规则（见 Section 17）；对 2xx 响应，ACK 由 UAC 核心生成。

对 INVITE 的 2xx 响应建立会话，并在发出 INVITE 的 UA 与生成 2xx 响应的 UA 之间创建对话。因此，当（因 INVITE 分叉而）从不同远端 UA 收到多个 2xx 响应时，每个 2xx 都建立不同的对话，所有这些对话都属于同一次呼叫。

本节提供使用 INVITE 建立会话的细节。支持 INVITE 的 UA **必须**同时支持 ACK、CANCEL 与 BYE。

## 13.2 UAC 处理

### 13.2.1 创建初始 INVITE

由于初始 INVITE 表示对话外请求，其构造遵循 Section 8.1.1 的规程；针对 INVITE 这一特定情形还需要额外处理。

INVITE 中**应当**出现 Allow 头字段（Section 20.5），指示在对话存续期间，可在该 UA 上于对话内调用哪些方法。例如，能够在对话内接收 INFO 请求 `[34]` 的 UA **应当**包含列出 INFO 方法的 Allow 头字段。

INVITE 中**应当**出现 Supported 头字段（Section 20.37），枚举 UAC 理解的所有扩展。

INVITE 中**可以**出现 Accept 头字段（Section 20.1），指示 UA 在收到的响应中以及由该 INVITE 建立的对话内后续发给它的请求中可接受哪些 Content-Type。Accept 头字段对指示支持各种会话描述格式尤其有用。

UAC **可以**添加 Expires 头字段（Section 20.19）以限制邀请的有效期。若达到 Expires 头字段指示的时间仍未收到 INVITE 的最终应答，UAC 核心**应当**按 Section 9 为 INVITE 生成 CANCEL 请求。

UAC 还可能发现添加 Subject（Section 20.36）、Organization（Section 20.25）与 User-Agent（Section 20.41）等头字段很有用，它们都包含与 INVITE 相关的信息。

UAC **可以**选择向 INVITE 添加消息体。Section 8.1.1.10 说明如何构造描述消息体所需的头字段（其中包括 Content-Type）。

对包含会话描述的消息体有特殊规则：其对应的 Content-Disposition 为 `"session"`。SIP 采用提供/应答（offer/answer）模型：一个 UA 发送称为 offer 的会话描述，其中包含对会话的建议描述；offer 指示期望的通信手段（音频、视频、游戏）、这些手段的参数（如编解码器类型）以及接收应答方媒体的地址；另一 UA 以称为 answer 的另一会话描述作答，指示接受了哪些通信手段、适用于这些手段的参数以及接收提供方媒体的地址。一次 offer/answer 交换发生在对话上下文中，因此若一个 SIP INVITE 产生多个对话，则每个对话都是一次独立的 offer/answer 交换。offer/answer 模型规定了何时可发出 offer 与 answer 的限制（例如，一个 offer 进行中时不能发出新 offer），从而限制了 offer 与 answer 在 SIP 消息中出现的位置。本规范中，offer 与 answer 只能出现在 INVITE 请求、响应以及 ACK 中，其用法还受进一步限制。对于初始 INVITE 事务，规则如下：

- 初始 offer **必须**位于 INVITE 中，或者若不在 INVITE 中，则位于 UAS 回给 UAC 的第一条可靠非失败消息中；在本规范中即最终 2xx 响应。
- 若初始 offer 位于 INVITE 中，则 answer **必须**位于 UAS 回给 UAC 的、与该 INVITE 相关联的可靠非失败消息中；在本规范中只有对该 INVITE 的最终 2xx 响应。完全相同的 answer **也可以**置于 answer 之前发送的任何临时响应中。UAC **必须**将收到的第一个会话描述视为 answer，并**必须**忽略对初始 INVITE 的后续响应中的任何会话描述。
- 若初始 offer 位于 UAS 回给 UAC 的第一条可靠非失败消息中，则 answer **必须**位于对该消息的确认中（本规范中为对 2xx 响应的 ACK）。
- 在发送或收到对第一个 offer 的 answer 之后，UAC **可以**依据该方法的规定在请求中生成后续 offer，但仅当其已收到此前所有 offer 的 answer 且没有已发出而未获 answer 的 offer 时方可如此。
- 一旦 UAS 发送或收到对初始 offer 的 answer，UAS **不得**在对初始 INVITE 的任何响应中生成后续 offer；这意味着仅基于本规范的 UAS 在初始事务完成之前绝不会生成后续 offer。

具体地说，上述规则为仅符合本规范的 UA 规定了两种交换：offer 在 INVITE 中、answer 在 2xx 中（也可能同样出现在 1xx 中），或 offer 在 2xx 中、answer 在 ACK 中。所有支持 INVITE 的 UA **必须**支持这两种交换。

所有用户代理**必须**支持会话描述协议（SDP，RFC 2327 [1]）作为描述会话的手段，其用于构造 offer 与 answer 时**必须**遵循 `[13]` 定义的规程。

刚才所述的 offer/answer 模型限制只适用于 Content-Disposition 头字段值为 `"session"` 的消息体。因此，INVITE 与 ACK 都可能包含消息体（例如 INVITE 携带照片，Content-Disposition: render；ACK 携带会话描述，Content-Disposition: session）。

如果缺少 Content-Disposition 头字段，则 Content-Type 为 `application/sdp` 的消息体隐含 disposition `"session"`，其他内容类型隐含 `"render"`。

INVITE 创建完成后，UAC 遵循对话外请求的发送规程（Section 8），这将构造一个客户端事务，最终发送请求并将响应交付给 UAC。

### 13.2.2 处理 INVITE 响应

INVITE 交给 INVITE 客户端事务后，UAC 等待对 INVITE 的响应。如果 INVITE 客户端事务返回超时而非响应，TU 按 Section 8.1.3 所述，视同收到 `408 (Request Timeout)` 响应。

#### 13.2.2.1 1xx 响应

在收到一个或多个最终响应之前，可能到达零个、一个或多个临时响应。对 INVITE 请求的临时响应可创建「早期对话」。如果临时响应 To 字段中带 tag，且该响应的对话 ID 与现有对话均不匹配，则按 Section 12.1.2 定义的规程构造一个对话。

仅当 UAC 需要在初始 INVITE 事务完成前向对端发送对话内请求时，才需要该早期对话。临时响应中出现的头字段在对话处于早期状态期间适用（例如临时响应中的 Allow 头字段包含对话处于早期状态时可使用的方法）。

#### 13.2.2.2 3xx 响应

3xx 响应可包含一个或多个 Contact 头字段值，给出可能联系到被叫方的新地址。依据 3xx 响应的状态码（见 Section 21.3），UAC **可以**选择尝试这些新地址。

#### 13.2.2.3 4xx、5xx 与 6xx 响应

对 INVITE 只能收到一个非 2xx 最终响应。4xx、5xx 与 6xx 响应可包含 Contact 头字段值，指示可在何处找到关于该错误的更多信息。后续最终响应（只会在错误情形下到达）**必须**予以忽略。

收到非 2xx 最终响应时，所有早期对话均视为终止。

收到非 2xx 最终响应后，UAC 核心视 INVITE 事务已完成；对该响应的 ACK 生成由 INVITE 客户端事务处理（见 Section 17）。

#### 13.2.2.4 2xx 响应

由于分叉代理，UAC 针对单个 INVITE 请求可能收到多个 2xx 响应。每个响应由 To 头字段中的 tag 参数区分，各自代表一个不同的对话，具有不同的对话标识符。

如果 2xx 响应中的对话标识符与现有对话的对话标识符匹配，则**必须**将该对话转换到「已确认」状态，并**必须**按 Section 12.2.1.2 的规程基于该 2xx 响应重新计算对话的路由集；否则，**必须**按 Section 12.1.2 的规程构造一个处于「已确认」状态的新对话。

- 注意，唯一重新计算的状态是路由集；其他状态（如对话内已发送的最高序列号，包括远端与本地）不重新计算。仅重新计算路由集是出于向后兼容：RFC 2543 只要求在 2xx（而非 1xx）中回显 Record-Route 头字段。然而我们无法更新对话的全部状态，因为在早期对话内可能已经发送过对话内请求，从而修改了序列号等。

对从事务层收到的每个 2xx，UAC 核心**必须**生成一个 ACK 请求。ACK 的头字段构造方式与对话内发送的任何请求相同（见 Section 12），但 CSeq 及与认证相关的头字段除外：CSeq 头字段的序列号**必须**与被确认的 INVITE 相同，但 CSeq 方法**必须**为 `ACK`。ACK **必须**包含与 INVITE 相同的凭据。如果 2xx 根据上述规则包含 offer，则 ACK **必须**在消息体中携带 answer；如果 2xx 中的 offer 不可接受，UAC 核心**必须**在 ACK 中生成有效的 answer，然后立即发送 BYE。

ACK 构造完成后，使用 `[4]` 的规程确定目标地址、端口与传输协议；但该请求直接交给传输层发送，而非交给客户端事务，因为 ACK 的重传由 UAC 核心而非事务层处理。每当触发该 ACK 的 2xx 最终响应的重传到达时，**必须**将该 ACK 再次传给客户端传输层。

UAC 核心在收到第一个 2xx 响应后 `64*T1` 秒视 INVITE 事务已完成；此时所有尚未转换为已建立对话的早期对话均告终止。一旦 UAC 核心视 INVITE 事务已完成，便不会再有新的 2xx 响应到达。

如果在对 INVITE 的某个 2xx 响应作出确认之后，UAC 不想继续该对话，则**必须**按 Section 15 所述发送 BYE 请求终止该对话。

## 13.3 UAS 处理

### 13.3.1 INVITE 的处理

UAS 核心从事务层接收 INVITE 请求，首先执行 Section 8.2 的请求处理规程，该规程对对话内与对话外请求均适用。

假定上述处理完成且未生成响应，UAS 核心执行额外的处理步骤：

1. 若请求是含 Expires 头字段的 INVITE，UAS 核心按头字段值指示的秒数设置定时器；定时器触发时视该邀请已过期。如果邀请在 UAS 生成最终响应之前过期，**应当**生成 `487 (Request Terminated)` 响应。
2. 若请求是对话内请求，则首先应用 Section 12.2.2 所述与方法无关的处理；它也可能修改会话，详见 Section 14。
3. 若请求 To 头字段中带 tag 但对话标识符与任何现有对话均不匹配，UAS 可能曾崩溃并重启，或收到了发往另一个（可能已失败的）UAS 的请求；Section 12.2.2 给出在这种情况下实现健壮行为的指导。

以下处理假定该 INVITE 位于对话外，因而是为了建立新会话。

INVITE 可能包含会话描述，此时向 UAS 呈现的是该会话的 offer。即便 INVITE 位于对话外，用户也可能已经是该会话的参与者——例如用户被多个其他参与者邀请加入同一组播会议时。若需要，UAS **可以**利用会话描述中的标识符检测这种重复。例如，SDP 在 origin（o）字段中包含会话 ID 与版本号。如果用户已是该会话成员，且会话描述中的会话参数未变，UAS **可以**静默接受该 INVITE（即不提示用户而发送 2xx 响应）。

如果 INVITE 不含会话描述，则 UAS 被邀请参与会话，且 UAC 已要求 UAS 提供该会话的 offer；UAS **必须**在其回给 UAC 的第一条可靠非失败消息中提供 offer，在本规范中即对 INVITE 的 2xx 响应。

UAS 可以指示进展、接受、重定向或拒绝该邀请；在所有这些情形中，均按 Section 8.2.6 所述规程构造响应。

#### 13.3.1.1 进展

如果 UAS 无法立即答复邀请，可以选择向 UAC 指示某种进展（例如电话振铃的提示），这通过 101 至 199 之间的临时响应实现。这些临时响应会建立早期对话，因此除 Section 8.2.6 外还须遵循 Section 12.1.1 的规程。UAS **可以**发送任意多个临时响应，其中每一个**必须**指示相同的对话 ID，但这些响应不会被可靠投递。

如果 UAS 需要较长时间才能答复 INVITE，则需要请求「延期」，以防止代理取消该事务。当事务中两次响应间隔达 3 分钟时，代理可以选择取消事务。为防止被取消，UAS **必须**每分钟发送一个非 100 的临时响应，以应对临时响应丢失的可能。

- 当用户被置于保持状态，或与允许不接听即进行通信的 PSTN 系统互通时，INVITE 事务可能持续较长时间；后者在交互式语音应答（IVR）系统中很常见。

#### 13.3.1.2 INVITE 被重定向

如果 UAS 决定重定向呼叫，则发送 3xx 响应。`300 (Multiple Choices)`、`301 (Moved Permanently)` 或 `302 (Moved Temporarily)` 响应**应当**包含 Contact 头字段，其中含有一个或多个待尝试新地址的 URI。该响应交给 INVITE 服务器事务，由其负责重传。

#### 13.3.1.3 INVITE 被拒绝

常见情形是被叫方当前不愿或无法在此端系统上接听更多呼叫，此时**应当**返回 `486 (Busy Here)`。如果 UAS 知道没有其他端系统能够接受此呼叫，则**应当**改发 `600 (Busy Everywhere)` 响应；但一般而言 UAS 难以知晓这一点，故该响应通常不使用。响应交给 INVITE 服务器事务，由其负责重传。

拒绝 INVITE 中所含 offer 的 UAS **应当**返回 `488 (Not Acceptable Here)` 响应，并**应当**包含解释拒绝原因的 Warning 头字段值。

#### 13.3.1.4 INVITE 被接受

UAS 核心生成 2xx 响应。该响应建立对话，因此除 Section 8.2.6 外还须遵循 Section 12.1.1 的规程。

对 INVITE 的 2xx 响应**应当**包含 Allow 与 Supported 头字段，**可以**包含 Accept 头字段；包含这些头字段使 UAC 无需探测即可确定 UAS 在呼叫期间支持的特性与扩展。

如果 INVITE 请求包含 offer 且 UAS 尚未发送 answer，则 2xx **必须**包含 answer；如果 INVITE 不含 offer 且 UAS 尚未发送 offer，则 2xx **必须**包含 offer。

响应构造完成后交给 INVITE 服务器事务。但注意，INVITE 服务器事务一旦收到此最终响应并将其交给传输层即被销毁；因此，必须周期性地将响应直接交给传输层，直至 ACK 到达。2xx 响应交给传输层的重传间隔从 T1 秒开始，每次重传加倍，直至达到 T2 秒（T1 与 T2 定义见 Section 17）。当收到对该响应的 ACK 请求时停止响应重传，这与发送响应所用的传输协议无关。

- 由于 2xx 是端到端重传的，UAS 与 UAC 之间可能存在使用 UDP 的跳段；为确保跨这些跳段的可靠投递，即便 UAS 侧传输可靠，也需周期性地重传响应。

如果服务器重传 2xx 响应达 `64*T1` 秒仍未收到 ACK，则对话被确认，但会话**应当**终止，这通过 Section 15 所述的 BYE 完成。

# 14 修改现有会话

成功的 INVITE 请求（见 Section 13）既在两个用户代理之间建立对话，也通过 offer/answer 模型建立会话。Section 12 说明如何使用目标刷新请求修改现有对话（例如改变对话的远端目标 URI）；本节说明如何修改实际会话，包括改变地址或端口、增加媒体流、删除媒体流等。这通过在建立该会话的同一对话内发送新的 INVITE 请求实现；在现有对话内发送的 INVITE 请求称为 re-INVITE。

- 注意，单个 re-INVITE 可以同时修改对话与会话参数。

主叫方或被叫方均可修改现有会话。

UA 检测到媒体故障时的行为属于本地策略。但**不推荐**自动生成 re-INVITE 或 BYE，以避免拥塞时以流量淹没网络；无论如何，若自动发送这些消息，**应当**在一段随机化间隔之后发送。

- 注意，上段指的是自动生成的 BYE 与 re-INVITE；若用户因媒体故障挂机，UA 会照常发送 BYE 请求。

## 14.1 UAC 行为

适用于 INVITE 中会话描述的 offer/answer 模型（Section 13.2.1）同样适用于 re-INVITE。例如，希望增加媒体流的 UAC 会构造包含该媒体流的新 offer，并在发往对端的 INVITE 请求中发送。需要注意，发送的是会话的完整描述，而非仅发送变更部分，这支持各网元中的无状态会话处理以及故障切换与恢复能力。当然，UAC **可以**发送不含会话描述的 re-INVITE，此时对 re-INVITE 的第一条可靠非失败响应将包含 offer（本规范中为 2xx 响应）。

如果会话描述格式支持版本号，提供方**应当**指示会话描述的版本已改变。

re-INVITE 的 To、From、Call-ID、CSeq 与 Request-URI 按 Section 12 所述现有对话内常规请求的相同规则设置。

UAC **可以**选择不在 re-INVITE 中加入 Alert-Info 头字段或 Content-Disposition 为 `"alert"` 的消息体，因为 UAS 通常不会在收到 re-INVITE 时提示用户。

与可能分叉的 INVITE 不同，re-INVITE 绝不分叉，因此只会产生单个最终响应。re-INVITE 绝不分叉的原因是：其 Request-URI 将目标标识为与其建立对话的那个 UA 实例，而非用户的记录地址。

注意，当任一方向上已有 INVITE 事务进行中时，UAC **不得**在对话内发起新的 INVITE 事务。

1. 若存在进行中的 INVITE 客户端事务，TU **必须**等待该事务到达 completed 或 terminated 状态后再发起新 INVITE。
2. 若存在进行中的 INVITE 服务器事务，TU **必须**等待该事务到达 confirmed 或 terminated 状态后再发起新 INVITE。

但 UA **可以**在 INVITE 事务进行中发起常规事务，也**可以**在常规事务进行中发起 INVITE 事务。

如果 UA 收到针对 re-INVITE 的非 2xx 最终响应，会话参数**必须**保持不变，如同未发出 re-INVITE 一样。注意，如 Section 12.2.1.2 所述，若该非 2xx 最终响应为 `481 (Call/Transaction Does Not Exist)`、`408 (Request Timeout)`，或 re-INVITE 完全未收到响应（即 INVITE 客户端事务返回超时），UAC 将终止对话。

如果 UAC 收到针对 re-INVITE 的 `491` 响应，**应当**启动一个取值为 T 的定时器，T 的选择如下：

1. 若 UAC 是对话 ID 中 Call-ID 的所有者（即由它生成该值），T 在 2.1 至 4 秒之间随机选取，单位为 10 ms。
2. 若 UAC 不是对话 ID 中 Call-ID 的所有者，T 在 0 至 2 秒之间随机选取，单位为 10 ms。

定时器触发时，若 UAC 仍希望实施该会话修改，**应当**再尝试一次 re-INVITE；例如，若呼叫已通过 BYE 挂断，则不再发送 re-INVITE。

发送 re-INVITE 以及为 re-INVITE 的 2xx 响应生成 ACK 的规则与初始 INVITE 相同（Section 13.2.1）。

## 14.2 UAS 行为

Section 13.3.1 描述区分入站 re-INVITE 与入站初始 INVITE，以及处理现有对话内 re-INVITE 的规程。

如果 UAS 在同一对话内针对 CSeq 序列号更低的第一个 INVITE 尚未发送最终响应之前，就收到第二个 INVITE，**必须**对第二个 INVITE 返回 `500 (Server Internal Error)` 响应，并**必须**包含 Retry-After 头字段，其值为 0 至 10 秒之间随机选取的数字。

如果 UAS 在某对话上收到 INVITE，而它自己在该对话上发出的 INVITE 仍在进行中，**必须**对所收到的 INVITE 返回 `491 (Request Pending)` 响应。

如果 UA 收到针对现有对话的 re-INVITE，**必须**检查会话描述中的任何版本标识符，或若无版本标识符则检查会话描述内容，以判断其是否发生变化。若会话描述已变化，UAS **必须**相应调整会话参数（可能在询问用户确认之后）。

- 会话描述的版本号可用于适应会议新加入者的能力、增删媒体，或从单播会议切换为组播会议。

如果新会话描述不可接受，UAS 可通过对 re-INVITE 返回 `488 (Not Acceptable Here)` 响应予以拒绝；该响应**应当**包含 Warning 头字段。

如果 UAS 生成 2xx 响应却始终未收到 ACK，**应当**生成 BYE 以终止对话。

UAS **可以**选择不为 re-INVITE 生成 `180 (Ringing)` 响应，因为 UAC 通常不会向用户呈现该信息；出于同样原因，UAS **可以**选择不在对 re-INVITE 的响应中使用 Alert-Info 头字段或 Content-Disposition 为 `"alert"` 的消息体。

在 2xx 中提供 offer 的 UAS（因为 INVITE 不含 offer）**应当**如同发起全新呼叫一样构造 offer，但须遵守发送更新现有会话的 offer 所受约束（SDP 情形见 `[13]`）。具体而言，它**应当**包含 UA 愿意支持的所有媒体格式与媒体类型；UAS **必须**确保新会话描述在媒体格式、传输或其他需要对方支持的参数上与此前会话描述有交集，以避免对方不得不拒绝该会话描述。但若该 offer 对 UAC 不可接受，UAC **应当**生成带有效会话描述的 answer，再发送 BYE 终止会话。

# 15 终止会话

本节描述终止由 SIP 建立的会话的规程。会话状态与对话状态紧密相关：当会话由 INVITE 发起时，来自不同 UAS 的每个 1xx 或 2xx 响应都会创建一个对话，而若该响应完成了 offer/answer 交换，则同时创建一个会话。因此，每个会话都与创建它的那一个对话「关联」。如果初始 INVITE 生成非 2xx 最终响应，则终止通过该请求响应所创建的全部会话（若有）与全部对话（若有）；通过完成事务，非 2xx 最终响应也阻止了由该 INVITE 进一步创建任何会话。BYE 请求用于终止特定会话或尝试中的会话；此处特定会话即对话另一侧对端 UA 所对应的会话。当某对话上收到 BYE 时，与该对话关联的任何会话**应当**终止。UA **不得**在对话外发送 BYE。主叫方的 UA **可以**针对已确认或早期对话发送 BYE；被叫方的 UA **可以**针对已确认对话发送 BYE，但**不得**在早期对话上发送 BYE。

不过，在收到其 2xx 响应的 ACK 或服务器事务超时之前，被叫方 UA **不得**在已确认对话上发送 BYE。如果没有 SIP 扩展定义与该对话关联的其他应用层状态，BYE 也会终止该对话。

非 2xx 最终响应对 INVITE 的对话与会话的影响，使 CANCEL 的使用具有吸引力：CANCEL 试图促使 INVITE 产生非 2xx 响应（尤其是 `487`）。因此，若 UAC 希望完全放弃呼叫尝试，可发送 CANCEL。如果 INVITE 最终产生了对 INVITE 的 2xx 最终响应，则意味着在 CANCEL 处理期间某个 UAS 接受了邀请；UAC **可以**继续由任一 2xx 响应建立的会话，也**可以**用 BYE 终止它们。

- 「挂机」概念在 SIP 内并未严格定义，它特定于某种（尽管常见的）用户界面。典型情况下，用户挂机表示希望终止建立会话的尝试并终止所有已创建的会话：对主叫方 UA，若初始 INVITE 尚未产生最终响应，则意味着发送 CANCEL；若已产生最终响应，则向所有已确认对话发送 BYE。对被叫方 UA，通常意味着发送 BYE——假定用户摘机时已生成 2xx，故挂机将在收到 ACK 之后产生 BYE。这并不表示用户不能在收到 ACK 之前挂机，只是意味着其电话中的软件需要短暂维护状态以便正确清理。若特定 UI 允许用户在呼叫被应答前拒绝呼叫，则 `403 (Forbidden)` 是表达该意图的好方式；按上述规则，此时不能发送 BYE。

## 15.1 使用 BYE 请求终止会话

### 15.1.1 UAC 行为

BYE 请求按 Section 12 所述对话内任何请求的构造方式构造。

BYE 构造完成后，UAC 核心创建一个新的非 INVITE 客户端事务，并将 BYE 请求传入。一旦 BYE 请求传给客户端事务，UAC **必须**视会话已终止（并因此停止发送或监听媒体）。如果对 BYE 的响应为 `481 (Call/Transaction Does Not Exist)`、`408 (Request Timeout)`，或 BYE 完全未收到响应（即客户端事务返回超时），UAC **必须**视会话与对话均已终止。

### 15.1.2 UAS 行为

UAS 首先按 Section 8.2 所述的通用 UAS 处理流程处理 BYE 请求。收到 BYE 请求的 UAS 核心检查其是否匹配现有对话；若 BYE 不匹配任何现有对话，UAS 核心**应当**生成 `481 (Call/Transaction Does Not Exist)` 响应并交给服务器事务。

- 此规则意味着 UAC 发送的不带 tag 的 BYE 将被拒绝；这与允许不带 tag 的 BYE 的 RFC 2543 相比是一项变更。

收到针对现有对话的 BYE 请求的 UAS 核心**必须**遵循 Section 12.2.2 的规程处理该请求。完成后，UAS **应当**终止会话（并因此停止发送与监听媒体）；唯一可以选择不终止的情形是组播会话——即使对话中另一参与方已终止其参与，本方仍可继续参与。无论是否结束会话参与，UAS 核心**必须**对 BYE 生成 2xx 响应，并**必须**交给服务器事务发送。

UAS **仍必须**响应该对话上收到的任何未决请求；**推荐**对这些未决请求生成 `487 (Request Terminated)` 响应。

# 16 代理行为

## 16.1 概览

SIP 代理是将 SIP 请求路由至用户代理服务端、将 SIP 响应路由至用户代理客户端的网元。一条请求在到达 UAS 之前可能经过多个代理，每个代理都会作出路由决策，并在转发至下一网元前修改请求；响应则以相反顺序经过请求所穿过的同一组代理。

充当代理是 SIP 网元的一种逻辑角色。请求到达时，能够扮演代理角色的网元首先判断是否需要自行响应该请求：例如请求可能格式有误，或网元在充当代理前需要客户端提供凭据。网元**可以**以任何适当的错误码响应；直接响应请求时，该网元扮演 UAS 角色，**必须**按 Section 8.2 所述行为。

代理可针对每个新请求以有状态或无状态模式运行。无状态时代理仅充当简单转发网元：根据请求作出目标与路由决策，将每条请求向下游转发至单一网元，并将收到的每条响应向上游简单转发；转发后即丢弃关于该消息的信息。有状态代理则记住关于每个入站请求及其处理所引发的任何请求的信息（具体为事务状态），并利用这些信息影响与该请求关联的后续消息处理。有状态代理**可以**选择将请求「分叉」，路由至多个目的地；任何转发至多个位置的请求**必须**以有状态方式处理。

某些情况下，代理**可以**使用有状态传输（如 TCP）转发请求而不具备事务有状态性。例如，只要代理在消息中放入足够信息以便将响应沿请求到达的同一连接发回，就**可以**无状态地将请求从一个 TCP 连接转发至另一个连接；但当请求在不同类型传输之间转发、且代理的 TU 必须主动确保其中某条传输上的可靠投递时，**必须**以事务有状态方式转发。

有状态代理只要此前未做过会妨碍其初始即无状态运行的操作（例如分叉或生成 100 响应），就**可以**在处理请求期间的任何时刻转换为无状态操作；执行这种转换时只需丢弃全部状态，代理**不应**发起 CANCEL 请求。

无状态与有状态处理请求所涉及的大部分工作是相同的。接下来几个小节从有状态代理的视角撰写；最后一节指出无状态代理行为不同的地方。

## 16.2 有状态代理

有状态时，代理纯粹是一个 SIP 事务处理引擎，其行为通过 Section 17 定义的服务器事务与客户端事务来建模。有状态代理由一个称为代理核心（proxy core）的高层代理处理组件，将一个服务器事务与一个或多个客户端事务关联起来（见图 3）：入站请求由服务器事务处理，来自服务器事务的请求传给代理核心；代理核心决定请求的路由目标，选择一个或多个下一跳位置；发往每个下一跳位置的出站请求由各自关联的客户端事务处理；代理核心收集来自客户端事务的响应，并据此向服务器事务发送响应。

有状态代理为每个收到的新请求创建新的服务器事务，该请求随后的任何重传按 Section 17 由该服务器事务处理。就通过该服务器事务发送即时临时响应（如 100 Trying）而言，代理核心**必须**按 Section 8.2.6 所述扮演 UAS；因此，有状态代理**不应**对非 INVITE 请求生成 `100 (Trying)` 响应。

这是代理行为的模型，而非软件架构模型；实现可自由采用任何能够复现该模型所定义外部行为的方式。

对于所有新请求（包括方法未知的请求），拟代理该请求的网元**必须**：

1. 验证请求（Section 16.3）
2. 预处理路由信息（Section 16.4）
3. 确定请求的目标（Section 16.5）

```text
            +--------------------+
            |                    | +---+
            |                    | | C |
            |                    | | T |
            |                    | +---+
      +---+ |       Proxy        | +---+   CT = Client Transaction
      | S | |  "Higher" Layer    | | C |
      | T | |                    | | T |   ST = Server Transaction
      +---+ |                    | +---+
            |                    | +---+
            |                    | | C |
            |                    | | T |
            |                    | +---+
            +--------------------+
```

```text
               Figure 3: Stateful Proxy Model
```

4. 将请求转发至每个目标（Section 16.6）
5. 处理所有响应（Section 16.7）

## 16.3 请求验证

网元在代理请求之前，**必须**验证消息的有效性。有效消息必须通过以下检查：

1. 合理的语法
2. URI scheme
3. Max-Forwards
4. （可选）环路检测
5. Proxy-Require
6. Proxy-Authorization

若其中任何检查失败，网元**必须**按用户代理服务端方式行事（见 Section 8.2），以错误码响应。

注意，代理无需检测合并的请求，且**不得**将合并请求视为错误状态；收到请求的端点将按 Section 8.2.2.2 所述解决合并问题。

**1. 合理语法检查**

- 请求必须足够格式良好，以便由服务器事务处理；本请求验证后续步骤或「请求转发」一节所涉及的任何组件**必须**格式良好。任何其他组件无论格式是否良好，**应当**予以忽略，并在转发消息时保持不变；例如，网元不会因 Date 头字段畸形而拒绝请求，同样，代理也不会在转发前删除畸形的 Date 头字段。
- 本协议设计上可扩展，未来扩展可能随时定义新的方法与头字段。网元**不得**因请求包含其未知的方法或头字段而拒绝代理该请求。

**2. URI scheme 检查**

- 若 Request-URI 的 scheme 不被代理理解，代理**应当**以 `416 (Unsupported URI Scheme)` 响应拒绝请求。

**3. Max-Forwards 检查**

- Max-Forwards 头字段（Section 20.22）用于限制 SIP 请求可经过的网元数量。
- 若请求不含 Max-Forwards 头字段，则通过此检查。
- 若请求含 Max-Forwards 头字段且字段值大于零，则通过此检查。
- 若请求含 Max-Forwards 头字段且字段值为零（0），网元**不得**转发该请求。若请求为 OPTIONS，网元**可以**充当最终接收者并按 Section 11 响应；否则，网元**必须**返回 `483 (Too many hops)` 响应。

**4. 可选环路检测检查**

- 网元**可以**在转发请求前检查转发环路。若请求包含某个 Via 头字段，其 `sent-by` 值等于该代理此前放入先前请求的值，则说明该请求曾被此网元转发过：该请求要么已成环路，要么是合法地螺旋经过此网元。为判断请求是否成环，网元**可以**对该消息执行 Section 16.6 第 8 步所述的 branch 参数计算，并与该 Via 头字段中收到的参数比较：若相同则请求已成环，若不同则为螺旋，继续处理。若检测到环路，网元**可以**返回 `482 (Loop Detected)` 响应。

**5. Proxy-Require 检查**

- 本协议的未来扩展可能引入需要代理特殊处理的功能；端点在使用这些功能的请求中会包含 Proxy-Require 头字段，告知代理若不理解该功能便不得处理该请求。
- 若请求包含的 Proxy-Require 头字段（Section 20.29）中有一个或多个此网元不理解的 option-tag，网元**必须**返回 `420 (Bad Extension)` 响应，且该响应**必须**包含 Unsupported（Section 20.40）头字段，列出该网元不理解的那些 option-tag。

**6. Proxy-Authorization 检查**

- 若网元在转发请求前需要凭据，则**必须**按 Section 22.3 所述检查请求；该节还定义检查失败时网元必须执行的动作。

## 16.4 路由信息预处理

代理**必须**检查请求的 Request-URI。如果请求的 Request-URI 包含本代理此前放入 Record-Route 头字段的值（见 Section 16.6 第 4 项），代理**必须**用 Route 头字段中的最后一个值替换请求中的 Request-URI，并从 Route 头字段中移除该值；随后代理**必须**如同收到此修改后的请求一样继续处理。

- 这只会发生在向代理发送请求的网元（可能是端点）是严格路由器时。接收时这种改写对于与这些网元保持向后兼容是必要的，也使遵循本规范的网元能够穿过严格路由代理保留 Request-URI（见 Section 12.2.1.1）。
- 此要求并不强制代理维护状态以检测其此前放入 Record-Route 头字段的 URI；代理只需在这些 URI 中放入足够信息，以便日后再次出现时能够认出是自己提供的值。

如果 Request-URI 包含 `maddr` 参数，代理**必须**检查其值是否属于代理配置为负责的地址或域集合。如果 Request-URI 的 `maddr` 参数值是代理所负责的，且请求是通过 Request-URI 中（显式或默认）指示的端口与传输收到的，则代理**必须**剥离 `maddr` 及任何非默认端口或传输参数，并如同请求中未出现这些值一样继续处理。

- 请求可能带着与代理匹配的 `maddr` 到达，但使用的端口或传输与 URI 中指示的不同；这种请求需要被转发至代理使用该指示端口与传输处理。

如果 Route 头字段中的第一个值指示本代理，代理**必须**从请求中移除该值。

## 16.5 确定请求目标

接下来代理计算请求的目标集合。目标集合要么由请求内容预先确定，要么从抽象位置服务获得；集合中每个目标以一个 URI 表示。

如果请求的 Request-URI 包含 `maddr` 参数，则**必须**将 Request-URI 作为唯一目标 URI 放入目标集，代理**必须**转至 Section 16.6。

如果 Request-URI 的域指示的域不是此网元所负责的，则**必须**将 Request-URI 作为唯一目标放入目标集，网元**必须**转至请求转发任务（Section 16.6）。

- 代理可能收到发往其不负责域的请求，情形很多；处理出站呼叫的防火墙代理（类似 HTTP 代理处理出站请求的方式）就是常见例子。

如果请求的目标集未按上述方式预先确定，则意味着此网元负责 Request-URI 中的域，网元**可以**采用任何机制确定请求的发送目标。这些机制都可建模为访问抽象位置服务：可以是从 SIP 注册服务器创建的位置服务获取信息、读取数据库、查询在线状态服务器、利用其他协议，或者仅对 Request-URI 执行算法替换。访问注册服务器构建的位置服务时，Request-URI **必须**先按 Section 10.3 所述规范化，再用作索引；这些机制的输出用于构造目标集。

如果 Request-URI 提供的信息不足以使代理确定目标集，代理**应当**返回 `485 (Ambiguous)` 响应，并**应当**包含 Contact 头字段，给出待尝试的新地址 URI。例如，发往 `sip:John.Smith@company.com` 的 INVITE 在位置服务列有多个 John Smith 的代理处可能存在歧义；详见 Section 21.4.23。

目标集的构造**可以**使用请求中或关于请求以及网元当前环境的任何信息：例如，可依据头字段与消息体的内容或有无、请求到达的时刻、到达的接口、先前请求的失败，甚至网元当前的利用率来构造不同集合。

通过这些服务定位到潜在目标时，将其 URI 加入目标集；目标在目标集中只能放置一次，若某目标 URI 已存在于集合中（按该 URI 类型的相等定义判断），则**不得**再次加入。

如果原始请求的 Request-URI 未指示本代理负责的资源，代理**不得**向目标集添加额外目标。

- 代理只有负责某个 URI 时才能在转发过程中修改该请求的 Request-URI；若不负责该 URI，则也不会如下文所述对 3xx 或 416 响应进行递归。

如果原始请求的 Request-URI 指示了本代理负责的资源，代理**可以**在开始请求转发之后继续向目标集添加目标，**可以**利用该处理过程中获得的任何信息确定新目标。例如，代理可以选择将重定向响应（3xx）中获得的 contact 纳入目标集。如果代理在构建目标集时使用了动态信息来源（例如查询 SIP 注册服务器），**应当**在处理请求期间持续监视该来源，新位置可用时**应当**加入目标集；同样，任何给定 URI **不得**多次加入集合。

- 只允许 URI 加入集合一次可减少不必要的网络流量，并在纳入重定向请求的 contact 时防止无限递归。

例如，一种简单位置服务是「空操作（no-op）」：目标 URI 等于入站请求 URI，请求被发往某个特定下一跳代理作进一步处理。在 Section 16.6 第 6 项的请求转发过程中，该下一跳的身份（以 SIP 或 SIPS URI 表示）会作为最顶层 Route 头字段值插入请求。

如果 Request-URI 指示的是本代理上不存在的资源，代理**必须**返回 `404 (Not Found)` 响应。

如果应用上述全部规则后目标集仍为空，代理**必须**返回错误响应，**应当**为 `480 (Temporarily Unavailable)` 响应。

## 16.6 请求转发

一旦目标集非空，代理**可以**开始转发请求。有状态代理**可以**按任意顺序处理目标集：可以串行处理多个目标（待每个客户端事务完成后再启动下一个），可以与所有目标并行启动客户端事务，也可以任意将集合分组、串行处理各组并并行处理组内各目标。

常见的排序机制是使用从 Contact 头字段获得的目标的 `qvalue` 参数（见 Section 20.10）：按 qvalue 从高到低处理目标，qvalue 相同的目标可并行处理。

有状态代理必须有机制在收到响应时维护目标集，并将每个转发请求对应的响应与原始请求关联起来；在此模型中，该机制是代理层在转发第一个请求之前创建的「响应上下文（response context）」。

对每个目标，代理按以下步骤转发请求：

1. 复制收到的请求
2. 更新 Request-URI
3. 更新 Max-Forwards 头字段
4. 可选地添加 Record-Route 头字段值
5. 可选地添加其他头字段
6. 后处理路由信息
7. 确定下一跳地址、端口与传输协议
8. 添加 Via 头字段值
9. 必要时添加 Content-Length 头字段
10. 转发新请求
11. 设置定时器 C

各步骤详述如下：

**1. 复制请求**

代理从收到请求的副本开始。副本最初**必须**包含收到请求中的所有头字段；下文处理中未详述的字段**不得**移除，副本**应当**保持收到请求中头字段的顺序，代理**不得**对同名头字段值重新排序（见 Section 7.3.1），也**不得**添加、修改或删除消息体。

实际实现无需真正复制，主要要求是对每个下一跳的处理都从同一请求开始。

**2. Request-URI**

副本起始行中的 Request-URI **必须**替换为该目标对应的 URI；若该 URI 含有 Request-URI 中不允许的参数，**必须**将其移除。

这是代理角色的本质，也是代理将请求路由至目的地的机制。

某些情况下，收到的 Request-URI 未经修改即放入目标集；对该目标而言，上述替换实际上为空操作。

**3. Max-Forwards**

如果副本包含 Max-Forwards 头字段，代理**必须**将其值减一（1）。

如果副本不含 Max-Forwards 头字段，代理**必须**添加一个，其值**应当**为 70。

某些现有 UA 在请求中不提供 Max-Forwards 头字段。

**4. Record-Route**

如果此代理希望留在该请求（假定它创建了对话）所建立对话的未来请求路径上，则**必须**在副本中任何现有 Record-Route 头字段值之前插入一个 Record-Route 头字段值，即使请求中已存在 Route 头字段亦如此。

建立对话的请求可能包含预加载的 Route 头字段。

如果该请求已是某对话的一部分，且代理希望留在该对话未来请求路径上，**应当**插入一个 Record-Route 头字段值。在 Section 12 所述的正常端点运行中，这些 Record-Route 头字段值不会对端点使用的路由集产生影响。

如果代理选择不向已属于对话的请求插入 Record-Route 头字段值，它仍会留在路径上；但当某个失败的端点重建对话时，它将被从路径中移除。

代理**可以**向任何请求插入 Record-Route 头字段值；若请求不建立对话，端点将忽略该值。端点如何使用 Record-Route 头字段值构造 Route 头字段见 Section 12。

请求路径上的每个代理独立决定是否添加 Record-Route 头字段值；请求中已存在 Record-Route 头字段并不强制本代理也添加值。

放入 Record-Route 头字段值的 URI **必须**是 SIP 或 SIPS URI，且**必须**包含 `lr` 参数（见 Section 19.1.1）；该 URI 对请求转发至的每个目的地**可以**不同。除非代理确知（例如在私有网络中）处于后续请求路径上的下一跳下游网元支持该传输协议，否则该 URI **不应**包含 `transport` 参数。

代理提供的该 URI 将被其他某个网元用于作出路由决策；一般而言，本代理无法知晓该网元的能力，因此必须将自己限于 SIP 实现的必备要素：SIP URI 以及 TCP 或 UDP 传输。

放入 Record-Route 头字段的 URI，在对其应用 `[4]` 的服务器定位规程时，**必须**解析到插入该 URI 的网元（或合适的替代者），以便后续请求到达同一 SIP 网元。如果 Request-URI 包含 SIPS URI，或（第 6 项后处理之后的）最顶层 Route 头字段值包含 SIPS URI，则放入 Record-Route 头字段的 URI **必须**是 SIPS URI。此外，如果请求不是经 TLS 收到的，代理**必须**插入一个 Record-Route 头字段。类似地，若代理经 TLS 收到请求，但（第 6 项后处理之后）生成的请求在 Request-URI 或最顶层 Route 头字段值中不含 SIPS URI，则**必须**插入一个非 SIPS URI 的 Record-Route 头字段。

位于安全边界的代理必须在整个对话期间留在该边界上。

如果放入 Record-Route 头字段的 URI 在响应中回传时需要改写，则该 URI **必须**具有足够辨识度，以便届时定位（请求可能螺旋经过该代理，导致添加多个 Record-Route 头字段值）。Section 16.7 第 8 项推荐了一种使 URI 足够可区分的机制。

代理**可以**在 Record-Route 头字段值中包含参数；这些参数会在对该请求的某些响应（如 INVITE 的 `200 (OK)`）中回显，可用于将状态保存在消息中而非代理中。

如果代理需要出现在任何类型对话的路径上（例如跨越防火墙的对话），则**应当**向每个使用方法未知的请求添加 Record-Route 头字段值，因为该方法可能具有对话语义。

代理放入 Record-Route 头字段的 URI 仅在该事务所在对话的存续期内有效。例如，对话有状态代理**可以**在对话终止后拒绝接受 Request-URI 中带有该值的未来请求；非对话有状态代理当然不知道对话何时终止，但它们**可以**在该值中编码足够信息，用于与未来请求的对话标识符比对，并**可以**拒绝不匹配该信息的请求。端点**不得**在所提供 URI 的对话之外使用该从 Record-Route 头字段获得的 URI。关于端点使用 Record-Route 头字段的更多信息见 Section 12。

记录路由（record-routing）可能是某些服务所必需的，这些服务要求代理观察对话中的全部消息；但它会减慢处理并损害可扩展性，因此代理只应在特定服务需要时才执行记录路由。

Record-Route 过程设计用于任何发起对话的 SIP 请求；本规范中 INVITE 是唯一此类请求，但协议扩展**可以**定义其他请求。

**5. 添加其他头字段**

代理此时**可以**向副本添加任何其他适当的头字段。

**6. 后处理路由信息**

代理可能有本地策略，强制请求在送达目的地之前经过特定的一组代理。代理**必须**确保所有这些代理都是松散路由器；通常只有这些代理处于同一管理域内时才能确定这一点。这组代理由一组 URI 表示（每个都包含 `lr` 参数）；该组 URI **必须**在任何现有值之前推送到副本的 Route 头字段中；若不存在 Route 头字段，**必须**添加它并包含该 URI 列表。

如果代理有本地策略强制请求经过某一特定代理，则除向 Route 头字段推送 Route 值之外，另一种选择是绕过下文第 10 项的转发逻辑，直接将请求发送至该特定代理的地址、端口与传输。如果请求已含 Route 头字段，则**不得**使用此替代方案，除非已知下一跳代理是松散路由器；否则**可以**使用，但上述 Route 插入机制因其健壮性、灵活性、通用性与操作一致性而更受推荐。此外，若 Request-URI 包含 SIPS URI，**必须**使用 TLS 与该代理通信。

如果副本包含 Route 头字段，代理**必须**检查其第一个值中的 URI：若该 URI 不含 `lr` 参数，代理**必须**按如下方式修改副本：

- 代理**必须**将 Request-URI 作为最后一个值放入 Route 头字段。
- 随后代理**必须**将第一个 Route 头字段值放入 Request-URI，并从 Route 头字段中移除该值。

将 Request-URI 追加到 Route 头字段，是用于将 Request-URI 中的信息穿过严格路由网元传递的机制的一部分；将第一个 Route 头字段值「弹出」至 Request-URI，则使消息符合严格路由网元期望收到的格式（其自身 URI 位于 Request-URI 中，下一个待访问位置位于第一个 Route 头字段值中）。

**7. 确定下一跳地址、端口与传输协议**

代理可能有本地策略，将请求发往特定的 IP 地址、端口与传输协议，而不考虑 Route 与 Request-URI 的值。若代理不能确信该 IP 地址、端口与传输协议对应的是松散路由器服务器，则**不得**使用这种策略。但这种通过特定下一跳发送请求机制**不推荐**；为此目的**应当**改用上述 Route 头字段。

在不存在此类覆盖机制时，代理按如下方式应用 `[4]` 所列的规程以确定请求的发送目标：如果代理已按上述第 6 步将请求重新格式化以发往严格路由网元，则代理**必须**将这些规程应用于请求的 Request-URI；否则，代理**必须**将这些规程应用于 Route 头字段中的第一个值（若存在），否则应用于 Request-URI。这些规程将产生一个有序的「（地址、端口、传输协议）」元组集合。无论使用哪个 URI 作为 `[4]` 规程的输入，只要 Request-URI 指定的是 SIPS 资源，代理**必须**如同输入 URI 为 SIPS URI 一样执行 `[4]` 的规程。

如 `[4]` 所述，代理**必须**尝试将消息投递至该集合中的第一个元组，并按顺序遍历集合直至投递尝试成功。

对尝试的每个元组，代理**必须**按适合该元组的格式组织消息，并通过第 8 至 10 步所述的新客户端事务发送请求。

由于每次尝试都使用新的客户端事务，因而代表一个新的分支；因此，第 8 步插入的 Via 头字段中所提供的 `branch` 参数，对每次尝试**必须**不同。

如果客户端事务报告发送请求失败或其状态机超时，代理继续尝试该有序集合中的下一个地址；若有序集合耗尽，则请求无法转发至目标集中的此网元。代理无需在响应上下文中放置任何内容，但其他行为如同目标集中的此网元返回了 `408 (Request Timeout)` 最终响应。

**8. 添加 Via 头字段值**

代理**必须**在副本中现有 Via 头字段值之前插入一个 Via 头字段值，其构造遵循 Section 8.1.1.7 的相同准则。这意味着代理将计算自己的 `branch` 参数，该参数对该分支全局唯一，并包含必需的 magic cookie。注意，这也意味着对于螺旋或环路请求每次经过该代理的实例，branch 参数都将不同。

选择检测环路的代理在用于构造 branch 参数的值上还有一个额外约束：选择检测环路的代理**应当**创建一个可由实现拆分为两部分的 branch 参数。第一部分必须满足上文 Section 8.1.1.7 的约束；第二部分用于执行环路检测并区分环路与螺旋。

环路检测通过验证请求返回代理时，那些对请求处理有影响字段是否未发生变化来完成。放在 branch 参数这一部分的值**应当**反映所有这些字段（包括任何 Route、Proxy-Require 与 Proxy-Authorization 头字段）。这确保当请求被路由回代理且其中某个字段发生变化时，被当作螺旋而非环路处理（见 Section 16.3）。构造该值的一种常见方式是计算如下内容的密码学哈希：To tag、From tag、Call-ID 头字段、收到的请求的 Request-URI（转换之前）、最顶层 Via 头，以及 CSeq 头字段中的序列号，外加可能存在的任何 Proxy-Require 与 Proxy-Authorization 头字段。计算哈希的算法取决于实现，但以十六进制表示的 MD5（RFC 1321 [35]）是合理选择。（token 不允许使用 Base64。）

如果代理希望检测环路，它所提供的 branch 参数**必须**依赖于所有影响请求处理的信息，包括入站 Request-URI 以及任何影响请求准入或路由的头字段。这是区分环路请求与路由参数在返回此服务器前已发生变化的请求所必需的。

请求方法**不得**计入 branch 参数的计算。特别是 CANCEL 请求与（针对非 2xx 响应的）ACK 请求**必须**与其所取消或确认的对应请求具有相同的 branch 值；处理这些请求的服务器使用该 branch 参数来关联这些请求（见 Sections 17.2.3 与 9.2）。

**9. 必要时添加 Content-Length 头字段**

如果请求将通过基于流的传输发往下一跳，且副本不含 Content-Length 头字段，代理**必须**插入一个，其值为请求消息体的正确长度（见 Section 20.14）。

**10. 转发请求**

有状态代理**必须**按 Section 17.1 所述为此请求创建新的客户端事务，并指示该事务使用第 7 步确定的地址、端口与传输协议发送请求。

**11. 设置定时器 C**

为处理 INVITE 请求始终不产生最终响应的情形，TU 使用一个称为定时器 C 的定时器。代理 INVITE 请求时，**必须**为每个客户端事务设置定时器 C，该定时器**必须**大于 3 分钟。Section 16.7 第 2 项讨论如何用临时响应更新该定时器，Section 16.8 讨论定时器触发时的处理。

## 16.7 响应处理

网元收到响应时，首先尝试查找与该响应匹配的客户端事务（Section 17.1.3）。若未找到，则网元**必须**按无状态代理（见下文）处理该响应（即使它是信息性响应）；若找到匹配，则将响应交给该客户端事务。

- 转发找不到客户端事务（或更一般地说，找不到曾发送关联请求的任何记录）的响应可提高健壮性，特别是确保对 INVITE 请求的「迟到」2xx 响应得到正确转发。

当客户端事务将响应传给代理层时，**必须**执行以下处理：

1. 找到相应的响应上下文
2. 针对临时响应更新定时器 C
3. 移除最顶层 Via
4. 将响应加入响应上下文
5. 检查此响应是否应当立即转发
6. 必要时从响应上下文中选出最佳最终响应

如果与响应上下文关联的所有客户端事务均已终止却仍未转发任何最终响应，代理必须从目前所见响应中选择并转发「最佳」响应。

对每一个被转发的响应**必须**执行以下处理（对每个请求通常会转发多个响应：至少每个临时响应以及一个最终响应）：

7. 必要时聚合授权头字段值
8. 可选地改写 Record-Route 头字段值
9. 转发响应
10. 生成任何必要的 CANCEL 请求

各步骤详述如下：

**1. 查找上下文**

代理使用 Section 16.6 所述的键定位其在转发原始请求之前创建的「响应上下文」，其余处理步骤均在该上下文中进行。

**2. 针对临时响应更新定时器 C**

对于 INVITE 事务，如果响应是状态码介于 101 至 199（含）之间的临时响应（即除 100 之外的任何临时响应），代理**必须**为该客户端事务重置定时器 C；该定时器**可以**重置为不同值，但该值**必须**大于 3 分钟。

**3. Via**

代理从响应中移除最顶层 Via 头字段值。

如果响应中不再剩有 Via 头字段值，则该响应是发给此网元的，**不得**转发；本节其余处理不对该消息执行，改为遵循 Section 8.1.3 所述的 UAC 处理规则（传输层处理已经发生）。

例如，当网元按 Section 10（原文如此）生成 CANCEL 请求时便会出现这种情况。

**4. 将响应加入上下文**

收到的最终响应存储在响应上下文中，直至与该上下文关联的服务器事务上生成最终响应。该响应可能成为在该服务器事务上返回的最佳最终响应的候选；即便未被选中，形成最佳响应时也可能用到该响应中的信息。

若代理选择对 3xx 响应中的某些 contact 进行递归（将其加入目标集），则**必须**在把该响应加入响应上下文之前，从响应中移除这些 contact。但如果原始请求的 Request-URI 为 SIPS URI，代理**不应**递归至非 SIPS URI。如果代理对 3xx 响应中的所有 contact 都进行了递归，则**不应**将由此产生的无 contact 响应加入响应上下文。

在将响应加入响应上下文之前移除 contact，可防止上游下一网元重试本代理已尝试过的某个位置。

3xx 响应可能混合包含 SIP、SIPS 与非 SIP URI；代理可以选择对 SIP 与 SIPS URI 进行递归，而将剩余的 URI 放入响应上下文以便（可能）在最终响应中返回。

如果代理对某个 Request-URI scheme 非 SIP 的请求收到 `416 (Unsupported URI Scheme)` 响应，而原始收到请求的 scheme 是 SIP 或 SIPS（即代理在代理请求时将 scheme 从 SIP 或 SIPS 改成了其他 scheme），则代理**应当**向目标集添加一个新的 URI，该 URI **应当**是刚尝试过的非 SIP URI 的 SIP URI 版本。对于 tel URL，可通过将 tel URL 的 `telephone-subscriber` 部分放入 SIP URI 的用户部分，并将主机部分设为先前请求发往的域来实现；从 tel URL 构造 SIP URI 的更多细节见 Section 19.1.6。

与 3xx 响应一样，如果代理通过尝试 SIP 或 SIPS URI 而对 416「递归」，则**不应**将该 416 响应加入响应上下文。

**5. 检查响应是否转发**

在服务器事务上尚未发送最终响应之前，**必须**立即转发以下响应：

- 除 `100 (Trying)` 之外的任何临时响应
- 任何 2xx 响应

如果收到 6xx 响应，则不立即转发，但有状态代理**应当**按 Section 10（原文如此）取消所有未决客户端事务，且**不得**在此上下文中创建任何新分支。

与 RFC 2543 相比这是一项变更：RFC 2543 要求代理立即转发 6xx 响应。对于 INVITE 事务，这种做法存在问题：2xx 响应可能到达另一分支，此时代理将不得不转发该 2xx，导致 UAC 可能先收到 6xx 响应再收到 2xx 响应，而这是绝不应被允许发生的。按新规则，代理收到 6xx 后将发出 CANCEL 请求，通常会使所有未决客户端事务返回 `487` 响应，届时再将 6xx 向上游转发。

在服务器事务上已发送最终响应之后，**必须**立即转发以下响应：

- 对 INVITE 请求的任何 2xx 响应

有状态代理**不得**立即转发任何其他响应；特别地，有状态代理**不得**转发任何 `100 (Trying)` 响应。那些可作为日后「最佳」响应转发的候选响应，已按「将响应加入上下文」一步收集。

任何选择立即转发的响应，**必须**按「聚合授权头字段值」至「Record-Route」各步骤处理。

本步骤与下一步共同确保：有状态代理对非 INVITE 请求恰好转发一个最终响应，对 INVITE 请求则恰好转发一个非 2xx 响应，或者一个或多个 2xx 响应。

**6. 选择最佳响应**

如果上述规则未立即转发任何最终响应，且此响应上下文中的所有客户端事务均已终止，则有状态代理**必须**向该响应上下文的服务器事务发送最终响应。

有状态代理**必须**从响应上下文中收到并存储的响应里选出「最佳」最终响应。

如果上下文中没有最终响应，代理**必须**向服务器事务发送 `408 (Request Timeout)` 响应。

否则，代理**必须**从响应上下文中存储的响应里转发一个：若上下文中存在 6xx 类响应，则**必须**从 6xx 类中选择；若不存在 6xx 类响应，则**应当**从上下文中所存储的最低响应类别中选择；代理**可以**在该选定类别中任选一个响应；代理**应当**优先考虑那些提供有助于重新提交此请求的信息的响应，例如若选择 4xx 类，则优先考虑 401、407、415、420 与 484。

收到 `503 (Service Unavailable)` 响应的代理**不应**将其向上游转发，除非它能确定自己日后可能代理的任何其他请求也都会产生 503。换言之，转发 503 意味着代理知道自己无法服务任何请求，而不只是无法服务产生该 503 的那个请求中 Request-URI 对应的请求。如果唯一收到的响应是 503，代理**应当**生成一个 500 响应并向上游转发。

被转发的响应**必须**按「聚合授权头字段值」至「Record-Route」各步骤处理。

例如，若代理将请求转发至 4 个位置，并收到 503、407、501 与 404 响应，则可以选择转发 `407 (Proxy Authentication Required)` 响应。

1xx 与 2xx 响应可能参与对话的建立：当请求不含 To tag 时，UAC 利用响应中的 To tag 来区分针对建立对话请求的多个响应。如果请求中不含 To tag，代理**不得**在 1xx 或 2xx 响应的 To 头字段中插入 tag；代理**不得**修改 1xx 或 2xx 响应 To 头字段中的 tag。

由于代理不得在针对不含 To tag 请求的 1xx 响应 To 头字段中插入 tag，因此它无法自行发出非 100 的临时响应。但它可以把请求分支到与代理位于同一网元内的 UAS；该 UAS 可返回自己的临时响应，与请求发起者进入早期对话。该 UAS 不必是独立于代理的进程，也可以是在与代理相同代码空间内实现的虚拟 UAS。

3–6xx 响应是逐跳投递的：发出 3–6xx 响应时，该网元实际上扮演 UAS 角色，通常依据从下游网元收到的响应发出自己的响应。当简单转发针对不含 To tag 请求的 3–6xx 响应时，网元**应当**保留 To tag。

对于针对含 To tag 请求的任何被转发响应，代理**不得**修改其中的 To tag。

尽管代理在转发的 3–6xx 响应中替换 To tag 对上游网元并无差别，但保留原始 tag 有助于调试。

当代理聚合来自多个响应的信息时，从中任选一个 To tag 是任意的，而生成新的 To tag 可能更便于调试；例如合并 `401 (Unauthorized)` 与 `407 (Proxy Authentication Required)` 质询，或合并未加密、未认证的 3xx 响应中的 Contact 值时就会发生这种情况。

**7. 聚合授权头字段值**

如果所选响应为 `401 (Unauthorized)` 或 `407 (Proxy Authentication Required)`，代理**必须**从此响应上下文中迄今收到的所有其他 `401 (Unauthorized)` 与 `407 (Proxy Authentication Required)` 响应中收集任何 WWW-Authenticate 与 Proxy-Authenticate 头字段值，并在转发前未经修改地添加到此响应中。由此产生的 `401 (Unauthorized)` 或 `407 (Proxy Authentication Required)` 响应可能同时带有多个 WWW-Authenticate 与多个 Proxy-Authenticate 头字段值。

这是必要的，因为请求被转发到的任何或所有目标都可能要求凭据；客户端需要收到所有这些质询，并在重试请求时为每一个质询提供凭据。此行为的动机见 Section 26。

**8. Record-Route**

如果所选响应包含最初由本代理提供的 Record-Route 头字段值，代理**可以**选择在转发前改写该值，使本代理得以向下一上游与下游网元提供不同的自身 URI；代理可出于任何原因使用此机制，例如对多宿主主机很有用。

如果代理经 TLS 收到请求而通过非 TLS 连接发出，则**必须**将 Record-Route 头字段中的 URI 改写为 SIPS URI；如果代理经非 TLS 连接收到请求而通过 TLS 发出，则**必须**将 Record-Route 头字段中的 URI 改写为 SIP URI。

代理提供的新 URI **必须**满足请求中放入 Record-Route 头字段的 URI 所受的相同约束（见 Section 16.6 第 4 步），但有以下修改：

该 URI **不应**包含 `transport` 参数，除非代理确知处于后续请求路径上的下一上游（而非下游）网元支持该传输协议。

当代理决定修改响应中的 Record-Route 头字段时，其操作之一是定位自己先前插入的 Record-Route 值。如果请求发生了螺旋，且代理在螺旋的每次迭代中都插入了 Record-Route 值，则在响应中定位正确的值（必须是反方向上对应的迭代）较为棘手。上述规则建议希望改写 Record-Route 头字段值的代理插入足够有区分度的 URI，以便选中正确的一项进行改写。推荐的机制是：代理在 URI 的用户部分附加该代理实例的唯一标识符。

当响应到达时，代理修改其标识符与本代理实例匹配的第一个 Record-Route 值，改写结果为去掉 URI 用户部分所附加的这段数据。在下一次迭代中，相同算法（查找带该参数的最顶层 Record-Route 头字段值）将正确提取出该代理插入的下一个 Record-Route 头字段值。

并非对添加了 Record-Route 头字段值的请求的所有响应都会包含 Record-Route 头字段；若响应确实包含 Record-Route 头字段，则其中会包含代理添加的值。

**9. 转发响应**

完成「聚合授权头字段值」至「Record-Route」各步处理后，代理**可以**对所选响应执行任何特定功能的操作。代理**不得**添加、修改或删除消息体；除另有规定外，代理**不得**移除 Section 16.7 第 3 项所讨论的 Via 头字段值之外的任何头字段值；特别地，代理**不得**移除它在处理与该响应关联的请求时可能添加到下一个 Via 头字段值中的任何 `"received"` 参数。代理**必须**将响应交给与响应上下文关联的服务器事务，这将使响应发送至当前最顶层 Via 头字段值所指示的位置。如果服务器事务已不可用于完成发送，网元**必须**通过将响应发往服务器传输层以无状态方式转发。服务器事务可能报告发送响应失败或状态机超时信号；这些错误应酌情记录用于诊断，但协议不要求代理采取补救措施。

代理**必须**维护响应上下文，直至其所有关联事务均已终止，即便已转发最终响应也是如此。

**10. 生成 CANCEL**

如果转发的响应是最终响应，代理**必须**为此响应上下文关联的所有未决客户端事务生成 CANCEL 请求。当收到 6xx 响应时，代理**应当**也为此响应上下文关联的所有未决客户端事务生成 CANCEL 请求。未决客户端事务是指已收到临时响应但尚未收到最终响应（处于 proceeding 状态）且尚未为其生成关联 CANCEL 的事务。生成 CANCEL 请求见 Section 9.1。

转发最终响应时取消未决客户端事务的要求，并不能保证端点不会收到对 INVITE 的多个 `200 (OK)` 响应：在 CANCEL 请求得以发送和处理之前，多个分支上就可能已生成 `200 (OK)` 响应。此外，可以合理预期未来扩展可能覆盖这一发出 CANCEL 请求的要求。

## 16.8 处理定时器 C

如果定时器 C 触发，代理**必须**要么以任意选定的值重置定时器，要么终止该客户端事务。如果客户端事务已收到临时响应，代理**必须**生成与该事务匹配的 CANCEL 请求；如果客户端事务尚未收到临时响应，代理**必须**视该事务收到了 `408 (Request Timeout)` 响应。

允许代理重置定时器，使其能在定时器触发时根据当前状况（如利用率）动态延长事务生命周期。

## 16.9 传输错误处理

如果传输层在代理尝试转发请求时通知错误（见 Section 18.4），代理**必须**视被转发的请求收到了 `503 (Service Unavailable)` 响应。

如果代理在转发响应时收到错误通知，则丢弃该响应；代理**不应**因该通知而取消与此响应上下文关联的任何未决客户端事务。

- 若代理取消其未决客户端事务，则单个恶意或行为异常的客户端就能通过其 Via 头字段导致所有事务失败。

## 16.10 CANCEL 处理

有状态代理**可以**随时向自己生成的其他任何请求发出 CANCEL（但须按 Section 9.1 所述先收到该请求的临时响应）。当收到匹配的 CANCEL 请求时，代理**必须**取消与某响应上下文关联的所有未决客户端事务。

有状态代理**可以**依据 INVITE 的 Expires 头字段所指定时段的到期情况，为未决 INVITE 客户端事务生成 CANCEL 请求；但通常并无必要，因为相关端点会负责发出事务结束信令。

虽然 CANCEL 请求在有状态代理中由其自身的服务器事务处理，但不会为其创建新的响应上下文；相反，代理层在现有响应上下文中搜索处理该 CANCEL 所关联请求的服务器事务。若找到匹配的响应上下文，网元**必须**立即对 CANCEL 请求返回 `200 (OK)` 响应；此时网元按 Section 8.2 定义扮演用户代理服务端。此外，网元**必须**按 Section 16.7 第 10 步为该上下文中所有未决客户端事务生成 CANCEL 请求。

若未找到响应上下文，则网元对应用 CANCEL 的请求一无所知，**必须**以无状态方式转发该 CANCEL 请求（此前它可能已以无状态方式转发了关联请求）。

## 16.11 无状态代理

无状态运行时，代理只是简单的消息转发器。无状态运行时执行的大部分处理与有状态运行时相同，差异详述如下。

无状态代理没有事务概念，也没有用于描述有状态代理行为的响应上下文概念；相反，无状态代理直接从传输层取得消息（请求与响应均然，见 Section 18）。因此，无状态代理不会自行重传消息，但会转发收到的所有重传（它无法区分重传与原始消息）。此外，无状态处理请求时，网元**不得**自行生成 `100 (Trying)` 或任何其他临时响应。

无状态代理**必须**按 Section 16.3 验证请求，并**必须**遵循 Sections 16.4 至 16.5 所述的请求处理步骤，但有以下例外：

- 无状态代理**必须**从目标集中选择有且仅有一个目标，且该选择**必须**只依赖消息中的字段与服务器的时不变属性；特别地，重传的请求每次处理时**必须**转发至同一目的地。此外，CANCEL 与未经 Route 的 ACK 请求**必须**与其关联的 INVITE 作出相同的选择。

无状态代理**必须**遵循 Section 16.6 所述的请求处理步骤，但有以下例外：

- 跨时空唯一的 branch ID 要求同样适用于无状态代理。但无状态代理不能像 Section 16.6 第 8 项所述那样简单地使用随机数生成器计算 branch ID 的第一部分，因为请求的重传需要具有相同的值，而无状态代理无法区分重传与原始请求。因此，使 branch 参数具有唯一性的那一部分，在每次转发重传请求时**必须**相同。于是，对无状态代理而言，branch 参数**必须**作为在重传中保持不变的消息参数的组合函数来计算。

  无状态代理**可以**使用任何技术来保证其 branch ID 在各事务间唯一，但**推荐**以下规程：代理检查收到请求最顶层 Via 头字段中的 branch ID；若它以 magic cookie 开头，则出站请求 branch ID 的第一部分计算为该收到 branch ID 的哈希；否则第一部分计算为最顶层 Via、To 头字段中的 tag、From 头字段中的 tag、Call-ID 头字段、CSeq 编号（不含方法）以及收到请求的 Request-URI 的哈希。在两个不同事务之间，这些字段中至少有一个会发生变化。

- Section 16.6 规定的所有其他消息转换，对重传请求**必须**产生相同的转换结果；特别地，若代理插入 Record-Route 值或向 Route 头字段推送 URI，则**必须**在请求重传中放入相同的值。与 Via branch 参数一样，这意味着这些转换**必须**基于时不变配置或请求中重传不变的属性。
- 无状态代理按 Section 16.6 第 10 项对有状态代理所述确定请求转发目标，请求直接发往传输层而非经过客户端事务。

  由于无状态代理必须将重传请求转发至同一目的地，并为每次重传添加相同的 branch 参数，它只能使用消息自身的信息与时不变配置数据完成这些计算。如果配置状态不是时不变的（例如路由表被更新），则可能受变更影响的任何请求，在变更前后等于事务超时窗口的一段时间内不得以无状态方式转发；在该时间段内处理受影响请求的方法由实现决定，常见方案是以事务有状态方式转发。

无状态代理**不得**对 CANCEL 请求执行特殊处理，它们与任何其他请求一样按上述规则处理；特别地，无状态代理对 CANCEL 请求应用与其他任何请求相同的 Route 头字段处理。

Section 16.7 所述的响应处理不适用于无状态运行的代理。当响应到达无状态代理时，代理**必须**检查第一个（最顶层）Via 头字段值中的 `sent-by` 值：若该地址与本代理匹配（等于本代理此前插入先前请求的值），代理**必须**从响应中移除该头字段值，并将结果转发至下一个 Via 头字段值所指示的位置；代理**不得**添加、修改或删除消息体，除另有规定外也**不得**移除任何其他头字段值。若地址与本代理不匹配，则**必须**静默丢弃该消息。

## 16.12 代理路由处理小结

在没有相反本地策略的情况下，代理对含 Route 头字段请求的处理可概括为以下步骤：

1. 代理检查 Request-URI：若它指示本代理拥有的资源，代理将用运行位置服务的结果替换它；否则不更改 Request-URI。
2. 代理检查最顶层 Route 头字段值中的 URI：若它指示本代理，代理将其从 Route 头字段中移除（该路由节点已到达）。
3. 代理将请求转发至最顶层 Route 头字段值或（无 Route 头字段时）Request-URI 中 URI 所指示的资源；代理通过对该 URI 应用 `[4]` 中的规程确定转发所用的地址、端口与传输协议。

如果请求路径上未遇到严格路由网元，则 Request-URI 始终指示请求的目标。

### 16.12.1 示例

#### 16.12.1.1 基本 SIP 梯形

该场景为基本 SIP 梯形：`U1 -> P1 -> P2 -> U2`，两台代理均执行记录路由。流程如下。

U1 发送：

```text
      INVITE sip:callee@domain.com SIP/2.0
      Contact: sip:caller@u1.example.com
```

至 P1。P1 是出站代理，不负责 `domain.com`，因此通过 DNS 查找并将请求发往该处，同时添加 Record-Route 头字段值：

```text
      INVITE sip:callee@domain.com SIP/2.0
      Contact: sip:caller@u1.example.com
      Record-Route: <sip:p1.example.com;lr>
```

P2 收到此请求。它负责 `domain.com`，因此运行位置服务并改写 Request-URI，同时添加一个 Record-Route 头字段值。由于没有 Route 头字段，它解析新 Request-URI 以确定请求发送位置：

```text
      INVITE sip:callee@u2.domain.com SIP/2.0
      Contact: sip:caller@u1.example.com
      Record-Route: <sip:p2.domain.com;lr>
      Record-Route: <sip:p1.example.com;lr>
```

`u2.domain.com` 处的被叫方收到后以 `200 OK` 响应：

```text
      SIP/2.0 200 OK
      Contact: sip:callee@u2.domain.com
      Record-Route: <sip:p2.domain.com;lr>
      Record-Route: <sip:p1.example.com;lr>
```

`u2` 处的被叫方还将其对话状态的远端目标 URI 设为 `sip:caller@u1.example.com`，路由集设为：

```text
      (<sip:p2.domain.com;lr>,<sip:p1.example.com;lr>)
```

该响应按常规经 P2、P1 转发至 U1。现在 U1 将其对话状态的远端目标 URI 设为 `sip:callee@u2.domain.com`，路由集设为：

```text
      (<sip:p1.example.com;lr>,<sip:p2.domain.com;lr>)
```

由于路由集所有元素均含 `lr` 参数，U1 构造如下 BYE 请求：

```text
      BYE sip:callee@u2.domain.com SIP/2.0
      Route: <sip:p1.example.com;lr>,<sip:p2.domain.com;lr>
```

与任何其他网元（包括代理）一样，它使用 DNS 解析最顶层 Route 头字段值中的 URI 以确定发送位置，于是请求发往 P1。P1 发现自己不负责 Request-URI 所指示的资源，故不修改它；但看到自己是 Route 头字段的第一个值，于是移除该值并将请求转发至 P2：

```text
      BYE sip:callee@u2.domain.com SIP/2.0
      Route: <sip:p2.domain.com;lr>
```

P2 也发现自己不负责 Request-URI 所指示的资源（它负责 `domain.com`，而非 `u2.domain.com`），故不修改它；但看到自己位于第一个 Route 头字段值中，于是移除该值，并依据对 Request-URI 的 DNS 查找将以下内容转发至 `u2.domain.com`：

```text
      BYE sip:callee@u2.domain.com SIP/2.0
```

#### 16.12.1.2 穿过严格路由代理

该场景中，对话跨越四台代理建立，每台代理都添加 Record-Route 头字段值；第三台代理实现 RFC 2543 及许多工作草案中规定的严格路由规程。

`U1->P1->P2->P3->P4->U2`

到达 U2 的 INVITE 包含：

```text
      INVITE sip:callee@u2.domain.com SIP/2.0
      Contact: sip:caller@u1.example.com
      Record-Route: <sip:p4.domain.com;lr>
```
```text

      Record-Route: <sip:p3.middle.com>
      Record-Route: <sip:p2.example.com;lr>
      Record-Route: <sip:p1.example.com;lr>
```

U2 以 `200 OK` 响应。随后 U2 依据第一个 Route 头字段值向 P4 发送如下 BYE 请求：

```text
      BYE sip:caller@u1.example.com SIP/2.0
      Route: <sip:p4.domain.com;lr>
      Route: <sip:p3.middle.com>
      Route: <sip:p2.example.com;lr>
      Route: <sip:p1.example.com;lr>
```

P4 不负责 Request-URI 所指示的资源，因此不改动它；它看到自己是第一个 Route 头字段值中的网元，于是移除该值。随后它准备依据现在成为第一个 Route 头字段值的 `sip:p3.middle.com` 发送请求，但注意到该 URI 不含 `lr` 参数，因此在发送前将请求重新格式化为：

```text
      BYE sip:p3.middle.com SIP/2.0
      Route: <sip:p2.example.com;lr>
      Route: <sip:p1.example.com;lr>
      Route: <sip:caller@u1.example.com>
```

P3 是严格路由器，因此将以下内容转发至 P2：

```text
      BYE sip:p2.example.com;lr SIP/2.0
      Route: <sip:p1.example.com;lr>
      Route: <sip:caller@u1.example.com>
```

P2 看到 Request-URI 是自己曾放入 Record-Route 头字段的值，因此在进一步处理前将请求改写为：

```text
      BYE sip:caller@u1.example.com SIP/2.0
      Route: <sip:p1.example.com;lr>
```

P2 不负责 `u1.example.com`，因此依据 Route 头字段值的解析结果将请求发往 P1。

P1 在最顶层 Route 头字段值中看到自己，于是移除该值，得到：

```text
      BYE sip:caller@u1.example.com SIP/2.0
```

由于 P1 不负责 `u1.example.com` 且已无 Route 头字段，P1 将依据 Request-URI 把请求转发至 `u1.example.com`。

#### 16.12.1.3 改写 Record-Route 头字段值

该场景中，U1 与 U2 位于不同的私有命名空间，通过充当两个命名空间之间网关的代理 P1 进入对话。

`U1->P1->U2`

U1 发送：

```text
      INVITE sip:callee@gateway.leftprivatespace.com SIP/2.0
      Contact: <sip:caller@u1.leftprivatespace.com>
```

P1 使用其位置服务，向 U2 发送：

```text
      INVITE sip:callee@rightprivatespace.com SIP/2.0
      Contact: <sip:caller@u1.leftprivatespace.com>
      Record-Route: <sip:gateway.rightprivatespace.com;lr>
```

U2 将如下 `200 (OK)` 回送给 P1：

```text
      SIP/2.0 200 OK
      Contact: <sip:callee@u2.rightprivatespace.com>
      Record-Route: <sip:gateway.rightprivatespace.com;lr>
```

P1 改写其 Record-Route 头字段参数，提供一个对 U1 有用的值，并向 U1 发送：

```text
      SIP/2.0 200 OK
      Contact: <sip:callee@u2.rightprivatespace.com>
      Record-Route: <sip:gateway.leftprivatespace.com;lr>
```

随后 U1 向 P1 发送如下 BYE 请求：

```text
      BYE sip:callee@u2.rightprivatespace.com SIP/2.0
      Route: <sip:gateway.leftprivatespace.com;lr>
```

P1 将其转发至 U2：

```text
      BYE sip:callee@u2.rightprivatespace.com SIP/2.0
```

# 17 事务

SIP 是一种事务型协议：组件之间的交互通过一系列独立的消息交换进行。具体而言，一个 SIP 事务由单条请求及对该请求的所有响应组成，其中包括零个或多个临时响应与一个或多个最终响应。当请求为 INVITE 时（称为 INVITE 事务），仅当最终响应不是 2xx 响应时，事务才还包含 ACK；若响应为 2xx，则 ACK 不视为该事务的一部分。

- 这种分离根源在于：必须将所有对 INVITE 的 `200 (OK)` 响应投递到 UAC。为将它们全部投递至 UAC，由 UAS 单独负责重传它们（见 Section 13.3.1.4），由 UAC 单独负责以 ACK 确认它们（见 Section 13.2.2.4）。由于该 ACK 仅由 UAC 重传，实际上被视为独立事务。

事务有客户端侧与服务器侧：客户端侧称为客户端事务，服务器侧称为服务器事务。客户端事务发送请求，服务器事务发送响应。客户端与服务器事务是嵌入于任意数量网元中的逻辑功能，具体存在于用户代理与有状态代理服务器中。以 Section 4 的示例为例：UAC 执行客户端事务，其出站代理执行服务器事务；出站代理同时执行一个客户端事务，将请求发往入站代理中的服务器事务；入站代理又执行一个客户端事务，将请求发往 UAS 中的服务器事务。如图 4 所示。

```text
   +---------+        +---------+        +---------+        +---------+
   |      +-+|Request |+-+   +-+|Request |+-+   +-+|Request |+-+      |
   |      |C||------->||S|   |C||------->||S|   |C||------->||S|      |
   |      |l||        ||e|   |l||        ||e|   |l||        ||e|      |
   |      |i||        ||r|   |i||        ||r|   |i||        ||r|      |
   |      |e||        ||v|   |e||        ||v|   |e||        ||v|      |
   |      |n||        ||e|   |n||        ||e|   |n||        ||e|      |
   |      |t||        ||r|   |t||        ||r|   |t||        ||r|      |
   |      | ||        || |   | ||        || |   | ||        || |      |
   |      |T||        ||T|   |T||        ||T|   |T||        ||T|      |
   |      |r||        ||r|   |r||        ||r|   |r||        ||r|      |
   |      |a||        ||a|   |a||        ||a|   |a||        ||a|      |
   |      |n||        ||n|   |n||        ||n|   |n||        ||n|      |
   |      |s||Response||s|   |s||Response||s|   |s||Response||s|      |
   |      +-+|<-------|+-+   +-+|<-------|+-+   +-+|<-------|+-+      |
   +---------+        +---------+        +---------+        +---------+
      UAC               Outbound           Inbound              UAS
                        Proxy               Proxy
```

```text
                  Figure 4: Transaction relationships
```

无状态代理不包含客户端或服务器事务；事务存在于一侧的 UA 或有状态代理与另一侧的 UA 或有状态代理之间。就 SIP 事务而言，无状态代理实质上是透明的。客户端事务的目的是从嵌入它的网元（称为「事务用户」或 TU，可以是 UA 或有状态代理）接收请求，并将请求可靠地投递至服务器事务。

客户端事务还负责接收响应并将其交付给 TU，过滤掉任何响应重传或被禁止的响应（例如对 ACK 的响应）。此外，在 INVITE 请求的情形下，客户端事务负责为任何「接受 2xx 响应」的最终响应生成 ACK 请求（原文如此）。

> 译者注：原文此处措辞存在歧义；结合 Section 17.1.1、Section 13.2.2.4 与 Section 17.1.1.3 的规范性描述，客户端事务生成的是针对 300–699 最终响应的 ACK，而针对 2xx 响应的 ACK 由 UAC 核心生成。

类似地，服务器事务的目的是从传输层接收请求并交付给 TU，过滤来自网络的任何请求重传；服务器事务接受来自 TU 的响应并交给传输层通过网络发送；在 INVITE 事务中，它对除 2xx 之外的任何最终响应吸收对应的 ACK 请求。

2xx 响应及其 ACK 受到特殊处理：该响应仅由 UAS 重传，其 ACK 仅由 UAC 生成。这种端到端处理是必要的，使主叫方能够知晓接受呼叫的全部用户集合。由于这种特殊处理，2xx 响应的重传由 UA 核心而非事务层负责；同样，对 2xx 的 ACK 生成也由 UA 核心负责；路径上的每个代理仅转发每条对 INVITE 的 2xx 响应及其对应 ACK。

## 17.1 客户端事务

客户端事务通过维护状态机提供其功能。

TU 通过简单接口与客户端事务通信：当 TU 希望发起新事务时，创建客户端事务并传入待发送的 SIP 请求以及发送目标的 IP 地址、端口与传输协议；客户端事务开始执行其状态机；有效响应从客户端事务向上传送给 TU。

根据 TU 传入请求的方法，客户端事务状态机有两种类型：一种处理 INVITE 请求的客户端事务，称为 INVITE 客户端事务；另一种处理除 INVITE 与 ACK 之外所有请求的客户端事务，称为非 INVITE 客户端事务。ACK 没有客户端事务：若 TU 希望发送 ACK，直接将其传给传输层发送。

INVITE 事务因持续时间较长而有别于其他方法的事务：通常响应 INVITE 需要人工输入，预期较长的响应延迟适合三次握手；而其他方法的请求预期快速完成，由于非 INVITE 事务依赖两次握手，TU **应当**立即响应非 INVITE 请求。

### 17.1.1 INVITE 客户端事务

#### 17.1.1.1 INVITE 事务概览

INVITE 事务由三次握手组成：客户端事务发送 INVITE，服务器事务发送响应，客户端事务发送 ACK。对于不可靠传输（如 UDP），客户端事务以 T1 秒开始、每次重传后加倍的间隔重传请求；T1 为往返时间（RTT）估计值，默认 500 ms。此处描述的几乎所有事务定时器都随 T1 缩放，改变 T1 即调整它们的值；可靠传输上不重传请求。收到 1xx 响应后，一切重传即停止，客户端等待后续响应；服务器事务可发送更多 1xx 响应，这些响应不由服务器事务可靠传输。最终服务器事务决定发送最终响应：对不可靠传输，该响应周期性重传；对可靠传输，只发送一次。客户端事务每收到一个最终响应就发送一个 ACK，其目的是抑制该响应的重传。

#### 17.1.1.2 形式化描述

INVITE 客户端事务的状态机如图 5 所示。当 TU 以 INVITE 请求发起新客户端事务时，**必须**进入初始状态「Calling（呼叫中）」。客户端事务**必须**将请求传给传输层发送（见 Section 18）。若使用不可靠传输，客户端事务**必须**启动定时器 A，值为 T1；若使用可靠传输，客户端事务**不应**启动定时器 A（定时器 A 控制请求重传）。对任何传输，客户端事务**必须**启动定时器 B，值为 `64*T1` 秒（定时器 B 控制事务超时）。

定时器 A 触发时，客户端事务**必须**通过将请求传给传输层来重传请求，并**必须**以 `2*T1` 的值重置定时器。在事务层上下文中，「重传」的形式化定义是：取出此前发给传输层的消息，再次传给传输层。

`2*T1` 秒后定时器 A 再次触发时，请求**必须**再次重传（假定客户端事务仍处于此状态）；该过程**必须**持续，使请求重传间隔在每次发送后加倍；这些重传**应当**仅在客户端事务处于「Calling」状态时进行。

T1 默认值为 500 ms，是客户端与服务器事务之间 RTT 的估计值。网元**可以**（但不**推荐**）在不允许通用互联网连接的封闭私有网络中使用更小的 T1 值；T1 **可以**取更大值，若事先已知 RTT 较大（例如高延迟接入链路）则**推荐**如此。无论 T1 取何值，**必须**使用本节所述的重传指数退避。

若定时器 B 触发时客户端事务仍处于「Calling」状态，客户端事务**应当**通知 TU 已发生超时；客户端事务**不得**生成 ACK。`64*T1` 等于不可靠传输下发送七个请求所需的时间。

若客户端事务在「Calling」状态收到临时响应，则转换到「Proceeding（进行中）」状态；在「Proceeding」状态，客户端事务**不应**再重传请求；此外，该临时响应**必须**传给 TU；在「Proceeding」状态下收到的任何后续临时响应也**必须**向上传送给 TU。

处于「Calling」或「Proceeding」状态时，收到状态码 300–699 的响应**必须**使客户端事务转换到「Completed（已完成）」状态；客户端事务**必须**将收到的响应向上传送给 TU，并**必须**生成 ACK 请求（即使传输可靠；从响应构造 ACK 的准则见 Section 17.1.1.3），随后将 ACK 传给传输层发送；ACK **必须**发往原始请求所发送的同一地址、端口与传输。客户端事务进入「Completed」状态时**应当**启动定时器 D：对不可靠传输值至少为 32 秒，对可靠传输值为 0 秒。定时器 D 反映使用不可靠传输时服务器事务可停留在「Completed」状态的时间，等于 INVITE 服务器事务中的定时器 H（默认 `64*T1`）；但客户端事务不知道服务器事务所用的 T1 值，因此使用绝对下限 32 秒，而不基于 T1 设定定时器 D。

在「Completed」状态收到的任何最终响应重传，**必须**使 ACK 再次传给传输层以重传，但新收到的响应**不得**向上传送给 TU。响应重传定义为按 Section 17.1.3 规则匹配同一客户端事务的任何响应。

```text
                               |INVITE from TU
             Timer A fires     |INVITE sent
             Reset A,          V                      Timer B fires
             INVITE sent +-----------+                or Transport Err.
               +---------|           |---------------+inform TU
               |         |  Calling  |               |
               +-------->|           |-------------->|
                         +-----------+ 2xx           |
                            |  |       2xx to TU     |
                            |  |1xx                  |
    300-699 +---------------+  |1xx to TU            |
   ACK sent |                  |                     |
resp. to TU |  1xx             V                     |
            |  1xx to TU  -----------+               |
            |  +---------|           |               |
            |  |         |Proceeding |-------------->|
            |  +-------->|           | 2xx           |
            |            +-----------+ 2xx to TU     |
            |       300-699    |                     |
            |       ACK sent,  |                     |
            |       resp. to TU|                     |
            |                  |                     |      NOTE:
            |  300-699         V                     |
            |  ACK sent  +-----------+Transport Err. |  transitions
            |  +---------|           |Inform TU      |  labeled with
            |  |         | Completed |-------------->|  the event
            |  +-------->|           |               |  over the action
            |            +-----------+               |  to take
            |              ^   |                     |
            |              |   | Timer D fires       |
            +--------------+   | -                   |
                               |                     |
                               V                     |
                         +-----------+               |
                         |           |               |
                         | Terminated|<--------------+
                         |           |
                         +-----------+

                 Figure 5: INVITE client transaction
```

若定时器 D 在客户端事务处于「Completed」状态时触发，客户端事务**必须**迁移至 terminated 状态。

处于「Calling」或「Proceeding」状态时，收到 2xx 响应**必须**使客户端事务进入「Terminated」状态，且该响应**必须**向上传送给 TU。该响应的处理取决于 TU 是代理核心还是 UAC 核心：UAC 核心负责为此响应生成 ACK，而代理核心始终将 `200 (OK)` 向上游转发。代理与 UAC 对 `200 (OK)` 处理方式的差异，正是其不在事务层处理的原因。

客户端事务一进入「Terminated」状态**必须**被销毁；这实际上为保证正确运行所必需，原因是：对 INVITE 的 2xx 响应受到区别对待——每条都由代理转发，且 UAC 中的 ACK 处理也不同；因此每条 2xx 都需要传给代理核心（以便转发）与 UAC 核心（以便确认），而不进行事务层处理。每当传输层收到响应时，若传输层按 Section 17.1.3 的规则找不到匹配的客户端事务，便将响应直接传给核心；由于首个 2xx 即销毁了匹配的客户端事务，后续 2xx 将找不到匹配，从而直接传给核心。

#### 17.1.1.3 ACK 请求的构造

本节规定客户端事务内发送的 ACK 请求的构造；为 2xx 生成 ACK 的 UAC 核心**必须**遵循 Section 13 所述的规则。

客户端事务构造的 ACK 请求**必须**包含与客户端事务传给传输层的请求（下称「原始请求」）中 Call-ID、From 与 Request-URI 相同的值；ACK 中的 To 头字段**必须**等于被确认响应中的 To 头字段，因此通常会因增加 `tag` 参数而不同于原始请求中的 To 头字段；ACK **必须**包含单个 Via 头字段，且**必须**等于原始请求的最顶层 Via 头字段；ACK 中的 CSeq 头字段**必须**包含与原始请求相同的序列号值，但方法参数**必须**为 `"ACK"`。

如果被确认响应的 INVITE 请求含有 Route 头字段，这些头字段**必须**出现在 ACK 中，以确保 ACK 能够正确穿过任何下游无状态代理。

尽管任何请求**可以**包含消息体，但 ACK 中的消息体较为特殊，因为若不理解消息体也不能拒绝该请求。因此**不推荐**在非 2xx 的 ACK 中放置消息体；若放置，则消息体类型限于 INVITE 中出现过的类型（前提是对 INVITE 的响应不是 415）；若为 415，则 ACK 中的消息体**可以**是 415 响应 Accept 头字段中列出的任何类型。

例如，考虑如下请求：

```text
   INVITE sip:bob@biloxi.com SIP/2.0
   Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKkjshdyff
   To: Bob <sip:bob@biloxi.com>
   From: Alice <sip:alice@atlanta.com>;tag=88sja8x
   Max-Forwards: 70
   Call-ID: 987asjd97y7atg
   CSeq: 986759 INVITE
```

针对该请求的非 2xx 最终响应的 ACK 请求如下：

```text
   ACK sip:bob@biloxi.com SIP/2.0
   Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKkjshdyff
   To: Bob <sip:bob@biloxi.com>;tag=99sa0xk
   From: Alice <sip:alice@atlanta.com>;tag=88sja8x
   Max-Forwards: 70
   Call-ID: 987asjd97y7atg
   CSeq: 986759 ACK
```

### 17.1.2 非 INVITE 客户端事务

#### 17.1.2.1 非 INVITE 事务概览

非 INVITE 事务不使用 ACK，是简单的请求-响应交互。对不可靠传输，请求以 T1 开始、每次加倍直至达到 T2 的间隔重传；若收到临时响应，不可靠传输下的重传仍继续，但间隔为 T2。服务器事务仅在收到请求重传时才重传它最后发送的响应（可以是临时或最终响应）；这正是请求重传在收到临时响应后仍需继续的原因——以确保最终响应的可靠投递。

与 INVITE 事务不同，非 INVITE 事务对 2xx 响应没有特殊处理，结果是送达 UAC 的对非 INVITE 请求的 2xx 响应只会有一个。

#### 17.1.2.2 形式化描述

非 INVITE 客户端事务的状态机如图 6 所示，与 INVITE 的状态机非常相似。

TU 以请求发起新客户端事务时进入「Trying（尝试中）」状态。进入此状态时，客户端事务**应当**设置定时器 F 在 `64*T1` 秒后触发；请求**必须**传给传输层发送。若使用不可靠传输，客户端事务**必须**设置定时器 E 在 T1 秒后触发；若定时器 E 在此状态下触发，则重置定时器，值为 `MIN(2*T1, T2)`；再次触发时重置为 `MIN(4*T1, T2)`；如此持续，使重传间隔指数增长并以 T2 为上限。T2 默认值为 4 秒，表示非 INVITE 服务器事务在不立即响应时处理请求所需的时间；按 T1 与 T2 的默认值，重传间隔为 500 ms、1 s、2 s、4 s、4 s、4 s 等。

若定时器 F 在客户端事务仍处于「Trying」状态时触发，客户端事务**应当**通知 TU 超时，随后**应当**进入「Terminated」状态。若在「Trying」状态收到临时响应，该响应**必须**传给 TU，随后客户端事务**应当**移至「Proceeding」状态。若在「Trying」状态收到最终响应（状态码 200–699），该响应**必须**传给 TU，客户端事务**必须**转换到「Completed」状态。

若定时器 E 在「Proceeding」状态触发，请求**必须**传给传输层重传，且定时器 E **必须**重置为 T2 秒。若定时器 F 在「Proceeding」状态触发，**必须**通知 TU 超时，客户端事务**必须**转换至 terminated 状态。若在「Proceeding」状态收到最终响应（状态码 200–699），该响应**必须**传给 TU，客户端事务**必须**转换到「Completed」状态。

客户端事务进入「Completed」状态后，**必须**对不可靠传输设置定时器 K 在 T4 秒后触发，对可靠传输设为 0 秒。「Completed」状态用于缓冲可能收到的额外响应重传（这也是客户端事务仅在不可靠传输下停留于此状态的原因）；T4 表示网络清除客户端与服务器事务之间消息所需的时间，默认值为 5 秒。按 Section 17.1.3 的规则匹配同一事务的响应即为重传。若定时器 K 在此状态触发，客户端事务**必须**转换至「Terminated」状态。

事务一旦进入 terminated 状态，**必须**立即销毁。

### 17.1.3 响应与客户端事务的匹配

客户端侧的传输层收到响应时，必须确定由哪个客户端事务处理该响应，以便执行 Sections 17.1.1 与 17.1.2 的处理。最顶层 Via 头字段中的 `branch` 参数用于此目的。响应在以下两个条件同时满足时匹配客户端事务：

1. 响应最顶层 Via 头字段中的 `branch` 参数值与创建该事务的请求最顶层 Via 头字段中的 `branch` 参数值相同；
2. CSeq 头字段中的方法参数与创建该事务的请求的方法一致。之所以需要方法，是因为 CANCEL 请求虽与相应请求共享相同的 `branch` 参数值，却构成不同的事务。

若请求通过组播发送，可能从不同服务器产生多个响应，这些响应最顶层 Via 中的 `branch` 参数相同但 To tag 不同；按上述规则收到的第一个响应将被采用，其余视为重传。这并非错误：组播 SIP 仅提供基本的「单跳发现式」服务，限于处理单个响应，详见 Section 18.1.1。

### 17.1.4 传输错误处理

```text
                                   |Request from TU
                                   |send request
               Timer E             V
               send request  +-----------+
                   +---------|           |-------------------+
                   |         |  Trying   |  Timer F          |
                   +-------->|           |  or Transport Err.|
                             +-----------+  inform TU        |
                200-699         |  |                         |
                resp. to TU     |  |1xx                      |
                +---------------+  |resp. to TU              |
                |                  |                         |
                |   Timer E        V       Timer F           |
                |   send req +-----------+ or Transport Err. |
                |  +---------|           | inform TU         |
                |  |         |Proceeding |------------------>|
                |  +-------->|           |-----+             |
                |            +-----------+     |1xx          |
                |              |      ^        |resp to TU   |
                | 200-699      |      +--------+             |
                | resp. to TU  |                             |
                |              |                             |
                |              V                             |
                |            +-----------+                   |
                |            |           |                   |
                |            | Completed |                   |
                |            |           |                   |
                |            +-----------+                   |
                |              ^   |                         |
                |              |   | Timer K                 |
                +--------------+   | -                       |
                                   |                         |
                                   V                         |
             NOTE:           +-----------+                   |
                             |           |                   |
         transitions         | Terminated|<------------------+
         labeled with        |           |
         the event           +-----------+
         over the action
         to take

                 Figure 6: non-INVITE client transaction
```

当客户端事务将请求传给传输层发送时，若传输层指示失败，则遵循以下规程。

客户端事务**应当**通知 TU 已发生传输失败，并**应当**直接转换至「Terminated」状态；TU 将处理 `[4]` 所述的故障切换机制。

## 17.2 服务器事务

服务器事务负责将请求交付给 TU 以及可靠地传输响应，通过状态机实现。当收到请求且需要对该请求进行事务处理时（并非总是如此），由核心创建服务器事务。

与客户端事务一样，状态机取决于收到的请求是否为 INVITE 请求。

### 17.2.1 INVITE 服务器事务

INVITE 服务器事务的状态图如图 7 所示。

为请求构造服务器事务时，进入「Proceeding」状态。服务器事务**必须**生成 `100 (Trying)` 响应，除非它知道 TU 将在 200 ms 内生成临时或最终响应，此时**可以**生成 `100 (Trying)` 响应。该临时响应对于迅速抑制请求重传、避免网络拥塞是必要的。`100 (Trying)` 响应按 Section 8.2.6 的规程构造，但有一点区别：当请求中不含 To tag 时，在响应 To 头字段中插入 tag 的要求从 MAY 降级为 SHOULD NOT。请求**必须**传给 TU。

TU 可向服务器事务传递任意数量的临时响应。只要服务器事务处于「Proceeding」状态，其中每一个**必须**传给传输层发送；事务层不保证它们可靠传输（不重传它们），也不会引起服务器事务状态变化。若在「Proceeding」状态收到请求重传，则**必须**将从 TU 收到的最近一个临时响应传给传输层重传。按 Section 17.2.3 的规则匹配同一服务器事务的请求即为重传。

如果在「Proceeding」状态下 TU 向服务器事务传递 2xx 响应，服务器事务**必须**将该响应传给传输层发送；它不由服务器事务重传，2xx 响应的重传由 TU 负责；随后服务器事务**必须**转换至「Terminated」状态。

在「Proceeding」状态下，若 TU 向服务器事务传递状态码 300–699 的响应，则该响应**必须**传给传输层发送，状态机**必须**进入「Completed」状态；对不可靠传输设置定时器 G 在 T1 秒后触发，对可靠传输不设置定时器 G。

- 与 RFC 2543 相比这是一项变更：RFC 2543 中即使使用可靠传输也总是重传响应。

进入「Completed」状态时，对所有传输**必须**设置定时器 H 在 `64*T1` 秒后触发。定时器 H 决定服务器事务何时放弃重传响应，其值选为等于定时器 B（客户端事务持续重试发送请求的时间）。若定时器 G 触发，则将响应再次传给传输层重传，并将定时器 G 设为 `MIN(2*T1, T2)` 秒后触发；此后每当定时器 G 触发，便将响应再次传给传输层，并将定时器 G 重置为加倍的值，除非该值超过 T2，此时重置为 T2；这与非 INVITE 客户端事务「Trying」状态下请求重传行为相同。此外，在「Completed」状态下收到请求重传时，服务器**应当**将响应传给传输层重传。

如果服务器事务在「Completed」状态收到 ACK，**必须**转换至「Confirmed」状态；由于该状态忽略定时器 G，任何响应重传都将停止。

如果定时器 H 在「Completed」状态触发，意味着从未收到 ACK；此时服务器事务**必须**转换至「Terminated」状态，并**必须**向 TU 指示发生了事务失败。

```text
                               |INVITE
                               |pass INV to TU
            INVITE             V send 100 if TU won't in 200ms
            send response+-----------+
                +--------|           |--------+101-199 from TU
                |        | Proceeding|        |send response
                +------->|           |<-------+
                         |           |          Transport Err.
                         |           |          Inform TU
                         |           |--------------->+
                         +-----------+                |
            300-699 from TU |     |2xx from TU        |
            send response   |     |send response      |
                            |     +------------------>+
                            |                         |
            INVITE          V          Timer G fires  |
            send response+-----------+ send response  |
                +--------|           |--------+       |
                |        | Completed |        |       |
                +------->|           |<-------+       |
                         +-----------+                |
                            |     |                   |
                        ACK |     |                   |
                        -   |     +------------------>+
                            |        Timer H fires    |
                            V        or Transport Err.|
                         +-----------+  Inform TU     |
                         |           |                |
                         | Confirmed |                |
                         |           |                |
                         +-----------+                |
                               |                      |
                               |Timer I fires         |
                               |-                     |
                               |                      |
                               V                      |
                         +-----------+                |
                         |           |                |
                         | Terminated|<---------------+
                         |           |
                         +-----------+
```

```text
              Figure 7: INVITE server transaction
```

「Confirmed」状态的目的是吸收由最终响应重传触发的任何额外 ACK 消息。进入此状态时，对不可靠传输设置定时器 I 在 T4 秒后触发，对可靠传输设为 0 秒；一旦定时器 I 触发，服务器**必须**转换至「Terminated」状态。

事务一旦进入「Terminated」状态，**必须**立即销毁；与客户端事务一样，这是确保对 INVITE 的 2xx 响应可靠性的需要。

### 17.2.2 非 INVITE 服务器事务

非 INVITE 服务器事务的状态机如图 8 所示。

状态机初始化为「Trying」状态，初始化时传入除 INVITE 或 ACK 之外的请求，该请求向上传送给 TU。一旦进入「Trying」状态，任何进一步请求重传均被丢弃；按 Section 17.2.3 的规则匹配同一服务器事务的请求即为重传。

在「Trying」状态下，若 TU 向服务器事务传递临时响应，服务器事务**必须**进入「Proceeding」状态，该响应**必须**传给传输层发送；在「Proceeding」状态下从 TU 收到的任何后续临时响应也**必须**传给传输层发送；若在「Proceeding」状态收到请求重传，则**必须**将最近发送的临时响应传给传输层重传；若 TU 在「Proceeding」状态下向服务器传递最终响应（状态码 200–699），事务**必须**进入「Completed」状态，该响应**必须**传给传输层发送。

服务器事务进入「Completed」状态时，**必须**对不可靠传输设置定时器 J 在 `64*T1` 秒后触发，对可靠传输设为 0 秒；在「Completed」状态下，每当收到请求重传，服务器事务**必须**将最终响应传给传输层重传；在「Completed」状态下，TU 传给服务器事务的任何其他最终响应**必须**丢弃。服务器事务保持此状态直至定时器 J 触发，届时**必须**转换至「Terminated」状态。

服务器事务一进入「Terminated」状态**必须**立即销毁。

### 17.2.3 请求与服务器事务的匹配

服务器从网络收到请求时，必须将其与现有事务匹配，方式如下。

检查请求最顶层 Via 头字段中的 `branch` 参数：若存在且以 magic cookie `"z9hG4bK"` 开头，则该请求由符合本规范的客户端事务生成，因此该 `branch` 参数在该客户端发出的所有事务中唯一。满足以下条件时请求匹配某事务：

1. 请求中的 `branch` 参数等于创建该事务的请求最顶层 Via 头字段中的 `branch` 参数；且
2. 请求最顶层 Via 中的 `sent-by` 值等于创建该事务的请求中的对应值；且
3. 请求的方法与创建该事务的方法一致，但 ACK 例外：此时创建该事务的请求方法为 INVITE。

该匹配规则同样适用于 INVITE 与非 INVITE 事务。

- `sent-by` 值参与匹配过程，是因为不同客户端可能意外或恶意地重复 `branch` 参数。

如果最顶层 Via 头字段中不存在 `branch` 参数，或它不含 magic cookie，则使用以下规程，以处理与符合 RFC 2543 实现的向后兼容。

INVITE 请求在 Request-URI、To tag、From tag、Call-ID、CSeq 与最顶层 Via 头字段均与创建该事务的 INVITE 请求相匹配时，匹配该事务；此时该 INVITE 是创建事务的原始请求的重传。ACK 请求在 Request-URI、From tag、Call-ID、CSeq 编号（不含方法）与最顶层 Via 头字段均与创建该事务的 INVITE 请求相匹配，且 ACK 的 To tag 与服务器事务发送响应中的 To tag 相匹配时，匹配该事务；匹配按为各头字段定义的匹配规则进行。在 ACK 匹配过程中纳入 To tag，有助于在代理处区分对 2xx 的 ACK 与对其他响应的 ACK——代理可能转发了多个响应（这在不常见情形下会发生：具体而言，某代理分叉请求后崩溃，响应可能被投递至另一代理，后者最终可能向上游转发多个响应）。匹配到已被先前 ACK 匹配过的 INVITE 事务的 ACK 请求，视为该先前 ACK 的重传。

```text
                                  |Request received
                                  |pass to TU
                                  V
                            +-----------+
                            |           |
                            | Trying    |-------------+
                            |           |             |
                            +-----------+             |200-699 from TU
                                  |                   |send response
                                  |1xx from TU        |
                                  |send response      |
                                  |                   |
               Request            V      1xx from TU  |
               send response+-----------+send response|
                   +--------|           |--------+    |
                   |        | Proceeding|        |    |
                   +------->|           |<-------+    |
            +<--------------|           |             |
            |Trnsprt Err    +-----------+             |
            |Inform TU            |                   |
            |                     |                   |
            |                     |200-699 from TU    |
            |                     |send response      |
            |  Request            V                   |
            |  send response+-----------+             |
            |      +--------|           |             |
            |      |        | Completed |<------------+
            |      +------->|           |
            +<--------------|           |
            |Trnsprt Err    +-----------+
            |Inform TU            |
            |                     |Timer J fires
            |                     |-
            |                     |
            |                     V
            |               +-----------+
            |               |           |
            +-------------->| Terminated|
                            |           |
                            +-----------+
```

```text
                Figure 8: non-INVITE server transaction
```

对于所有其他请求方法，当 Request-URI、To tag、From tag、Call-ID、CSeq（含方法）与最顶层 Via 头字段均与创建该事务的请求相匹配时，该请求匹配某事务；匹配按为各头字段定义的匹配规则进行。当非 INVITE 请求匹配现有事务时，它是创建该事务的请求的重传。

由于匹配规则包含 Request-URI，服务器无法将响应与事务匹配（原文如此）。当 TU 向服务器事务传递响应时，必须将其传给该响应所针对的特定服务器事务。

### 17.2.4 传输错误处理

当服务器事务将响应传给传输层发送时，若传输层指示失败，则遵循以下规程。

首先遵循 `[4]` 中的规程，尝试将响应投递至备用地址；若按 `[4]` 中失败的定义这些尝试全部失败，服务器事务**应当**通知 TU 已发生失败，并**应当**转换至 terminated 状态。

# 18 传输

传输层负责通过网络传输实际发送与接收请求和响应，包括面向连接传输下为请求或响应确定所用连接。

传输层负责管理 TCP、SCTP 等传输协议（或其上的 TLS）的持久连接，包括由传输层主动打开的连接，涵盖由客户端或服务器传输功能打开的连接，使这些连接在客户端与服务器传输功能之间共享。这些连接以连接远端的「地址、端口、传输协议」元组为索引：当连接由传输层主动打开时，该索引设为目标 IP、端口与传输协议；当连接被传输层接受时，该索引设为源 IP 地址、端口号与传输协议。注意，由于源端口常常是临时端口，但无法判断它究竟是临时端口还是通过 `[4]` 规程选定的端口，因此传输层接受的连接通常不会被复用；结果是，使用面向连接传输处于「对等」关系的两台代理通常会有两条连接在使用，每个方向发起的事务各占一条。

**推荐**在通过该连接发送或接收最后一条消息之后，按实现定义的时长保持连接打开；该时长**应当**至少等于网元将事务从创建推进至 terminated 状态所需的最长时间，以使事务很可能在同一连接上完成（例如请求、响应，以及 INVITE 情形下针对非 2xx 响应的 ACK）。这通常意味着至少 `64*T1`（T1 定义见 Section 17.1.1.1）；但在 TU 使用较大定时器 C 值（Section 16.6 第 11 项）的网元中可能更长。

所有 SIP 网元**必须**实现 UDP 与 TCP；SIP 网元**可以**实现其他协议。

- 对 UA 强制要求 TCP，相对 RFC 2543 是一项重大变更，源于处理较大消息的需要——这类消息必须使用 TCP（见下文）。因此，即便某网元从不发送大消息，也可能收到大消息，需要具备处理能力。

## 18.1 客户端

### 18.1.1 发送请求

传输层的客户端侧负责发送请求与接收响应。传输层的使用者向客户端传输传入请求、IP 地址、端口、传输协议，以及（组播目标时）可能的 TTL。

如果请求大小接近路径 MTU 至 200 字节以内，或请求大于 1300 字节且路径 MTU 未知，则**必须**使用 RFC 2914 [43] 的拥塞控制传输协议（如 TCP）发送请求；如果这导致传输协议与最顶层 Via 中指示的不同，**必须**更改最顶层 Via 中的值。这可防止 UDP 上的消息分片，并为大消息提供拥塞控制。但实现**必须**能够处理最大数据报包大小的消息：对 UDP，该大小为 65,535 字节（含 IP 与 UDP 头）。

- 消息大小与 MTU 之间的 200 字节「缓冲」是因为 SIP 中的响应可能比请求更大，例如对 INVITE 的响应中添加了 Record-Route 头字段值。有了额外缓冲，响应可比请求大约 170 字节，且在 IPv4 上仍不分片（假设无 IPSec，IP/UDP 约占 30 字节）。路径 MTU 未知时选择 1300，基于 1500 字节以太网 MTU 的假设。

如果某网元因上述消息大小限制而经 TCP 发送请求（否则该请求会经 UDP 发送），且建立连接的尝试产生 ICMP Protocol Not Supported 或导致 TCP reset，则网元**应当**改用 UDP 重试请求；这仅用于与不支持 TCP 的 RFC 2543 实现保持向后兼容，预计在本规范未来修订版中废弃此行为。

向组播地址发送请求的客户端**必须**在其 Via 头字段值中添加 `"maddr"` 参数，值为目标组播地址；对 IPv4，**应当**添加值为 1 的 `"ttl"` 参数。本规范未定义 IPv6 组播的使用，将在有需要时另行标准化。

这些规则有意限制了 SIP 中组播的使用：其主要功能是提供「单跳发现式」服务，将请求投递至一组同类服务器，只需处理其中任一服务器的响应，这对注册最为有用。事实上，依据 Section 17.1.3 的事务处理规则，客户端事务将接受第一个响应，并将其余响应视为重传（因为它们都包含相同的 Via branch 标识符）。

发送请求之前，客户端传输**必须**在 Via 头字段中插入 `"sent-by"` 字段的值，该字段包含 IP 地址或主机名以及端口，**推荐**使用 FQDN；在特定条件下该字段用于发送响应（见下文）。若端口缺省，默认值取决于传输协议：UDP、TCP 与 SCTP 为 5060，TLS 为 5061。

对可靠传输，响应通常在收到请求的同一连接上发送；因此客户端传输**必须**准备在发送请求的同一连接上接收响应。在错误情形下，服务器可能尝试打开新连接以发送响应；为处理这种情况，传输层**必须**还准备在发送请求的源 IP 地址与 `"sent-by"` 字段中的端口号上接收入站连接，也**必须**准备在服务器依据 `[4]` Section 5 所述规程可能选择的任何地址与端口上接收入站连接。

对不可靠单播传输，客户端传输**必须**准备在发送请求的源 IP 地址（响应被送回源地址）与 `"sent-by"` 字段中的端口号上接收响应；此外与可靠传输一样，某些情况下响应会被发往别处，客户端**必须**准备在服务器依据 `[4]` Section 5 所述规程可能选择的任何地址与端口上接收响应。

对组播，客户端传输**必须**准备在发送请求所发往的同一组播组与端口上接收响应（即需要成为所发往组播组的成员）。如果请求发往某个已有连接打开的目标 IP 地址、端口与传输协议，**推荐**使用该连接发送请求，但**可以**另开并使用其他连接。

若请求使用组播发送，则发往传输用户提供的组地址、端口与 TTL；若使用不可靠单播传输发送，则发往传输用户提供的 IP 地址与端口。

### 18.1.2 接收响应

收到响应时，客户端传输检查最顶层 Via 头字段值；如果该头字段值中 `"sent-by"` 参数的值不对应客户端传输被配置为插入请求的值，则**必须**静默丢弃该响应。

如果存在任何客户端事务，客户端传输使用 Section 17.1.3 的匹配规程尝试将响应与现有事务匹配；若匹配，**必须**将响应传给该事务；否则，**必须**将响应传给核心（无论无状态代理、有状态代理还是 UA）作进一步处理。这些「游离」响应的处理取决于核心（例如代理会转发它们，UA 则丢弃）。

## 18.2 服务器

### 18.2.1 接收请求

服务器**应当**准备在以下任意 IP 地址、端口与传输协议组合上接收请求：这些组合可能是对外发布的、用于与该服务器通信的 SIP 或 SIPS URI 执行 DNS 查询 `[4]` 的结果。此处的「对外发布」包括：把 URI 放入 REGISTER 请求或重定向响应的 Contact 头字段，或放入请求/响应的 Record-Route 头字段；把 URI 放在网页或名片上亦属对外发布。还**推荐**服务器在所有公共接口上监听默认 SIP 端口（TCP 与 UDP 为 5060，TCP 上的 TLS 为 5061）；典型例外是私有网络，或同一主机上运行多个服务器实例。对于服务器监听 UDP 的任何端口与接口，**必须**在同一端口与接口上监听 TCP，因为消息过大时可能需要使用 TCP 而非 UDP 发送；反之则不成立：服务器无需仅因在某地址与端口监听 TCP 就在同一地址与端口监听 UDP（当然可能另有原因需要监听 UDP）。

当服务器传输经任意传输收到请求时，**必须**检查最顶层 Via 头字段值中 `"sent-by"` 参数的值：若 `"sent-by"` 参数的主机部分包含域名，或包含与数据包源地址不同的 IP 地址，则服务器**必须**向该 Via 头字段值添加 `"received"` 参数，该参数**必须**包含收到该数据包的源地址。这是为了辅助服务器传输层发送响应，因为响应必须发往请求来自的源 IP 地址。

考虑服务器传输收到的请求片段如下：

```text
      INVITE sip:bob@Biloxi.com SIP/2.0
      Via: SIP/2.0/UDP bobspc.biloxi.com:5060
```

该请求的源 IP 地址为 `192.0.2.4`。在向上传送请求之前，传输层添加 `"received"` 参数，使请求片段变为：

```text
      INVITE sip:bob@Biloxi.com SIP/2.0
      Via: SIP/2.0/UDP bobspc.biloxi.com:5060;received=192.0.2.4
```

随后服务器传输尝试按 Section 17.2.3 所述的匹配规则将请求与服务器事务匹配；若找到匹配的服务器事务，则将请求交给该事务处理；若未找到匹配，则将请求交给核心，由核心决定是否为此请求构造新的服务器事务。注意，当 UAS 核心发送对 INVITE 的 2xx 响应时，服务器事务被销毁；这意味着当 ACK 到达时不会有匹配的服务器事务，依据此规则，ACK 被交给 UAS 核心处理。

### 18.2.2 发送响应

服务器传输依据最顶层 Via 头字段的值确定响应发送目标，**必须**遵循以下流程：

- 若 `"sent-protocol"` 是可靠传输协议（如 TCP 或 SCTP，或其上的 TLS），只要到创建该事务的原始请求来源的现有连接仍然打开，响应**必须**使用该连接发送；这要求服务器传输维护服务器事务与传输连接之间的关联。若该连接已不再打开，服务器**应当**打开一条到 `"received"` 参数（若存在）中 IP 地址的连接，使用 `"sent-by"` 值中的端口（若未指定端口则使用该传输的默认端口）；若连接尝试失败，服务器**应当**使用 `[4]` 中针对服务器的规程确定打开连接并发送响应的 IP 地址与端口。
- 否则，若 Via 头字段值包含 `"maddr"` 参数，响应**必须**转发至该参数所列地址，使用 `"sent-by"` 中指示的端口（若无则使用端口 5060）；若该地址为组播地址，响应**应当**使用 `"ttl"` 参数指示的 TTL 发送（若该参数不存在则使用 TTL 1）。
- 否则（对不可靠单播传输），若最顶层 Via 含 `"received"` 参数，响应**必须**发往 `"received"` 参数中的地址，使用 `"sent-by"` 值中指示的端口（若未显式指定则使用端口 5060）；若失败（例如引发 ICMP「端口不可达」响应），**应当**使用 `[4]` Section 5 的规程确定响应发送目标。
- 否则，若未带有 receiver-tag，响应**必须**发往 `"sent-by"` 值所指示的地址，使用 `[4]` Section 5 的规程。

## 18.3 成帧

对于面向消息的传输（如 UDP），若消息含 Content-Length 头字段，则假定消息体包含该字节数；若传输数据包在消息体结束之后仍有额外字节，则**必须**丢弃这些字节；若传输数据包在消息体结束之前终止，则视为错误：若消息为响应，**必须**丢弃；若消息为请求，网元**应当**生成 `400 (Bad Request)` 响应。若消息不含 Content-Length 头字段，则假定消息体在传输数据包末尾结束。

对于面向流的传输（如 TCP），Content-Length 头字段指示消息体大小；面向流的传输**必须**使用 Content-Length 头字段。

## 18.4 错误处理

错误处理与消息是请求还是响应无关。

如果传输用户要求经不可靠传输发送消息，而结果是 ICMP 错误，则行为取决于 ICMP 错误类型：主机、网络、端口或协议不可达错误，或参数问题错误，**应当**使传输层通知传输用户发送失败；Source quench 与 TTL exceeded 的 ICMP 错误**应当**忽略。

如果传输用户要求经可靠传输发送请求，而结果是连接失败，传输层**应当**通知传输用户发送失败。

# 19 通用消息组件

SIP 消息中有若干组件出现在 SIP 消息的不同位置（有时甚至出现在消息之外），值得单独讨论。

## 19.1 SIP 与 SIPS 统一资源标识符

SIP 或 SIPS URI 标识一种通信资源。与所有 URI 一样，SIP 与 SIPS URI 可置于网页、电子邮件或印刷资料中，包含发起并维持与该资源通信会话所需的充分信息。

通信资源的示例包括：

- 在线服务的用户
- 多线路电话上的一个外观（appearance）
- 消息系统上的邮箱
- 网关服务处的 PSTN 号码
- 组织中的某个群组（如「sales」或「helpdesk」）

SIPS URI 指定应安全地联系该资源：具体而言，UAC 与拥有该 URI 的域之间使用 TLS；从该域起，使用安全通信到达用户，具体安全机制取决于该域的策略。任何由 SIP URI 描述的资源，只要希望与其安全通信，均可仅通过更改 scheme「升级」为 SIPS URI。

### 19.1.1 SIP 与 SIPS URI 组件

`"sip:"` 与 `"sips:"` scheme 遵循 RFC 2396 [5] 的准则，采用类似 mailto URL 的形式，允许指定 SIP 请求头字段与 SIP 消息体，从而可以在网页或电子邮件中通过 URI 指定会话的主题、媒体类型或紧急程度。SIP 或 SIPS URI 的形式语法见 Section 25；SIP URI 的一般形式为：

```text
      sip:user:password@host:port;uri-parameters?headers
```

SIPS URI 的格式相同，只是 scheme 为 `"sips"` 而非 `sip`。这些 token 及其展开中的部分 token 含义如下：

- **user**：被寻址主机上特定资源的标识符。此处的「主机」常指域。URI 的 `"userinfo"` 由该 user 字段、password 字段及其后的 `@` 符号组成；当目标主机没有用户概念或主机本身就是被标识的资源时，URI 的 userinfo 部分可选且**可以**省略；如果 SIP 或 SIPS URI 中出现 `@` 符号，则 user 字段**不得**为空。

  如果被寻址主机能够处理电话号码（例如互联网电话网关），则**可以**使用 RFC 2806 [9] 定义的 `telephone-subscriber` 字段填充 user 字段；在 SIP 与 SIPS URI 中编码 `telephone-subscriber` 字段有特殊转义规则，见 Section 19.1.2。

- **password**：与该用户关联的密码。尽管 SIP 与 SIPS URI 语法允许此字段出现，但**不推荐**使用，因为以明文（如 URI 中）传递认证信息在几乎每种使用场合都被证明存在安全风险；例如在字段中携带 PIN 码会暴露该 PIN。

  注意，password 字段只是 user 部分的扩展；不希望赋予 password 部分特殊含义的实现**可以**简单地将 `"user:password"` 视为单个字符串。

- **host**：提供 SIP 资源的主机；主机部分包含完全限定域名或数字 IPv4/IPv6 地址；只要可能，**推荐**使用完全限定域名形式。
- **port**：请求发送目标的端口号。
- **URI parameters**：影响由该 URI 构造的请求的参数。

  URI 参数添加在 hostport 组件之后，以分号分隔，形式为：

  ```text
     parameter-name "=" parameter-value
  ```

  尽管 URI 中可包含任意数量的 URI 参数，但任何给定的 parameter-name **不得**出现超过一次。

  这种可扩展机制包含 `transport`、`maddr`、`ttl`、`user`、`method` 与 `lr` 参数。

  `transport` 参数确定发送 SIP 消息所用的传输机制，见 `[4]`；SIP 可使用任何网络传输协议，已为 UDP（RFC 768 [14]）、TCP（RFC 761 [15]）与 SCTP（RFC 2960 [16]）定义了参数名；对 SIPS URI，`transport` 参数**必须**指示可靠传输。

  `maddr` 参数指示为该用户联系时应访问的服务器地址，覆盖由 host 字段推导出的任何地址；当存在 `maddr` 参数时，URI 的 port 与 transport 组件适用于 `maddr` 参数值所指示的地址。`[4]` 描述如何正确解释 `transport`、`maddr` 与 `hostport` 以获得发送请求的目标地址、端口与传输。

  `maddr` 字段曾被用作松散源路由的简单形式：允许 URI 指定到达目的地途中必须经过的代理。强烈不鼓励继续以这种方式使用 `maddr` 参数（实现该用法的机制已废弃）；实现应改用本文档所述的 Route 机制，必要时建立预先存在的路由集（见 Section 8.1.1.1），它提供完整 URI 来描述待经过的节点。

  `ttl` 参数确定 UDP 组播数据包的存活时间，且**必须**仅在 `maddr` 为组播地址且传输协议为 UDP 时使用。例如，要指定以 TTL 15 组播至 `239.255.255.1` 呼叫 `alice@atlanta.com`，应使用如下 URI：

  ```text
     sip:alice@atlanta.com;maddr=239.255.255.1;ttl=15
  ```

  合法的 `telephone-subscriber` 字符串集合是合法 user 字符串的子集。`user` URI 参数用于区分电话号码与碰巧看起来像电话号码的用户名；若 user 字符串包含按 `telephone-subscriber` 格式编排的电话号码，则**应当**存在值为 `"phone"` 的 user 参数；即便没有该参数，如果本地对用户名命名空间的限制允许，SIP 与 SIPS URI 的接收方**可以**将 @ 之前的部分解释为电话号码。

  由 URI 构造的 SIP 请求方法可用 `method` 参数指定。

  `lr` 参数存在时，表示负责该资源的网元实现了本规范规定的路由机制；代理放入 Record-Route 头字段值的 URI 中将使用该参数，它也可能出现在预先存在路由集的 URI 中。

  该参数用于与实现 RFC 2543 及直至 bis-05 的 rfc2543bis 草案严格路由机制的系统保持向后兼容：准备基于不含此参数的 URI 发送请求的元素，可以假定接收网元实现严格路由，并重新格式化消息以保留 Request-URI 中的信息。

  由于 uri-parameter 机制可扩展，SIP 网元**必须**静默忽略其不理解的任何 uri-parameter。

- **Headers**：要包含在由 URI 构造的请求中的头字段。

  SIP 请求中的头字段可通过 URI 内的 `"?"` 机制指定：头名称与值以 `&` 分隔的 `hname = hvalue` 对编码；特殊的 hname `"body"` 表示关联的 hvalue 为 SIP 请求的消息体。

### 19.1.2 字符转义要求

表 1 依据 URI 出现的上下文概述 SIP 与 SIPS URI 组件的使用；其中 external 列描述出现在 SIP 消息之外任何位置的 URI（例如网页或名片）；标为 `m` 的项为必选，标为 `o` 的项为可选，标为 `-` 的项为不允许；处理 URI 的元素若遇到不允许的组件**应当**予以忽略。第二列指示可选元素缺省时的默认值；`--` 表示该元素非可选，或没有默认值。

Contact 头字段中的 URI 限制随该头字段出现的上下文而异：一组适用于建立与维护对话的消息（INVITE 及其 `200 (OK)` 响应），另一组适用于注册与重定向消息（REGISTER、其 `200 (OK)` 响应，以及对任何方法的 3xx 类响应）。

```text
                                                       dialog
                                          reg./redir. Contact/
              default  Req.-URI  To  From  Contact   R-R/Route  external
user          --          o      o    o       o          o         o
password      --          o      o    o       o          o         o
host          --          m      m    m       m          m         m
port          (1)         o      -    -       o          o         o
user-param    ip          o      o    o       o          o         o
method        INVITE      -      -    -       -          -         o
maddr-param   --          o      -    -       o          o         o
ttl-param     1           o      -    -       o          -         o
transp.-param (2)         o      -    -       o          o         o
lr-param      --          o      -    -       -          o         o
other-param   --          o      o    o       o          o         o
headers       --          -      -    -       o          -         o

   (1): The default port value is transport and scheme dependent.  The
   default  is  5060  for  sip: using UDP, TCP, or SCTP.  The default is
   5061 for sip: using TLS over TCP and sips: over TCP.

   (2): The default transport is scheme dependent.  For sip:, it is UDP.
   For sips:, it is TCP.

   Table 1: Use and default values of URI components for SIP header
   field values, Request-URI and references
```

> 译者注：表中 `o` 表示可选、`m` 表示必选、`-` 表示不允许；原文列头中 `reg./redir.` 与 `dialog Contact/` 分别标注 Contact 与 R-R/Route 列在不同上下文下的约束，此处按原文版式原样保留以避免列错位。默认值说明：(1) `sip:` 使用 UDP、TCP 或 SCTP 时默认端口 5060，`sip:` 使用 TCP 上 TLS 及 `sips:` 使用 TCP 时默认 5061；(2) `sip:` 默认传输为 UDP，`sips:` 为 TCP。

在定义 SIP URI 中必须转义的字符集时，SIP 遵循 RFC 2396 [5] 的要求与准则，并使用其 `"%" HEX HEX` 转义机制。引自 RFC 2396 [5]：

- 任何给定 URI 组件内实际保留的字符集由该组件定义。一般而言，若某字符替换为其转义的 US-ASCII 编码后 URI 的语义发生变化，则该字符为保留字符 [5]；被排除的 US-ASCII 字符（RFC 2396 [5]），如空格、控制字符以及用作 URI 分隔符的字符，也**必须**转义。URI **不得**包含未转义的空格与控制字符。

对每个组件，有效 BNF 展开的集合精确定义哪些字符可以不经转义出现，所有其他字符**必须**转义。

例如，`"@"` 不在 user 组件的字符集合中，因此用户 `j@s0n` 至少必须对 @ 符号编码为 `j%40s0n`。

展开 Section 25 中的 hname 与 hvalue token 可知，头字段名称与值中所有 URI 保留字符**必须**转义。

user 组件的 `telephone-subscriber` 子集有特殊转义考量：RFC 2806 [9] 对 `telephone-subscriber` 描述中未保留的字符集合，包含若干在 SIP URI 中使用时需要转义的语法元素字符；凡出现在 `telephone-subscriber` 中但未出现在 user 规则 BNF 展开中的字符，**必须**转义。

注意，SIP 或 SIPS URI 的 host 组件不允许字符转义（`%` 字符在其展开中无效）。随着国际化域名（IDN）需求最终确定，这一点将来可能改变；当前实现**不得**试图通过将 host 组件中收到的转义字符视为与其未转义对应形式字面等价来「改进」健壮性，满足 IDN 要求所需的行为可能显著不同。

### 19.1.3 SIP 与 SIPS URI 示例

```text
sip:alice@atlanta.com
sip:alice:secretword@atlanta.com;transport=tcp
sips:alice@atlanta.com?subject=project%20x&priority=urgent
sip:+1-212-555-1212:1234@gateway.com;user=phone
sips:1212@gateway.com
sip:alice@192.0.2.4
sip:atlanta.com;method=REGISTER?to=alice%40atlanta.com
sip:alice;day=tuesday@atlanta.com
```

上述最后一个示例 URI 的 user 字段值为 `"alice;day=tuesday"`；上述转义规则允许分号在此字段中不转义出现；就本协议而言该字段是不透明的，其值的结构仅对负责该资源的 SIP 网元有意义。

### 19.1.4 URI 比较

本规范中的某些操作需要判定两个 SIP 或 SIPS URI 是否等价：本规范中，注册服务器需要比较 REGISTER 请求中 Contact URI 的绑定（见 Section 10.3）。SIP 与 SIPS URI 按以下规则进行相等比较：

- SIP URI 与 SIPS URI 绝不等价。
- SIP 与 SIPS URI 的 userinfo 比较区分大小写，包括含密码或按 `telephone-subscriber` 格式编排的 userinfo；除另有显式定义外，URI 所有其他组件的比较不区分大小写。
- 参数与头字段的先后顺序在 SIP 与 SIPS URI 比较中无关紧要。
- 除 `"reserved"` 集合（见 RFC 2396 [5]）中的字符外，其余字符与其 `"%" HEX HEX` 编码等价。
- 由对主机名执行 DNS 查询得到的 IP 地址与该主机名不匹配。
- 两个 URI 相等时，user、password、host 与 port 组件必须匹配。

  省略 user 组件的 URI 与包含 user 组件的 URI 不匹配；省略 password 组件的 URI 与包含 password 组件的 URI 不匹配。

  省略任何具有默认值的组件的 URI，与显式包含该组件并取其默认值的 URI 不匹配。例如，省略可选 port 组件的 URI 与显式声明端口 5060 的 URI 不匹配；`transport-parameter`、`ttl-parameter`、`user-parameter` 与 `method` 组件同理。

将 `sip:user@host` 定义为不等价于 `sip:user@host:5060`，是对 RFC 2543 的一项变更。从 URI 推导地址时，等价 URI 应产生等价地址：`sip:user@host:5060` 总解析到端口 5060，而 `sip:user@host` 可能通过 `[4]` 详述的 DNS SRV 机制解析到其他端口。

- URI 的 uri-parameter 组件按如下规则比较：

  - 两个 URI 中均出现的任何 uri-parameter 必须匹配。
  - 仅出现在其中一个 URI 中的 `user`、`ttl` 或 `method` uri-parameter 绝不匹配，即使其值为默认值。
  - 含 `maddr` 参数的 URI 与不含 `maddr` 参数的 URI 不匹配。
  - 仅出现在其中一个 URI 中的所有其他 uri-parameter 在比较时予以忽略。

- URI 的 header 组件绝不被忽略：要使两个 URI 匹配，任何现存的 header 组件**必须**同时出现在两个 URI 中且相互匹配；各头字段的匹配规则定义于 Section 20。

以下各组内的 URI 彼此等价：

```text
sip:%61lice@atlanta.com;transport=TCP
sip:alice@AtLanTa.CoM;Transport=tcp
```

```text
sip:carol@chicago.com
sip:carol@chicago.com;newparam=5
sip:carol@chicago.com;security=on
```

```text
sip:biloxi.com;transport=tcp;method=REGISTER?to=sip:bob%40biloxi.com
sip:biloxi.com;method=REGISTER;transport=tcp?to=sip:bob%40biloxi.com
```

```text
sip:alice@atlanta.com?subject=project%20x&priority=urgent
sip:alice@atlanta.com?priority=urgent&subject=project%20x
```

以下各组内的 URI 彼此**不**等价：

```text
SIP:ALICE@AtLanTa.CoM;Transport=udp             (different usernames)
sip:alice@AtLanTa.CoM;Transport=UDP
```

```text
sip:bob@biloxi.com                   (can resolve to different ports)
sip:bob@biloxi.com:5060
```

```text
sip:bob@biloxi.com              (can resolve to different transports)
sip:bob@biloxi.com;transport=udp
```

```text
sip:bob@biloxi.com     (can resolve to different port and transports)
sip:bob@biloxi.com:6000;transport=tcp
```

```text
sip:carol@chicago.com                    (different header component)
sip:carol@chicago.com?Subject=next%20meeting
```

```text
sip:bob@phone21.boxesbybob.com   (even though that's what
sip:bob@192.0.2.4                 phone21.boxesbybob.com resolves to)
```

注意，等价关系不具传递性：

- `sip:carol@chicago.com` 与 `sip:carol@chicago.com;security=on` 等价；
- `sip:carol@chicago.com` 与 `sip:carol@chicago.com;security=off` 等价；
- `sip:carol@chicago.com;security=on` 与 `sip:carol@chicago.com;security=off` 不等价。

### 19.1.5 由 URI 构造请求

实现在直接依据 URI 构造请求时需要谨慎：来自名片、网页甚至协议内部来源（如已注册 contact）的 URI 可能包含不适当的头字段或消息体部分。

实现**必须**将 URI 中提供的任何 `transport`、`maddr`、`ttl` 或 `user` 参数包含到所构造请求的 Request-URI 中；若 URI 含 `method` 参数，其值**必须**用作请求的方法，且 `method` 参数**不得**放入 Request-URI；未知的 URI 参数**必须**放入消息的 Request-URI。

实现**应当**将 URI 中出现任何头字段或消息体部分视为希望将其包含到消息中的意愿，并逐组件决定是否采纳。

实现**不应**采纳以下明显危险的头字段：From、Call-ID、CSeq、Via 与 Record-Route。

实现**不应**采纳任何所请求的 Route 头字段值，以免在恶意攻击中沦为不知情的代理工具。

实现**不应**采纳可能导致其虚假通告自身位置或能力的头字段请求，包括 Accept、Accept-Encoding、Accept-Language、Allow、Contact（对话用法）、Organization、Supported 与 User-Agent。

实现**应当**核验任何所请求的描述性头字段的准确性，包括 Content-Disposition、Content-Encoding、Content-Language、Content-Length、Content-Type、Date、Mime-Version 与 Timestamp。

如果由给定 URI 构造出的请求不是有效的 SIP 请求，则该 URI 无效；实现**不得**继续发送该请求，而应按其所处上下文中处理无效 URI 的相应方式行事。

- 构造出的请求可能因多种原因无效，包括但不限于头字段语法错误、URI 参数组合无效或消息体描述不正确。

发送由给定 URI 构造的请求可能需要实现不具备的能力（例如 URI 指示使用未实现的传输或扩展）；实现**应当**拒绝发送这类请求，而非为了匹配自身能力而修改它们；实现**不得**发送需要自身不支持扩展的请求。

- 例如，这样的请求可通过含某个 Require 头参数或取未知/明确不支持值的 `method` URI 参数来构造。

### 19.1.6 SIP URI 与 tel URL 的关系

当 tel URL（RFC 2806 [9]）转换为 SIP 或 SIPS URI 时，tel URL 的整个 `telephone-subscriber` 部分（包括任何参数）被放入 SIP 或 SIPS URI 的 userinfo 部分。

因此，`tel:+358-555-1234567;postd=pp22` 变为

```text
sip:+358-555-1234567;postd=pp22@foo.com;user=phone
```

或

```text
sips:+358-555-1234567;postd=pp22@foo.com;user=phone
```

而**不是**

```text
sip:+358-555-1234567@foo.com;postd=pp22;user=phone
```

或

```text
sips:+358-555-1234567@foo.com;postd=pp22;user=phone
```

一般而言，以这种方式转换的等价 `"tel"` URL 未必产生等价的 SIP 或 SIPS URI：SIP 与 SIPS URI 的 userinfo 按区分大小写的字符串比较；tel URL 不区分大小写部分的差异以及 tel URL 参数的重排不影响 tel URL 的等价性，却会影响由其生成的 SIP URI 的等价性。

例如，

```text
tel:+358-555-1234567;postd=pp22
tel:+358-555-1234567;POSTD=PP22
```

等价，而

```text
sip:+358-555-1234567;postd=pp22@foo.com;user=phone
sip:+358-555-1234567;POSTD=PP22@foo.com;user=phone
```

不等价。

同理，

```text
tel:+358-555-1234567;postd=pp22;isub=1411
tel:+358-555-1234567;isub=1411;postd=pp22
```

等价，而

```text
sip:+358-555-1234567;postd=pp22;isub=1411@foo.com;user=phone
sip:+358-555-1234567;isub=1411;postd=pp22@foo.com;user=phone
```

不等价。

为缓解此问题，构造置于 SIP 或 SIPS URI userinfo 部分之 `telephone-subscriber` 字段的网元**应当**将 `telephone-subscriber` 中所有不区分大小写的部分折叠为小写，并按参数名的字典序排列 `telephone-subscriber` 参数，但 `isdn-subaddress` 与 `post-dial` 除外——它们按此顺序排在最前。（tel URL 中除 `future-extension` 参数外的所有组件均定义为不区分大小写比较。）按此建议，以下两组均收敛为相同结果：

```text
tel:+358-555-1234567;postd=pp22
tel:+358-555-1234567;POSTD=PP22
```

均变为

```text
sip:+358-555-1234567;postd=pp22@foo.com;user=phone
```

而

```text
tel:+358-555-1234567;tsp=a.b;phone-context=5
tel:+358-555-1234567;phone-context=5;tsp=a.b
```

均变为

```text
sip:+358-555-1234567;phone-context=5;tsp=a.b@foo.com;user=phone
```

## 19.2 Option Tags

Option tag 是用于指定 SIP 中新选项（扩展）的唯一标识符，用于 Require（Section 20.32）、Proxy-Require（Section 20.29）、Supported（Section 20.37）与 Unsupported（Section 20.40）头字段。注意，这些选项在这些头字段中以 `option-tag = token` 形式作为参数出现（token 定义见 Section 25）。

Option tag 在标准跟踪 RFC 中定义；这相对于以往做法是一项变更，旨在确保持续的多厂商互操作性（见 Section 20.32 与 Section 20.37 的讨论）。IANA 维护 option tag 注册表以便引用。

## 19.3 Tags

`"tag"` 参数用于 SIP 消息的 To 与 From 头字段，作为标识对话的通用机制：对话由 Call-ID 与两个 tag（对话双方各出一个）组合标识。当 UA 发送对话外请求时，仅含 From tag，提供对话 ID 的「一半」；对话由（一个或多个）响应补全，每个响应在 To 头字段中贡献另一半。SIP 请求的分叉意味着单个请求可建立多个对话，这也解释了为何需要双端对话标识符：没有接收方的贡献，发起方就无法区分单个请求所建立的多个对话。

当 UA 生成 tag 以插入请求或响应时，该 tag **必须**全局唯一，且具备至少 32 位随机性的密码学随机性。该选择要求的一个性质是：UA 放入 INVITE 的 From 头字段的 tag 与放入对同一 INVITE 响应 To 头字段的 tag 不同；这是 UA 邀请自己加入会话所必需的，也是 PSTN 网关中呼叫「发夹（hairpinning）」的常见情形。类似地，不同呼叫的两个 INVITE 具有不同的 From tag，不同呼叫的两个响应具有不同的 To tag。

除全局唯一性要求外，tag 生成算法由实现决定。tag 在容错系统中有用：故障后可在备用服务器上恢复对话；UAS 可以按使备用服务器能够识别某请求属于故障服务器上对话的方式选择 tag，从而决定应尝试恢复该对话及其关联状态。

# 20 头字段

头字段的通用语法见 Section 7.3；本节列出完整的头字段集合，并附有关语法、含义与用法的说明。本节通篇使用 `[HX.Y]` 指代现行 HTTP/1.1 规范 RFC 2616 [8] 的 Section X.Y；并给出各头字段的示例。

头字段与方法及代理处理相关的信息汇总于表 2 与表 3。

`"where"` 列描述可使用该头字段的请求与响应类型，取值如下：

- R：头字段只能出现在请求中；
- r：头字段只能出现在响应中；
- 2xx、4xx 等：数值或范围表示可使用该头字段的响应代码；
- c：头字段从请求复制到响应。
- `"where"` 列中的空项表示该头字段可出现在所有请求和响应中。

`"proxy"` 列描述代理可对该头字段执行的操作：

- a：若该头字段不存在，代理可以添加或拼接该头字段。
- m：代理可以修改已有的头字段值。
- d：代理可以删除某个头字段值。
- r：代理必须能够读取该头字段，因此该头字段不得被加密。

接下来的六列表示某个头字段在对应方法中的出现要求：

- c：有条件（Conditional）；对该头字段的要求取决于消息的上下文。
- m：该头字段为必选（mandatory）。
- m*：**应当**发送该头字段，但客户端/服务器必须做好接收不含该头字段之消息的准备。
- o：该头字段为可选（optional）。
- t：**应当**发送该头字段，但客户端/服务器必须做好接收不含该头字段之消息的准备。若使用基于流的传输协议（如 TCP），则**必须**发送该头字段。
- *：当消息体非空时，该头字段为必需。详见 Section 20.14、20.15 与 7.4。
- -：该头字段不适用。

"Optional"（可选）表示网元**可以**在请求或响应中包含该头字段，且 UA **可以**忽略请求或响应中出现的该头字段（此规则的例外是 20.32 中讨论的 Require 头字段）。"Mandatory"（必选）头字段**必须**出现在请求中，且接收该请求的 UAS **必须**理解它。响应的必选头字段**必须**出现在响应中，且处理该响应的 UAC **必须**理解它。"Not applicable"（不适用）表示该头字段**不得**出现在请求中；若被误放入请求，接收该请求的 UAS **必须**忽略它。类似地，对于响应标为"不适用"的头字段，UAS **不得**将其放入响应，且 UAC **必须**忽略响应中的该头字段。

UA **应当**忽略自己不理解的扩展头字段参数。

为应对整体消息体积受限的情形，还定义了部分常见头字段名称的紧凑形式。

Contact、From 与 To 头字段包含一个 URI。若该 URI 含有逗号、问号或分号，则**必须**用尖括号（`<` 与 `>`）将该 URI 括起来。所有 URI 参数均置于尖括号之内。若 URI 未用尖括号括起，则其后任何以分号分隔的参数都是头字段参数，而非 URI 参数。

## 20.1 Accept

Accept 头字段遵循 `[H14.1]` 中定义的语法。其语义也相同，例外之处在于：若不存在 Accept 头字段，服务器**应当**假定默认值为 `application/sdp`。

空的 Accept 头字段表示没有任何可接受的格式。

表 2 与表 3 按原文保留（双层列头与符号含义见上文）：

```text
      Header field          where   proxy ACK BYE CAN INV OPT REG
      ___________________________________________________________
      Accept                  R            -   o   -   o   m*  o
      Accept                 2xx           -   -   -   o   m*  o
      Accept                 415           -   c   -   c   c   c
      Accept-Encoding         R            -   o   -   o   o   o
      Accept-Encoding        2xx           -   -   -   o   m*  o
      Accept-Encoding        415           -   c   -   c   c   c
      Accept-Language         R            -   o   -   o   o   o
      Accept-Language        2xx           -   -   -   o   m*  o
      Accept-Language        415           -   c   -   c   c   c
      Alert-Info              R      ar    -   -   -   o   -   -
      Alert-Info             180     ar    -   -   -   o   -   -
      Allow                   R            -   o   -   o   o   o
      Allow                  2xx           -   o   -   m*  m*  o
      Allow                   r            -   o   -   o   o   o
      Allow                  405           -   m   -   m   m   m
      Authentication-Info    2xx           -   o   -   o   o   o
      Authorization           R            o   o   o   o   o   o
      Call-ID                 c       r    m   m   m   m   m   m
      Call-Info                      ar    -   -   -   o   o   o
      Contact                 R            o   -   -   m   o   o
      Contact                1xx           -   -   -   o   -   -
      Contact                2xx           -   -   -   m   o   o
      Contact                3xx      d    -   o   -   o   o   o
      Contact                485           -   o   -   o   o   o
      Content-Disposition                  o   o   -   o   o   o
      Content-Encoding                     o   o   -   o   o   o
      Content-Language                     o   o   -   o   o   o
      Content-Length                 ar    t   t   t   t   t   t
      Content-Type                         *   *   -   *   *   *
      CSeq                    c       r    m   m   m   m   m   m
      Date                            a    o   o   o   o   o   o
      Error-Info           300-699    a    -   o   o   o   o   o
      Expires                              -   -   -   o   -   o
      From                    c       r    m   m   m   m   m   m
      In-Reply-To             R            -   -   -   o   -   -
      Max-Forwards            R      amr   m   m   m   m   m   m
      Min-Expires            423           -   -   -   -   -   m
      MIME-Version                         o   o   -   o   o   o
      Organization                   ar    -   -   -   o   o   o

             Table 2: Summary of header fields, A--O
```

```text
   Header field              where       proxy ACK BYE CAN INV OPT REG
   ___________________________________________________________________
   Priority                    R          ar    -   -   -   o   -   -
   Proxy-Authenticate         407         ar    -   m   -   m   m   m
   Proxy-Authenticate         401         ar    -   o   o   o   o   o
   Proxy-Authorization         R          dr    o   o   -   o   o   o
   Proxy-Require               R          ar    -   o   -   o   o   o
   Record-Route                R          ar    o   o   o   o   o   -
   Record-Route             2xx,18x       mr    -   o   o   o   o   -
   Reply-To                                     -   -   -   o   -   -
   Require                                ar    -   c   -   c   c   c
   Retry-After          404,413,480,486         -   o   o   o   o   o
                            500,503             -   o   o   o   o   o
                            600,603             -   o   o   o   o   o
   Route                       R          adr   c   c   c   c   c   c
   Server                      r                -   o   o   o   o   o
   Subject                     R                -   -   -   o   -   -
   Supported                   R                -   o   o   m*  o   o
   Supported                  2xx               -   o   o   m*  m*  o
   Timestamp                                    o   o   o   o   o   o
   To                        c(1)          r    m   m   m   m   m   m
   Unsupported                420               -   m   -   m   m   m
   User-Agent                                   o   o   o   o   o   o
   Via                         R          amr   m   m   m   m   m   m
   Via                        rc          dr    m   m   m   m   m   m
   Warning                     r                -   o   o   o   o   o
   WWW-Authenticate           401         ar    -   m   -   m   m   m
   WWW-Authenticate           407         ar    -   o   -   o   o   o

   Table 3: Summary of header fields, P--Z; (1): copied with possible
   addition of tag
```

示例：

```text
      Accept: application/sdp;level=1, application/x-private, text/html
```

## 20.2 Accept-Encoding

Accept-Encoding 头字段与 Accept 类似，但它限制响应中可接受的 content-coding `[H3.5]`。参见 `[H14.3]`。其在 SIP 中的语义与 `[H14.3]` 中定义的语义相同。

允许使用空的 Accept-Encoding 头字段，它等价于 `Accept-Encoding: identity`，即仅允许 identity 编码（表示不进行编码）。

若不存在 Accept-Encoding 头字段，服务器**应当**假定默认值为 `identity`。

这与 HTTP 的定义略有不同：HTTP 规定未出现该头字段时可使用任意编码，但优先选择 identity 编码。

示例：

```text
      Accept-Encoding: gzip
```

## 20.3 Accept-Language

Accept-Language 头字段用于请求中，指明响应中原因短语、会话描述或作为消息体承载的状态响应所偏好的语言。若不存在 Accept-Language 头字段，服务器**应当**假定客户端可接受所有语言。

Accept-Language 头字段遵循 `[H14.4]` 中定义的语法。基于 `"q"` 参数对语言排序的规则同样适用于 SIP。

示例：

```text
      Accept-Language: da, en-gb;q=0.8, en;q=0.7
```

## 20.4 Alert-Info

当出现在 INVITE 请求中时，Alert-Info 头字段为 UAS 指定一种替代振铃音。当出现在 180（Ringing）响应中时，Alert-Info 头字段为 UAC 指定一种替代回铃音。典型用法是代理插入该头字段以提供特色振铃业务。

Alert-Info 头字段可能引入安全风险。这些风险及处理方式在 Section 20.9（讨论 Call-Info 头字段）中一并讨论，因为二者风险相同。

此外，用户**应当**能够有选择地禁用该特性。这有助于防止不可信网元使用该头字段所造成的干扰。

示例：

```text
      Alert-Info: <http://www.example.com/sounds/moo.wav>
```

## 20.5 Allow

Allow 头字段列出生成该消息的 UA 所支持的方法集合。

当 Allow 头字段出现时，UA 理解的所有方法（包括 ACK 与 CANCEL）**必须**包含在 Allow 头字段的方法列表中。缺少 Allow 头字段**不得**被解释为发送该消息的 UA 不支持任何方法；相反，它意味着 UA 未提供关于其所支持方法的任何信息。

在对 OPTIONS 之外的其他方法的响应中提供 Allow 头字段可减少所需消息数量。

示例：

```text
      Allow: INVITE, ACK, OPTIONS, CANCEL, BYE
```

## 20.6 Authentication-Info

Authentication-Info 头字段用于借助 HTTP Digest 实现双向认证。对于已基于 Authorization 头字段通过摘要认证的请求，UAS **可以**在对其的 2xx 响应中包含该头字段。

其语法与语义遵循 RFC 2617 `[17]` 中的规定。

示例：

```text
      Authentication-Info: nextnonce="47364c23432d2e131a5fb210812c"
```

## 20.7 Authorization

Authorization 头字段包含 UA 的认证凭据。Section 22.2 概述 Authorization 头字段的用法，Section 22.4 描述其与 HTTP 认证一起使用时的语法与语义。

该头字段与 Proxy-Authorization 一同打破了关于多个头字段值的通用规则。尽管它不是以逗号分隔的列表，但同一头字段名称**可以**出现多次，且**不得**按 Section 7.3 描述的常规规则合并为单一头字段行。

在下面的示例中，Digest 参数周围没有引号：

```text
      Authorization: Digest username="Alice", realm="atlanta.com",
       nonce="84a4cc6f3082121f32b42a2187831a9e",
       response="7587245234b3434cc3412213e5f113a5432"
```

## 20.8 Call-ID

Call-ID 头字段唯一标识一次特定的邀请，或某个特定客户端的全部注册。单个多媒体会议可能产生多个具有不同 Call-ID 的呼叫，例如用户多次邀请同一参与者加入同一个（长时间运行的）会议。Call-ID 区分大小写，其比较就是逐字节比较。

Call-ID 头字段的紧凑形式为 `i`。

示例：

```text
      Call-ID: f81d4fae-7dec-11d0-a765-00a0c91e6bf6@biloxi.com
      i:f81d4fae-7dec-11d0-a765-00a0c91e6bf6@192.0.2.4
```

## 20.9 Call-Info

Call-Info 头字段提供关于主叫方或被叫方的附加信息，具体取决于它出现在请求还是响应中。URI 的用途由 `"purpose"` 参数描述。`"icon"` 参数指定适合作为主叫方或被叫方图标表示的图像；`"info"` 参数一般性地描述主叫方或被叫方，例如通过一个网页；`"card"` 参数提供名片，例如 vCard `[36]` 或 LDIF `[37]` 格式。可使用 IANA 及 Section 27 中的流程注册额外的 token。

使用 Call-Info 头字段可能带来安全风险。若被叫方获取了恶意主叫方提供的 URI，则可能面临显示不当或冒犯性内容、危险或非法内容等风险。因此，**推荐** UA 仅在能够验证生成该头字段之网元的真实性并信任该网元时，才渲染 Call-Info 头字段中的信息。该网元不必是对端 UA；代理也可以将该头字段插入请求中。

示例：

```text
   Call-Info: <http://wwww.example.com/alice/photo.jpg> ;purpose=icon,
     <http://www.example.com/alice/> ;purpose=info
```

## 20.10 Contact

Contact 头字段值提供一个 URI，其含义取决于它所在的请求或响应类型。

Contact 头字段值可包含显示名（display name）、带 URI 参数的 URI 以及头字段参数。

本文档定义 Contact 参数 `"q"` 与 `"expires"`。这些参数仅在 Contact 出现于 REGISTER 请求或响应、或 3xx 响应中时使用。其他规范可定义附加参数。

当头字段值包含显示名时，包括全部 URI 参数在内的 URI **必须**用 `"<"` 与 `">"` 括起。若不存在 `"<"` 与 `">"`，则 URI 之后的所有参数都是头字段参数，而非 URI 参数。显示名可以是 token，若需要更大的字符集，也可以是带引号的字符串。

即使 `"display-name"` 为空，只要 `"addr-spec"` 包含逗号、分号或问号，也**必须**使用 `"name-addr"` 形式。display-name 与 `"<"` 之间可以有也可以没有 LWS。

这些关于解析显示名、URI 与 URI 参数以及头字段参数的规则同样适用于 To 与 From 头字段。

- Contact 头字段的作用类似于 HTTP 中的 Location 头字段。但 HTTP 头字段只允许一个不加引号的地址。由于 URI 可包含逗号与分号作为保留字符，它们可能分别被误认为头字段或参数的分隔符。

Contact 头字段的紧凑形式为 `m`（取自 "moved"）。

示例：

```text
      Contact: "Mr. Watson" <sip:watson@worcester.bell-telephone.com>
         ;q=0.7; expires=3600,
         "Mr. Watson" <mailto:watson@bell-telephone.com> ;q=0.1
      m: <sips:bob@192.0.2.4>;expires=60
```

## 20.11 Content-Disposition

Content-Disposition 头字段描述消息体，或者对于 multipart 消息而言描述某个消息体部分，应如何被 UAC 或 UAS 解释。该 SIP 头字段扩展了 MIME 的 Content-Type（RFC 2183 `[18]`）。

SIP 为 Content-Disposition 头字段定义了若干新的 `"disposition-type"`。值 `"session"` 表示该消息体部分描述一个会话，可用于呼叫或早期（呼叫前）媒体。值 `"render"` 表示该消息体部分应当向用户显示或以其他方式呈现。注意，这里使用 `"render"` 而非 `"inline"`，是为了避免让人误以为 MIME 消息体是作为整条消息呈现的一部分而显示（因为 SIP 消息的 MIME 消息体通常并不向用户显示）。为保持向后兼容，若缺少 Content-Disposition 头字段，服务器**应当**假定 Content-Type 为 `application/sdp` 的消息体具有 `"session"` 处置类型，而其他内容类型为 `"render"`。

处置类型 `"icon"` 表示该消息体部分包含适合作为主叫方或被叫方图标表示的图像，UA 可在收到消息时作为信息性内容呈现，或在对话期间持续呈现。值 `"alert"` 表示该消息体部分包含应当被 UA 呈现的信息（例如音频片段），以试图提醒用户收到请求，通常是发起对话的请求；此类提醒消息体例如可在发送 180 Ringing 临时响应之后作为电话呼叫的振铃音呈现。

任何向用户呈现内容的 `"disposition-type"` 的 MIME 消息体，都只应在消息经过正确认证后处理。

处理参数 `handling-param` 描述 UAS 收到内容类型或处置类型无法理解的消息体时应如何反应。该参数定义了 `"optional"` 与 `"required"` 两个值。若缺少 handling 参数，**应当**假定值为 `"required"`。handling 参数见 RFC 3204 `[19]` 描述。

若缺少该头字段，则由 MIME 类型决定默认内容处置；若 MIME 类型也未给出，则假定为 `"render"`。

示例：

```text
      Content-Disposition: session
```

## 20.12 Content-Encoding

Content-Encoding 头字段用作 `"media-type"` 的修饰符。当该字段出现时，其值指明对 entity-body 施加了哪些附加内容编码，因而为获得 Content-Type 头字段所引用的 media-type **必须**施加哪些解码机制。Content-Encoding 主要用于允许对消息体进行压缩，而不丢失其底层媒体类型的标识。

若对某个 entity-body 施加了多种编码，则内容编码**必须**按施加顺序列出。

所有 content-coding 值均不区分大小写。IANA 充当 content-coding 值 token 的注册机构。content-coding 的语法定义见 `[H3.5]`。

客户端**可以**对请求中的消息体应用内容编码。服务器**可以**对响应中的消息体应用内容编码。服务器**必须**仅使用请求中 Accept-Encoding 头字段列出的编码。

Content-Encoding 头字段的紧凑形式为 `e`。示例：

```text
      Content-Encoding: gzip
      e: tar
```

## 20.13 Content-Language

参见 `[H14.12]`。示例：

```text
      Content-Language: fr
```

## 20.14 Content-Length

Content-Length 头字段以十进制八位组数指明发送给接收方的 message-body 的大小。无论实体的媒体类型为何，应用程序**应当**使用该字段指明待传输 message-body 的大小。若使用基于流的协议（如 TCP）作为传输，则**必须**使用该头字段。

message-body 的大小不包括分隔头字段与消息体的 CRLF。任何大于或等于零的 Content-Length 都是有效值。若消息中不存在消息体，则 Content-Length 头字段值**必须**设为零。

- 允许省略 Content-Length 可简化类似 CGI 的动态生成响应脚本的编写。

该头字段的紧凑形式为 `l`。

示例：

```text
      Content-Length: 349
      l: 173
```

## 20.15 Content-Type

Content-Type 头字段指明发送给接收方的 message-body 的媒体类型。`"media-type"` 元素定义于 `[H3.7]`。若消息体非空，则**必须**存在 Content-Type 头字段。若消息体为空但存在 Content-Type 头字段，则表示该特定类型的消息体长度为零（例如空音频文件）。

该头字段的紧凑形式为 `c`。

示例：

```text
      Content-Type: application/sdp
      c: text/html; charset=ISO-8859-4
```

## 20.16 CSeq

请求中的 CSeq 头字段包含一个十进制序列号与请求方法。该序列号**必须**可表示为 32 位无符号整数。CSeq 中的方法部分区分大小写。CSeq 头字段用于为对话内的事务排序、提供唯一标识事务的手段，以及区分新请求与请求重传。若两个 CSeq 头字段的序列号与请求方法均相同，则认为二者相等。示例：

```text
      CSeq: 4711 INVITE
```

## 20.17 Date

Date 头字段包含日期与时间。与 HTTP/1.1 不同，SIP 仅支持最新的 RFC 1123 `[20]` 日期格式。与 `[H3.3]` 中一样，SIP 将 SIP-date 中的时区限制为 `"GMT"`，而 RFC 1123 允许任意时区。RFC 1123 日期区分大小写。

Date 头字段反映请求或响应首次发送的时间。

- 没有电池供电时钟的简单终端系统可利用 Date 头字段获得当前时间概念。然而，在其 GMT 形式下，客户端需要知道自身相对 GMT 的时差。

示例：

```text
      Date: Sat, 13 Nov 2010 23:29:00 GMT
```

## 20.18 Error-Info

Error-Info 头字段提供指向关于错误状态响应之附加信息的指针。

- SIP UAC 的用户界面能力各不相同：从 PC 软客户端上的弹出窗口与音频，到「黑」电话或通过网关连接的端点上的纯音频。Error-Info 头字段不必强迫生成错误的服务器在「发送带详细原因短语的错误状态码」与「播放录音」之间二选一，而是允许两者同时发送。随后由 UAC 选择向主叫方呈现哪种错误提示。

UAC **可以**将 Error-Info 头字段中的 SIP 或 SIPS URI 视作重定向中的 Contact 并生成新的 INVITE，从而建立一段录音通告会话。非 SIP URI **可以**直接呈现给用户。

示例：

```text
      SIP/2.0 404 The number you have dialed is not in service
      Error-Info: <sip:not-in-service-recording@atlanta.com>
```

## 20.19 Expires

Expires 头字段给出消息（或内容）过期前的相对时间。

其确切含义取决于具体方法。

INVITE 中的过期时间不影响由该邀请可能建立的实际会话的持续时间。不过，会话描述协议可能提供表达会话时长限制的能力。

该字段的值为 0 到 `(2**32)-1` 之间的整数秒数（十进制），自收到请求时起算。

示例：

```text
      Expires: 5
```

## 20.20 From

From 头字段指明请求的发起方。这可能与对话的发起方不同。由被叫方发送给主叫方的请求，其 From 头字段使用被叫方的地址。

可选的 `"display-name"` 用于供人工用户界面呈现。若需隐藏客户端身份，系统**应当**使用显示名 `"Anonymous"`。即使 `"display-name"` 为空，只要 `"addr-spec"` 包含逗号、问号或分号，也**必须**使用 `"name-addr"` 形式。语法问题见 Section 7.3.1 讨论。

若两个 From 头字段的 URI 匹配且参数匹配，则二者等价。比较时忽略仅出现于其中一个头字段的扩展参数。这意味着显示名以及尖括号的有无不影响匹配。

解析显示名、URI 与 URI 参数以及头字段参数的规则见 Section 20.10。

From 头字段的紧凑形式为 `f`。

示例：

```text
      From: "A. G. Bell" <sip:agb@bell-telephone.com> ;tag=a48s
      From: sip:+12125551212@server.phone2net.com;tag=887s
      f: Anonymous <sip:c8oqz84zk7z@privacy.org>;tag=hyh8
```

## 20.21 In-Reply-To

In-Reply-To 头字段列举该呼叫所引用或回应的 Call-ID。这些 Call-ID 可能此前已由客户端缓存，随后在回拨中放入该头字段。

- 这使自动呼叫分配系统能够将回拨路由至首个呼叫的发起方。这也使被叫方能够过滤呼叫，仅接受针对其自身发起呼叫的回拨。该字段不能替代请求认证。

示例：

```text
      In-Reply-To: 70710@saturn.bell-tel.com, 17320@saturn.bell-tel.com
```

## 20.22 Max-Forwards

Max-Forwards 头字段**必须**与任何 SIP 方法一起使用，以限制可将请求转发至下一下游服务器的代理或网关数量。当客户端试图追踪一条似乎在中间某处失效或出现环路的请求链时，该字段也很有用。

Max-Forwards 值为 0–255 范围内的整数，表示该请求消息还允许被转发的剩余次数。每个转发该请求的服务器都会将此计数减一。推荐初始值为 70。

无法以其他方式保证环路检测的网元**应当**插入该头字段。例如，B2BUA **应当**插入 Max-Forwards 头字段。

示例：

```text
      Max-Forwards: 6
```

## 20.23 Min-Expires

Min-Expires 头字段传达该服务器所管理的软状态元素支持的最小刷新间隔。这包括由注册服务器存储的 Contact 头字段。该头字段包含 0 到 `(2**32)-1` 之间的十进制整数秒数。其在 423（Interval Too Brief）响应中的用法见 Section 10.2.8、10.3 与 21.4.17。

示例：

```text
      Min-Expires: 60
```

## 20.24 MIME-Version

参见 `[H19.4.1]`。

示例：

```text
      MIME-Version: 1.0
```

## 20.25 Organization

Organization 头字段传达发出请求或响应的 SIP 网元所属组织的名称。

- 客户端软件**可以**使用该字段过滤呼叫。

示例：

```text
      Organization: Boxes by Bob
```

## 20.26 Priority

Priority 头字段指明客户端所感知的请求紧急程度。Priority 头字段描述该 SIP 请求对接收方人工用户或其代理而言应具有的优先级。例如，它可纳入呼叫路由与接听决策的考量。对于这些决策，不含 Priority 头字段的消息**应当**被视为指定了 `"normal"` 优先级。Priority 头字段不影响通信资源的使用，例如路由器中的数据包转发优先级或 PSTN 网关中的电路接入。该头字段可取 `"non-urgent"`、`"normal"`、`"urgent"` 与 `"emergency"`，但其他规范可定义额外取值。**推荐**仅在生命、肢体或财产面临迫在眉睫的危险时才使用 `"emergency"` 值。除此之外，本规范未为该头字段定义其他语义。

- 这些值取自 RFC 2076 `[38]`，并增加了 `"emergency"`。

示例：

```text
      Subject: A tornado is heading our way!
      Priority: emergency
```

或

```text
      Subject: Weekend plans
      Priority: non-urgent
```

## 20.27 Proxy-Authenticate

Proxy-Authenticate 头字段值包含一个认证质询（authentication challenge）。

该头字段的用法定义于 `[H14.33]`。更多细节见 Section 22.3。

示例：

```text
      Proxy-Authenticate: Digest realm="atlanta.com",
       domain="sip:ss1.carrier.com", qop="auth",
       nonce="f84f1cec41e6cbe5aea9c8e88d359",
       opaque="", stale=FALSE, algorithm=MD5
```

## 20.28 Proxy-Authorization

Proxy-Authorization 头字段允许客户端向要求认证的代理标识自身（或其用户）。Proxy-Authorization 字段值由凭据组成，其中包含用户代理针对该代理和/或所请求资源所属 realm 的认证信息。

该头字段的用法定义见 Section 22.3。

该头字段与 Authorization 一同打破了关于多个同名头字段的通用规则。尽管不是以逗号分隔的列表，但此头字段名称**可以**出现多次，且**不得**按 Section 7.3.1 描述的常规规则合并为单一头字段行。

示例：

```text
   Proxy-Authorization: Digest username="Alice", realm="atlanta.com",
      nonce="c60f3082ee1212b402a21831ae",
      response="245f23415f11432b3434341c022"
```

## 20.29 Proxy-Require

Proxy-Require 头字段用于指明代理必须支持的、对代理敏感的特性。关于该消息机制的更多细节及用法示例见 Section 20.32。

示例：

```text
      Proxy-Require: foo
```

## 20.30 Record-Route

Record-Route 头字段由代理插入请求中，以强制对话中的后续请求经由该代理路由。

其与 Route 头字段配合使用的示例见 Sections 16.12.1。

示例：

```text
      Record-Route: <sip:server10.biloxi.com;lr>,
                    <sip:bigbox3.site3.atlanta.com;lr>
```

## 20.31 Reply-To

Reply-To 头字段包含一个逻辑回拨 URI，它可与 From 头字段不同。例如，该 URI **可以**用于回拨未接呼叫或未建立的会话。若用户希望保持匿名，则**应当**从请求中省略该头字段，或以不泄露任何隐私信息的方式填充它。

即使 `"display-name"` 为空，只要 `"addr-spec"` 包含逗号、问号或分号，也**必须**使用 `"name-addr"` 形式。语法问题见 Section 7.3.1 讨论。

示例：

```text
      Reply-To: Bob <sip:bob@biloxi.com>
```

## 20.32 Require

Require 头字段由 UAC 用于告知 UAS：为处理该请求，UAC 期望 UAS 支持哪些选项。尽管该头字段为可选头字段，但只要出现，就**不得**忽略 Require。

Require 头字段包含 option tag 列表，见 Section 19.2 描述。每个 option tag 定义一个处理请求时**必须**理解的 SIP 扩展。它通常用于表明需要理解一组特定的扩展头字段。遵循本规范的 UAC **必须**仅包含与标准跟踪 RFC 相对应的 option tag。

示例：

```text
      Require: 100rel
```

## 20.33 Retry-After

Retry-After 头字段可与 500（Server Internal Error）或 503（Service Unavailable）响应配合使用，指明预期该服务对请求客户端不可用的时长；也可与 404（Not Found）、413（Request Entity Too Large）、480（Temporarily Unavailable）、486（Busy Here）、600（Busy）或 603（Decline）响应配合使用，指明被叫方预期何时可再次接通。该字段的值为响应时刻之后的正整数秒数（十进制）。

可选的注释可用于提供关于回拨时间的附加信息。可选的 `"duration"` 参数指明自初始可用时刻起被叫方可被接通的时长。若未给出 duration 参数，则假定服务无限期可用。

示例：

```text
      Retry-After: 18000;duration=3600
      Retry-After: 120 (I'm in a meeting)
```

## 20.34 Route

Route 头字段用于强制请求经由所列的一组代理路由。Route 头字段的用法示例见 Section 16.12.1。

示例：

```text
      Route: <sip:bigbox3.site3.atlanta.com;lr>,
             <sip:server10.biloxi.com;lr>
```

## 20.35 Server

Server 头字段包含关于 UAS 用于处理该请求的软件的信息。

暴露服务器的具体软件版本可能使服务器更容易遭受针对已知安全漏洞软件的攻击。实现者**应当**将 Server 头字段设为可配置选项。

示例：

```text
      Server: HomeServer v2
```

## 20.36 Subject

Subject 头字段提供呼叫的摘要或性质说明，从而无需解析会话描述即可进行呼叫过滤。会话描述不必使用与邀请相同的主题指示。

Subject 头字段的紧凑形式为 `s`。

示例：

```text
      Subject: Need more boxes
      s: Tech Support
```

## 20.37 Supported

Supported 头字段列举 UAC 或 UAS 支持的全部扩展。

Supported 头字段包含 UAC 或 UAS 理解的 option tag 列表（见 Section 19.2）。遵循本规范的 UA **必须**仅包含与标准跟踪 RFC 相对应的 option tag。若为空，则表示不支持任何扩展。

Supported 头字段的紧凑形式为 `k`。

示例：

```text
      Supported: 100rel
```

## 20.38 Timestamp

Timestamp 头字段描述 UAC 向 UAS 发送请求的时间。

关于如何生成对包含该头字段之请求的响应，详见 Section 8.2.6。尽管此处未定义使用该头字段的规范性行为，但它允许扩展或 SIP 应用获取 RTT（往返时间）估计值。

示例：

```text
      Timestamp: 54
```

## 20.39 To

To 头字段指明请求的逻辑接收方。

可选的 `"display-name"` 用于供人工用户界面呈现。`"tag"` 参数作为对话标识的通用机制。

`"tag"` 参数的细节见 Section 19.3。

To 头字段的相等性比较与 From 头字段的比较相同。解析显示名、URI 与 URI 参数以及头字段参数的规则见 Section 20.10。

To 头字段的紧凑形式为 `t`。

以下为有效的 To 头字段示例：

```text
      To: The Operator <sip:operator@cs.columbia.edu>;tag=287447
      t: sip:+12125551212@server.phone2net.com
```

## 20.40 Unsupported

Unsupported 头字段列出 UAS 不支持的特性。其动机见 Section 20.32。

示例：

```text
      Unsupported: foo
```

## 20.41 User-Agent

User-Agent 头字段包含关于发起请求的 UAC 的信息。该头字段的语义定义于 `[H14.43]`。

暴露用户代理的具体软件版本可能使用户代理更容易遭受针对已知安全漏洞软件的攻击。实现者**应当**将 User-Agent 头字段设为可配置选项。

示例：

```text
      User-Agent: Softphone Beta1.5
```

## 20.42 Via

Via 头字段指明请求迄今所经过的路径，并指明路由响应时应遵循的路径。Via 头字段值中的 branch ID 参数充当事务标识符，供代理检测环路。

Via 头字段值包含发送消息所用的传输协议、客户端的主机名或网络地址，以及可能包含其希望接收响应的端口号。Via 头字段值还可包含 `"maddr"`、`"ttl"`、`"received"` 与 `"branch"` 等参数，其含义与用法见其他章节。对于遵循本规范的实现，branch 参数的值**必须**以 magic cookie `"z9hG4bK"` 开头，见 Section 8.1.1.7 讨论。

此处定义的传输协议为 `"UDP"`、`"TCP"`、`"TLS"` 与 `"SCTP"`。`"TLS"` 表示基于 TCP 的 TLS。当请求发往 SIPS URI 时，协议仍指示 `"SIP"`，而传输协议为 TLS。

```text
Via: SIP/2.0/UDP erlang.bell-telephone.com:5060;branch=z9hG4bK87asdks7
Via: SIP/2.0/UDP 192.0.2.1:5060 ;received=192.0.2.207
     ;branch=z9hG4bK77asjd
```

Via 头字段的紧凑形式为 `v`。

在此示例中，消息来自一个具有 `192.0.2.1` 与 `192.0.2.207` 两个地址的多宿主主机。发送方猜错了将使用的网络接口。`erlang.bell-telephone.com` 注意到这一不匹配，于是在上一跳的 Via 头字段值中添加了一个参数，填入数据包实际发出的地址。

主机名或网络地址与端口号不必遵循 SIP URI 语法。具体而言，`":"` 或 `"/"` 两侧允许出现 LWS，如下所示：

```text
      Via: SIP / 2.0 / UDP first.example.com: 4000;ttl=16
        ;maddr=224.2.0.1 ;branch=z9hG4bKa7c6a8dlze.1
```

尽管本规范强制要求所有请求中都必须包含 branch 参数，但该头字段的 BNF 表明它是可选的。这允许与 RFC 2543 网元互操作，后者不必插入 branch 参数。

若两个 Via 头字段的 sent-protocol 与 sent-by 字段相等、参数集合相同且所有参数值相等，则二者相等。

## 20.43 Warning

Warning 头字段用于承载关于响应状态的附加信息。Warning 头字段值随响应发送，包含三位十进制警告码、主机名与警告文本。

`"warn-text"` **应当**使用最可能被接收响应的自然人用户理解的自然语言。这一判断可基于任何可得信息，例如用户所处位置、请求中的 Accept-Language 字段或响应中的 Content-Language 字段。默认语言为 `i-default` `[21]`。

当前定义的 `"warn-code"` 如下，附有推荐的英文 warn-text 及其含义说明。这些警告描述由会话描述引发的失败。以 `"3"` 开头的警告码首位数字表示 SIP 专有警告：300–329 保留用于指示会话描述中关键字的问题；330–339 为与会话描述所请求的基本网络服务相关的警告；370–379 为与会话描述所请求的定量 QoS 参数相关的警告；390–399 为不属于上述类别的杂项警告。

- 300 Incompatible network protocol（不兼容的网络协议）：会话描述中包含的一个或多个网络协议不可用。
- 301 Incompatible network address formats（不兼容的网络地址格式）：会话描述中包含的一种或多种网络地址格式不可用。
- 302 Incompatible transport protocol（不兼容的传输协议）：会话描述中描述的一个或多个传输协议不可用。
- 303 Incompatible bandwidth units（不兼容的带宽单位）：会话描述中包含的一个或多个带宽计量单位无法理解。
- 304 Media type not available（媒体类型不可用）：会话描述中包含的一种或多种媒体类型不可用。
- 305 Incompatible media format（不兼容的媒体格式）：会话描述中包含的一种或多种媒体格式不可用。
- 306 Attribute not understood（无法理解的属性）：不支持会话描述中的一个或多个媒体属性。
- 307 Session description parameter not understood（无法理解的会话描述参数）：除上述之外的某个参数无法理解。
- 330 Multicast not available（组播不可用）：用户所在站点不支持组播。
- 331 Unicast not available（单播不可用）：用户所在站点不支持单播通信（通常由于存在防火墙）。
- 370 Insufficient bandwidth（带宽不足）：会话描述中指定或媒体所要求的带宽超过已知可用带宽。
- 399 Miscellaneous warning（杂项警告）：警告文本可包含任意信息，供呈现给自然人用户或记入日志。收到此警告的系统**不得**采取任何自动化动作。

```text
             1xx and 2xx have been taken by HTTP/1.1.
```

附加 `"warn-code"` 可通过 Section 27.2 定义的 IANA 流程定义。

示例：

```text
      Warning: 307 isi.edu "Session parameter 'foo' not understood"
      Warning: 301 isi.edu "Incompatible network address type 'E.164'"
```

## 20.44 WWW-Authenticate

WWW-Authenticate 头字段值包含一个认证质询。更多用法细节见 Section 22.2。

示例：

```text
      WWW-Authenticate: Digest realm="atlanta.com",
        domain="sip:boxesbybob.com", qop="auth",
        nonce="f84f1cec41e6cbe5aea9c8e88d359",
        opaque="", stale=FALSE, algorithm=MD5
```

# 21 响应码

响应码与 HTTP/1.1 响应码保持一致并加以扩展。并非所有 HTTP/1.1 响应码都适用，此处仅列出适用的响应码。**不建议**使用其他 HTTP/1.1 响应码。此外，SIP 定义了新的类别 `6xx`。

## 21.1 临时响应 1xx

临时响应（也称信息性响应）指示所联系的服务器正在执行进一步操作，尚未给出确切响应。若服务器预计需要超过 200 ms 才能获得最终响应，则发送 1xx 响应。注意，1xx 响应不进行可靠传输，它们从不会导致客户端发送 ACK。临时（1xx）响应**可以**包含消息体，包括会话描述。

### 21.1.1 100 Trying

该响应指示下一跳服务器已收到请求，并且正在代表该呼叫执行某种未指明的操作（例如正在查询数据库）。与所有其他临时响应一样，该响应会停止 UAC 对 INVITE 的重传。`100 (Trying)` 响应与其他临时响应的不同之处在于：有状态代理绝不会将其向上游转发。

### 21.1.2 180 Ringing

收到 INVITE 的 UA 正在尝试提醒用户。该响应**可以**用于启动本地回铃音。

### 21.1.3 181 Call Is Being Forwarded

服务器**可以**使用该状态码指示呼叫正被转发至另一组目的地。

### 21.1.4 182 Queued

被叫方暂时不可用，但服务器已决定将该呼叫排队而非拒绝。当被叫方变为可用时，将返回相应的最终状态响应。原因短语**可以**给出关于呼叫状态的更多细节，例如 `"5 calls queued; expected waiting time is 15 minutes"`。服务器**可以**发出多个 `182 (Queued)` 响应，以向主叫方更新排队呼叫的状态。

### 21.1.5 183 Session Progress

`183 (Session Progress)` 响应用于传达未被其他类别涵盖的呼叫进展信息。**可以**使用 Reason-Phrase、头字段或消息体传达关于呼叫进展的更多细节。

## 21.2 成功响应 2xx

请求已成功。

### 21.2.1 200 OK

请求已成功。随响应返回的信息取决于请求中使用的方法。

## 21.3 重定向 3xx

3xx 响应给出关于用户新位置的信息，或关于可能满足该呼叫的替代服务的信息。

### 21.3.1 300 Multiple Choices

请求中的地址解析为多个选项，每个选项各有其特定位置，用户（或 UA）可以选择一个偏好的通信端点并将请求重定向至该位置。

若 Accept 请求头字段允许，响应**可以**包含消息体，其中列出资源特征与位置列表，供用户或 UA 从中选择最合适的一项。但尚未为该消息体定义 MIME 类型。

这些选项**应当**同时列为 Contact 字段（Section 20.10）。与 HTTP 不同，SIP 响应**可以**包含多个 Contact 字段，或一个 Contact 字段中的地址列表。UA **可以**使用 Contact 头字段值进行自动重定向，也**可以**要求用户确认选择。但本规范未为此类自动选择定义任何标准。

- 当被叫方可在多个不同位置接通，且服务器不能或不想代理该请求时，适合使用该状态响应。

### 21.3.2 301 Moved Permanently

在 Request-URI 所指地址处已无法找到该用户，请求客户端**应当**改用 Contact 头字段（Section 20.10）给出的新地址重试。请求方**应当**使用此新值更新所有本地目录、通讯录与用户位置缓存，并将后续请求重定向至所列地址。

### 21.3.3 302 Moved Temporarily

请求客户端**应当**改用 Contact 头字段（Section 20.10）给出的新地址重试请求。新请求的 Request-URI 使用响应中 Contact 头字段的值。

Contact URI 的有效期可通过 Expires（Section 20.19）头字段或 Contact 头字段中的 `expires` 参数指明。代理与 UA **可以**在过期时间内缓存该 URI。若没有显式过期时间，则该地址仅对本次递归有效，且**不得**为后续事务缓存。

若从 Contact 头字段缓存的 URI 失效，则**可以**再尝试一次被重定向请求中的 Request-URI。

- 临时 URI 可能比过期时间更早失效，且可能有新的临时 URI 可用。

### 21.3.4 305 Use Proxy

**必须**通过 Contact 字段给出的代理访问所请求的资源。Contact 字段给出该代理的 URI。接收方应经该代理重复此单一请求。`305 (Use Proxy)` 响应**必须**仅由 UAS 生成。

### 21.3.5 380 Alternative Service

呼叫未成功，但存在可能的替代服务。

替代服务在响应的消息体中描述。此处未定义此类消息体的格式，可能成为未来标准化的主题。

## 21.4 请求失败 4xx

4xx 响应是来自特定服务器的明确失败响应。客户端**不建议**未经修改（例如添加适当的授权信息）就重试同一请求。然而，向另一服务器发送同一请求则可能成功。

### 21.4.1 400 Bad Request

由于语法格式错误，无法理解该请求。Reason-Phrase **应当**更详细地指出语法问题，例如 `"Missing Call-ID header field"`。

### 21.4.2 401 Unauthorized

该请求需要用户认证。该响应由 UAS 与注册服务器发出，而 `407 (Proxy Authentication Required)` 由代理服务器使用。

### 21.4.3 402 Payment Required

保留供将来使用。

### 21.4.4 403 Forbidden

服务器理解了请求，但拒绝执行。认证无济于事，**不建议**重复该请求。

### 21.4.5 404 Not Found

服务器掌握确切信息：Request-URI 所指定域中不存在该用户。若 Request-URI 中的域与请求接收方所处理的任何域均不匹配，也返回此状态。

### 21.4.6 405 Method Not Allowed

Request-Line 中指定的方法可被理解，但不允许用于 Request-URI 所标识的地址。

响应**必须**包含 Allow 头字段，其中列出该地址的有效方法列表。

### 21.4.7 406 Not Acceptable

请求所标识的资源仅能生成内容特征不符合请求中 Accept 头字段的响应实体。

### 21.4.8 407 Proxy Authentication Required

该状态码与 `401 (Unauthorized)` 类似，但指示客户端**必须**先向代理认证自身。SIP 接入认证见 Sections 26 与 22.3 说明。

该状态码可用于这样的应用场景：需要对通信信道（例如电话网关）的接入而非被叫方进行认证。

### 21.4.9 408 Request Timeout

服务器未能在适当时间内生成响应，例如未能及时确定用户位置。客户端**可以**在以后任何时刻未经修改地重复该请求。

### 21.4.10 410 Gone

所请求的资源在服务器上已不再可用，且未知转发地址。该状况应被视为永久性的。若服务器不知道、或无法确定该状况是否永久，则**应当**改用状态码 `404 (Not Found)`。

### 21.4.11 413 Request Entity Too Large

服务器拒绝处理该请求，因为请求 entity-body 超出服务器愿意或能够处理的范围。服务器**可以**关闭连接以阻止客户端继续发送请求。

若该状况为临时性的，服务器**应当**包含 Retry-After 头字段，以指明这是临时状况以及客户端**可以**在何时之后重试。

### 21.4.12 414 Request-URI Too Long

服务器拒绝服务该请求，因为 Request-URI 长于服务器愿意解释的长度。

### 21.4.13 415 Unsupported Media Type

服务器拒绝服务该请求，因为请求的消息体采用了服务器针对所请求方法不支持的格式。根据内容的具体问题，服务器**必须**使用 Accept、Accept-Encoding 或 Accept-Language 头字段返回可接受的格式列表。UAC 对该响应的处理见 Section 8.1.3.5。

### 21.4.14 416 Unsupported URI Scheme

服务器无法处理该请求，因为 Request-URI 中 URI 的 scheme 对服务器而言未知。客户端对该响应的处理见 Section 8.1.3.5。

### 21.4.15 420 Bad Extension

服务器无法理解 Proxy-Require（Section 20.29）或 Require（Section 20.32）头字段中指定的协议扩展。服务器**必须**在响应的 Unsupported 头字段中包含不受支持的扩展列表。UAC 对该响应的处理见 Section 8.1.3.5。

### 21.4.16 421 Extension Required

UAS 需要某个特定扩展来处理请求，但该扩展未列于请求的 Supported 头字段中。带此状态码的响应**必须**包含 Require 头字段，列出所需扩展。

除非确实无法向客户端提供任何有用服务，否则 UAS **不建议**使用该响应。相反，若请求的 Supported 头字段中未列出某一期望扩展，服务器**应当**使用基线 SIP 能力以及客户端支持的任何扩展来处理该请求。

### 21.4.17 423 Interval Too Brief

服务器拒绝该请求，因为请求所刷新的资源的过期时间过短。注册服务器可使用该响应拒绝 Contact 头字段过期时间过小的注册。该响应的用法及相关 Min-Expires 头字段见 Sections 10.2.8、10.3 与 20.23。

### 21.4.18 480 Temporarily Unavailable

已成功联系到被叫方的终端系统，但被叫方当前不可用（例如未登录、已登录但处于无法与被叫方通信的状态，或已启用「请勿打扰」功能）。响应**可以**在 Retry-After 头字段中指示更适合呼叫的时间。该用户也可能在其他位置可用（此服务器并不知情）。原因短语**应当**更精确地指出被叫方不可用的原因，且该值**应当**可由 UA 设置。状态码 `486 (Busy Here)` **可以**用于更精确地指示呼叫失败的特定原因。

当重定向服务器或代理服务器识别出 Request-URI 所标识的用户，但当前没有该用户的有效转发位置时，也返回此状态。

### 21.4.19 481 Call/Transaction Does Not Exist

该状态指示 UAS 收到的请求与任何现有对话或事务均不匹配。

### 21.4.20 482 Loop Detected

服务器检测到环路（Section 16.3 第 4 项）。

### 21.4.21 483 Too Many Hops

服务器收到一个请求，其 Max-Forwards（Section 20.22）头字段值为零。

### 21.4.22 484 Address Incomplete

服务器收到的请求其 Request-URI 不完整。**应当**在原因短语中提供附加信息。

- 该状态码允许重叠拨号（overlapped dialing）。在重叠拨号中，客户端不知道拨号字符串的长度，它发送长度递增的字符串，提示用户输入更多内容，直到不再收到 `484 (Address Incomplete)` 状态响应。

### 21.4.23 485 Ambiguous

Request-URI 存在歧义。响应**可以**在 Contact 头字段中列出可能的无歧义地址列表。暴露这些备选地址可能侵犯用户或组织的隐私。必须能够将服务器配置为：对存在歧义的 Request-URI 返回 `404 (Not Found)` 状态，或抑制可选地址的列举。

对 Request-URI 为 `sip:lee@example.com` 之请求的响应示例：

```text
      SIP/2.0 485 Ambiguous
      Contact: Carol Lee <sip:carol.lee@example.com>
      Contact: Ping Lee <sip:p.lee@example.com>
      Contact: Lee M. Foote <sips:lee.foote@example.com>
```

- 某些电子邮件与语音邮件系统提供此功能。之所以使用独立于 3xx 的状态码，是因为语义不同：对于 300，假定这些选项将联系到同一人或同一服务；自动选择或顺序查找对 3xx 响应有意义，而 `485 (Ambiguous)` 响应则需要用户介入。

### 21.4.24 486 Busy Here

已成功联系到被叫方的终端系统，但被叫方当前不愿或无法在该终端系统接听更多呼叫。响应**可以**在 Retry-After 头字段中指示更适合呼叫的时间。该用户也可能在其他位置可用，例如通过语音邮件服务。若客户端知道没有其他终端系统能够接听该呼叫，则**应当**使用状态 `600 (Busy Everywhere)`。

### 21.4.25 487 Request Terminated

该请求被 BYE 或 CANCEL 请求终止。对于 CANCEL 请求本身，绝不返回此响应。

### 21.4.26 488 Not Acceptable Here

该响应与 `606 (Not Acceptable)` 含义相同，但仅适用于 Request-URI 所指向的特定资源，且请求在其他位置可能成功。

响应中**可以**包含描述媒体能力的消息体，其格式依据 INVITE 中的 Accept 头字段（若不存在则为 `application/sdp`），与对 OPTIONS 请求的 `200 (OK)` 响应中的消息体相同。

### 21.4.27 491 Request Pending

UAS 收到该请求时，同一对话内尚有一个待处理请求。Section 14.2 描述如何处理此类「冲突（glare）」情形。

### 21.4.28 493 Undecipherable

UAS 收到的请求包含一个加密的 MIME 消息体，而接收方不拥有或不愿提供相应的解密密钥。该响应**可以**携带单个消息体，内含应用于加密发往此 UA 之 MIME 消息体的适当公钥。该响应码的用法细节见 Section 23.2。

## 21.5 服务器失败 5xx

5xx 响应是服务器自身出错时给出的失败响应。

### 21.5.1 500 Server Internal Error

服务器遇到意外状况，导致无法完成请求。客户端**可以**显示具体错误状况，并**可以**在数秒后重试请求。

若该状况为临时性的，服务器**可以**通过 Retry-After 头字段指明客户端何时可重试请求。

### 21.5.2 501 Not Implemented

服务器不支持完成该请求所需的功能。当 UAS 不识别请求方法且无法为任何用户支持该方法时，适合返回此响应。（代理无论方法为何都会转发所有请求。）注意，当服务器识别请求方法但不允许或不支持该方法时，应发送 `405 (Method Not Allowed)`。

### 21.5.3 502 Bad Gateway

服务器在充当网关或代理时，从其为尝试完成请求所访问的下游服务器收到无效响应。

### 21.5.4 503 Service Unavailable

由于服务器临时过载或维护，暂时无法处理该请求。服务器**可以**在 Retry-After 头字段中指明客户端应何时重试请求。若未给出 Retry-After，客户端**必须**按收到 `500 (Server Internal Error)` 响应来行动。

收到 `503 (Service Unavailable)` 的客户端（代理或 UAC）**应当**尝试将请求转发至备用服务器。若存在 Retry-After 头字段，则在其中指定的时长内**不建议**向该服务器转发任何其他请求。

服务器**可以**拒绝连接或丢弃请求，而不以 `503 (Service Unavailable)` 响应。

### 21.5.5 504 Server Time-out

服务器未从其为处理请求所访问的外部服务器及时收到响应。若上游服务器在 Expires 头字段指定的时间内未给出响应，则**应当**改用 `408 (Request Timeout)`。

### 21.5.6 505 Version Not Supported

服务器不支持或拒绝支持请求中使用的 SIP 协议版本。服务器借此表明，除返回此错误消息外，它无法或不愿使用与客户端相同的主版本来完成请求。

### 21.5.7 513 Message Too Large

由于消息长度超出其处理能力，服务器无法处理该请求。

## 21.6 全局失败 6xx

6xx 响应指示服务器掌握关于某个特定用户的确切信息，而非仅针对 Request-URI 所指的那个特定实例。

### 21.6.1 600 Busy Everywhere

已成功联系到被叫方的终端系统，但被叫方正忙且此时不愿接听该呼叫。响应**可以**在 Retry-After 头字段中指明更适合呼叫的时间。若被叫方不愿透露拒绝呼叫的原因，则改用状态码 `603 (Decline)`。仅当客户端知道没有其他端点（例如语音邮件系统）会应答该请求时，才返回此状态响应。否则应返回 `486 (Busy Here)`。

### 21.6.2 603 Decline

已成功联系到被叫方的设备，但用户明确不愿或无法参与。响应**可以**在 Retry-After 头字段中指明更适合呼叫的时间。仅当客户端知道没有其他端点会应答该请求时，才返回此状态响应。

### 21.6.3 604 Does Not Exist Anywhere

服务器掌握权威信息：Request-URI 所指的用户在任何地方都不存在。

### 21.6.4 606 Not Acceptable

已成功联系到用户的代理，但会话描述的某些方面（例如所请求的媒体、带宽或寻址方式）不可接受。

`606 (Not Acceptable)` 响应表示用户希望通信，但无法充分支持所描述的会话。`606 (Not Acceptable)` 响应**可以**在 Warning 头字段中包含列出原因的列表，说明为何无法支持所描述的会话。警告原因码见 Section 20.43。

响应中**可以**包含描述媒体能力的消息体，其格式依据 INVITE 中的 Accept 头字段（若不存在则为 `application/sdp`），与对 OPTIONS 请求的 `200 (OK)` 响应中的消息体相同。

希望无需频繁协商，且当邀请新用户加入已存在的会议时，协商可能并不可行。由邀请发起方决定是否针对 `606 (Not Acceptable)` 响应采取行动。

仅当客户端知道没有其他端点会应答该请求时，才返回此状态响应。

# 22 HTTP 认证的使用

SIP 提供一种无状态的、基于质询的认证机制，它基于 HTTP 中的认证机制。每当代理服务器或 UA 收到请求（Section 22.1 中给出的例外除外）时，**可以**质询请求发起方以提供身份保证。一旦发起方身份得到确认，请求接收方**应当**确定该用户是否有权发起相关请求。本文档不推荐或讨论任何授权系统。

本节描述的 `"Digest"` 认证机制仅提供消息认证与重放保护，不提供消息完整性或机密性。必须采取超出 Digest 所提供的额外保护措施，以防止主动攻击者修改 SIP 请求与响应。

注意，由于 `"Basic"` 认证安全性弱，其使用已被弃用。服务器**不得**接受使用 `"Basic"` 授权方案的凭据，服务器也**不得**以 `"Basic"` 发起质询。这是相对 RFC 2543 的一项变更。

## 22.1 框架

SIP 认证框架与 HTTP（RFC 2617 `[17]`）高度一致。特别是 auth-scheme、auth-param、challenge、realm、realm-value 与 credentials 的 BNF 完全相同（但不允许将 `"Basic"` 用作 scheme）。在 SIP 中，UAS 使用 `401 (Unauthorized)` 响应质询 UAC 的身份。此外，注册服务器与重定向服务器**可以**使用 `401 (Unauthorized)` 响应进行认证，但代理**不得**使用，而**可以**改用 `407 (Proxy Authentication Required)` 响应。在各种消息中包含 Proxy-Authenticate、Proxy-Authorization、WWW-Authenticate 与 Authorization 的要求与 RFC 2617 `[17]` 中所述相同。

由于 SIP 没有规范根 URL 的概念，保护空间（protection space）的概念在 SIP 中有不同的解释。仅 realm 字符串即定义保护域。这是相对 RFC 2543 的一项变更，在 RFC 2543 中由 Request-URI 与 realm 共同定义保护域。

- 此前对保护域的定义曾造成一定混乱，因为 UAC 发送的 Request-URI 与发起质询的服务器收到的 Request-URI 可能不同，而且 UAC 甚至可能不知道 Request-URI 的最终形式。此外，此前定义依赖于 Request-URI 中存在 SIP URI，似乎排除了其他 URI scheme（例如 tel URL）。

将对收到的请求进行认证的 UA 或代理服务器运营者，为其服务器创建 realm 字符串时**必须**遵守以下准则：

- o  realm 字符串**必须**全局唯一。遵循 RFC 2617 `[17]` Section 3.2.1 的建议，**推荐** realm 字符串包含主机名或域名。
- o  realm 字符串**应当**呈现可呈现给用户的人类可读标识符。

例如：

```text
      INVITE sip:bob@biloxi.com SIP/2.0
      Authorization: Digest realm="biloxi.com", <...>
```

一般而言，SIP 认证针对特定 realm（即保护域）才有意义。因此，对于 Digest 认证，每个保护域各有自己的用户名与密码集合。若服务器对某个特定请求不要求认证，则**可以**接受默认用户名 `"anonymous"`，其没有密码（密码为 `""`）。类似地，代表许多用户的 UAC（例如 PSTN 网关）**可以**针对其 realm 使用设备专属的用户名与密码，而非各个特定用户的账户。

虽然服务器可以合法地质询大多数 SIP 请求，但本文档定义的两个请求在认证方面需要特殊处理：ACK 与 CANCEL。

在利用响应承载用于计算 nonce 之值的认证方案（如 Digest）下，对于任何不接收响应的请求都会出现问题，包括 ACK。因此，服务器在 INVITE 中接受的任何凭据，**必须**被该服务器对 ACK 接受。生成 ACK 消息的 UAC 将复制对应 INVITE 中出现的所有 Authorization 与 Proxy-Authorization 头字段值。服务器**不得**尝试质询 ACK。

尽管 CANCEL 方法确实会收到响应（2xx），但服务器**不得**尝试质询 CANCEL 请求，因为这些请求无法重新提交。通常，若 CANCEL 来自发送被取消请求之同一跳，则服务器**应当**接受该 CANCEL（前提是已建立某种传输层或网络层安全关联，见 Section 26.2.1）。

当 UAC 收到质询时，若该 UAC 设备尚不知道所涉 realm 的凭据，则**应当**向用户呈现质询中 `"realm"` 参数的内容（出现在 WWW-Authenticate 头字段或 Proxy-Authenticate 头字段中）。为其 realm 预配置 UA 凭据的服务提供商应当意识到：当在预配置设备上受到质询时，用户将没有机会针对该 realm 提供自己的凭据。

最后注意，即使 UAC 能够找到与正确 realm 关联的凭据，这些凭据仍可能已失效，或质询服务器出于任何原因（尤其是提交无密码的 `"anonymous"` 时）不接受这些凭据。此时服务器可能重复其质询，也可能以 `403 Forbidden` 响应。UAC **不得**使用刚被拒绝的凭据重试请求（但若 nonce 已过期，则可以重试请求）。

## 22.2 用户对用户认证

当 UAS 收到来自 UAC 的请求时，**可以**在处理请求前认证发起方。若请求中未提供凭据（Authorization 头字段），UAS 可以通过以 `401 (Unauthorized)` 状态码拒绝请求来质询发起方提供凭据。

`401 (Unauthorized)` 响应消息中**必须**包含 WWW-Authenticate 响应头字段。字段值由至少一个质询组成，指明适用于该 realm 的认证方案与参数。

`401` 质询中 WWW-Authenticate 头字段的示例：

```text
      WWW-Authenticate: Digest
              realm="biloxi.com",
              qop="auth,auth-int",
              nonce="dcd98b7102dd2f0e8b11d0f600bfb0c093",
              opaque="5ccc069c403ebaf9f0171e9517f40e41"
```

发起方 UAC 收到 `401 (Unauthorized)` 时，若能够做到，**应当**携带适当凭据重新发起请求。UAC 在继续之前可能需要 originating 用户输入。一旦获得认证凭据（由用户直接提供，或从内部密钥环中找到），UA **应当**针对给定的 To 头字段值与 `"realm"` 缓存凭据，并在发往该目的地的下一次请求中尝试重用这些值。UA **可以**以任意方式缓存凭据。

若找不到某个 realm 的凭据，UAC **可以**尝试以用户名 `"anonymous"` 且无密码（密码为 `""`）重试请求。

一旦找到凭据，任何希望向 UAS 或注册服务器认证自身的 UA（通常在但不必在收到 `401 (Unauthorized)` 响应之后）——**可以**在请求中包含 Authorization 头字段来实现。Authorization 字段值由凭据组成，其中包含 UA 针对所请求资源之 realm 的认证信息，以及支持认证与重放保护所需的参数。

Authorization 头字段示例：

```text
      Authorization: Digest username="bob",
              realm="biloxi.com",
              nonce="dcd98b7102dd2f0e8b11d0f600bfb0c093",
              uri="sip:bob@biloxi.com",
              qop=auth,
              nc=00000001,
              cnonce="0a4f113b",
              response="6629fae49393a05397450978507c4ef1",
              opaque="5ccc069c403ebaf9f0171e9517f40e41"
```

当 UAC 在收到 `401 (Unauthorized)` 或 `407 (Proxy Authentication Required)` 后携带凭据重新提交请求时，与发送更新请求的常规做法一样，**必须**递增 CSeq 头字段值。

## 22.3 代理对用户认证

类似地，当 UAC 向代理服务器发送请求时，代理服务器**可以**在处理请求前认证发起方。若请求中未提供凭据（Proxy-Authorization 头字段），代理可以通过以 `407 (Proxy Authentication Required)` 状态码拒绝请求来质询发起方提供凭据。代理**必须**在 `407 (Proxy Authentication Required)` 消息中填入适用于该代理针对所请求资源的 Proxy-Authenticate 头字段值。

Proxy-Authenticate 与 Proxy-Authorization 的使用与 `[17]` 中所述一致，但有一处差异：代理**不得**向 Proxy-Authorization 头字段添加值。所有 `407 (Proxy Authentication Required)` 响应**必须**按处理其他任何响应的流程向上游转发至 UAC。由 UAC 负责添加包含要求认证的代理之 realm 凭据的 Proxy-Authorization 头字段值。

- 若代理重新提交请求并添加 Proxy-Authorization 头字段值，则需要递增新请求中的 CSeq。然而，这会导致提交原始请求的 UAC 丢弃来自 UAS 的响应，因为 CSeq 值不同。

发起方 UAC 收到 `407 (Proxy Authentication Required)` 时，若能够做到，**应当**携带适当凭据重新发起请求。显示 `"realm"` 参数应遵循上文针对响应 401 给出的相同流程。

若找不到某个 realm 的凭据，UAC **可以**尝试以用户名 `"anonymous"` 且无密码（密码为 `""`）重试请求。

UAC **应当**同时缓存重新发起请求时使用的凭据。

**推荐**对代理凭据采用以下缓存规则：

若 UA 在针对具有特定 Call-ID 之请求的 `401/407` 响应中收到 Proxy-Authenticate 头字段值，则应在所有包含相同 Call-ID 的后续请求中纳入该 realm 的凭据。这些凭据**不得**跨对话缓存；不过，若 UA 配置了其本地出站代理的 realm（若存在），则 UA **可以**跨对话缓存该 realm 的凭据。注意，这意味着对话中的未来请求可能包含 Route 头字段路径上任何代理都不需要的凭据。

任何希望向代理服务器认证自身的 UA（通常在但不必在收到 `407 (Proxy Authentication Required)` 响应之后）——**可以**在请求中包含 Proxy-Authorization 头字段值来实现。Proxy-Authorization 请求头字段允许客户端向要求认证的代理标识自身（或其用户）。Proxy-Authorization 头字段值由凭据组成，其中包含 UA 针对代理和/或所请求资源之 realm 的认证信息。

Proxy-Authorization 头字段值仅适用于 `"realm"` 参数所标识 realm 的代理（该代理此前可能已通过 Proxy-Authenticate 字段要求认证）。当链中使用多个代理时，任何 realm 与该值中 `"realm"` 参数不匹配的代理**不得**消费该 Proxy-Authorization 头字段值。

注意，若 Proxy-Authorization 头字段中使用了不支持 realm 的认证方案，则代理服务器**必须**尝试解析所有 Proxy-Authorization 头字段值，以判断其中是否包含该代理服务器认为有效的凭据。由于在大型网络中这可能非常耗时，代理服务器**应当**在 Proxy-Authorization 头字段中使用支持 realm 的认证方案。

若请求被分叉（见 Section 16.7），各个代理服务器和/或 UA 可能希望质询 UAC。在这种情况下，分叉代理服务器负责将这些质询聚合为单个响应。从分叉请求的响应中收到的每个 WWW-Authenticate 与 Proxy-Authenticate 值，**必须**放入分叉代理发送给 UA 的单一响应中；这些头字段值的顺序并不重要。

- 当代理服务器针对请求发出质询时，在 UAC 携带有效凭据重试请求之前，它不会代理该请求。分叉代理可能同时向多个要求认证的代理服务器转发请求，而其中每一个在发起方 UAC 于各自 realm 完成认证之前都不会转发该请求。若 UAC 不为
- 每个质询提供凭据，则发出质询的代理服务器就不会将请求转发至目标用户可能所在的 UA，从而分叉的优势基本丧失。

当 UAC 针对包含多个质询的 `401 (Unauthorized)` 或 `407 (Proxy Authentication Required)` 重新提交请求时，**可以**为每个其希望提供凭据的 WWW-Authenticate 值包含一个 Authorization 值，并为每个 Proxy-Authenticate 值包含一个 Proxy-Authorization 值。如上所述，请求中的多个凭据**应当**通过 `"realm"` 参数加以区分。

同一个 `401 (Unauthorized)` 或 `407 (Proxy Authentication Required)` 中可能出现多个关联同一 realm 的质询。例如，当分叉请求到达同一管理域内使用公共 realm 的多个代理时就会发生这种情况。因此，UAC 重试请求时，**可以**在 Authorization 或 Proxy-Authorization 头字段中提供多个具有相同 `"realm"` 参数值的凭据。对同一 realm **应当**使用相同的凭据。

## 22.4 Digest 认证方案

本节描述将 HTTP Digest 认证方案应用于 SIP 所需的修改与澄清。SIP 中的方案用法与 HTTP `[17]` 几乎完全相同。

由于 RFC 2543 基于 RFC 2069 `[39]` 所定义的 HTTP Digest，支持 RFC 2617 的 SIP 服务器**必须**确保与 RFC 2069 向后兼容。相关向后兼容流程见 RFC 2617。但注意，SIP 服务器**不得**接受或请求 Basic 认证。

Digest 认证规则遵循 `[17]` 中的定义，并将 `"HTTP/1.1"` 替换为 `"SIP/2.0"`，此外还有以下差异：

- 1.  质询中包含的 URI 具有以下 BNF：
```text
          URI  =  SIP-URI / SIPS-URI
```

- 2.  RFC 2617 中的 BNF 有一处错误：HTTP Digest 的 Authorization 头字段中的 `'uri'` 参数
```text
          authentication is not enclosed in quotation marks.  (The
          example in Section 3.5 of RFC 2617 is correct.)  For SIP, the
          'uri' MUST be enclosed in quotation marks.
```
（意即：该 `'uri'` 参数未用引号括起；RFC 2617 Section 3.5 中的示例是正确的。对于 SIP，`'uri'` **必须**用引号括起。）

- 3.  `digest-uri-value` 的 BNF 为：
```text
          digest-uri-value  =  Request-URI ; as defined in Section 25
```

- 4.  基于 Etag 选择 nonce 的示例流程不适用于 SIP。
- 5.  RFC 2617 `[17]` 中关于缓存操作的文字不适用于 SIP。
- 6.  RFC 2617 `[17]` 要求服务器检查请求行中的 URI 与 Authorization 头字段中包含的 URI 指向同一资源。在 SIP 环境中，由于某个代理处的转发，这两个 URI 可能指向不同用户。因此，在 SIP 中，服务器**可以**检查 Authorization 头字段值中的 Request-URI 是否对应于服务器愿意接受转发或直接请求的用户，但两个字段不相等并不一定意味着失败。
- 7.  作为对 Digest 认证方案中用于消息完整性保证的 A2 值计算的澄清：当 entity-body 为空时（即 SIP 消息没有消息体时），实现者应假定 entity-body 的哈希解析为空字符串的 MD5 哈希，即：
```text
             H(entity-body) = MD5("") =
          "d41d8cd98f00b204e9800998ecf8427e"
```

- 8.  RFC 2617 指出，若未发送 qop 指令，则**不得**在 Authorization（以及延伸的 Proxy-Authorization）头字段中发送 cnonce 值。因此，任何依赖 cnonce 的算法（包括 `"MD5-Sess"`）都要求发送 qop 指令。出于与 RFC 2069 向后兼容的考虑，`"qop"` 参数在 RFC 2617 中为可选；由于 RFC 2543 基于 RFC 2069，遗憾的是客户端与服务器接收时 `"qop"` 参数仍必须保持可选。但服务器**必须**始终在 WWW-Authenticate 与 Proxy-Authenticate 头字段值中发送 `"qop"` 参数。若客户端在质询头字段中收到 `"qop"` 参数，则**必须**在任何由此产生的授权头字段中发送 `"qop"` 参数。

RFC 2543 不允许使用 Authentication-Info 头字段（它实际上使用 RFC 2069）。但现在我们允许使用该头字段，因为它提供对消息体的完整性检查并提供双向认证。RFC 2617 `[17]` 定义了利用请求中 qop 属性实现向后兼容的机制。服务器**必须**使用这些机制来判断客户端是否支持 RFC 2617 中新增而 RFC 2069 中未规定的机制。

# 23 S/MIME

SIP 消息承载 MIME 消息体，而 MIME 标准包含保护 MIME 内容以确保完整性与机密性的机制（包括 `'multipart/signed'` 与 `'application/pkcs7-mime'` MIME 类型，见 RFC 1847 `[22]`、RFC 2630 `[23]` 与 RFC 2633 `[24]`）。不过实现者应注意，可能存在极少数网络中介（并非典型代理服务器）依赖查看或修改 SIP 消息体（尤其是 SDP），而安全 MIME 可能妨碍此类中介工作。

- 这尤其适用于某些类型的防火墙。
- RFC 2543 中描述的用于加密 SIP 消息头字段与消息体的 PGP 机制已被弃用。

## 23.1 S/MIME 证书

用于标识 S/MIME 最终用户的证书与服务器所用证书在一个重要方面不同：这些证书并非断言持有者身份对应于特定主机名，而是断言持有者由一个最终用户地址标识。该地址由 SIP 或 SIPS URI 的 `"userinfo"`、`"@"` 与 `"domainname"` 部分拼接而成（换言之，形如 `"bob@biloxi.com"` 的电子邮件地址），通常对应用户的记录地址（AOR）。

这些证书还与用于签名或加密 SIP 消息体的密钥关联。消息体用发送方的私钥签名（发送方可酌情在消息中包含其公钥），但用预期接收方的公钥加密。显然，发送方必须事先知晓接收方的公钥才能加密消息体。公钥可存储在 UA 内的虚拟密钥环中。

每个支持 S/MIME 的用户代理**必须**包含专门存放最终用户证书的密钥环。该密钥环应映射记录地址与相应证书之间的关系。随时间推移，当用户以同一记录地址填充信令发起 URI（From 头字段）时，**应当**使用同一证书。

任何依赖最终用户证书存在的机制都受到严重限制，因为当今几乎没有为最终用户应用提供证书的统一权威机构。不过，用户**应当**从已知的公共证书颁发机构获取证书。作为替代，用户**可以**创建自签名证书。自签名证书的影响在 Section 26.4.2 中进一步探讨。在所有 SIP 网元之间已存在预先信任关系的部署中，实现也可使用预配置证书。

除获取最终用户证书的问题之外，分发最终用户证书的知名集中式目录也很少。不过，证书持有者**应当**酌情在公共目录中发布其证书。类似地，UAC **应当**支持一种机制，用于导入（手动或自动）在公共目录中发现的、与 SIP 请求目标 URI 相对应的证书。

## 23.2 S/MIME 密钥交换

SIP 本身也可用作按以下方式分发公钥的手段。

每当在 S/MIME for SIP 中使用 CMS SignedData 消息时，**必须**包含携带验证签名所需公钥的证书。

当 UAC 发送包含 S/MIME 消息体且发起对话的请求，或在对话上下文之外发送非 INVITE 请求时，UAC **应当**将消息体构造为 S/MIME `'multipart/signed'` CMS SignedData 消息体。若期望的 CMS 服务为 EnvelopedData（且已知目标用户的公钥），UAC **应当**将 EnvelopedData 消息封装在 SignedData 消息内发送。

当 UAS 收到包含 S/MIME CMS 消息体且内含证书的请求时，若可能，UAS **应当**首先使用任何可用的证书颁发机构根证书验证该证书。UAS **应当**还确定证书主题（对于 S/MIME，SubjectAltName 将包含相应身份），并将此值与请求的 From 头字段比较。若证书无法验证（因为它是自签名的，或由未知权威机构签名），或者虽可验证但其主题与请求的 From 头字段不对应，则 UAS **必须**将该证书的状态（包括证书主题、签名者以及任何密钥指纹信息）通知其用户，并在继续之前请求明确许可。若证书验证成功且证书主题与 SIP 请求的 From 头字段对应，或者用户（在收到通知后）明确授权使用该证书，则 UAS **应当**将该证书加入本地密钥环，以证书持有者的记录地址为索引。

当 UAS 发送包含 S/MIME 消息体且答复对话中首个请求的响应，或答复对话上下文之外非 INVITE 请求的响应时，UAS **应当**将消息体构造为 S/MIME `'multipart/signed'` CMS SignedData 消息体。若期望的 CMS 服务为 EnvelopedData，UAS **应当**将 EnvelopedData 消息封装在 SignedData 消息内发送。

当 UAC 收到包含 S/MIME CMS 消息体且内含证书的响应时，若可能，UAC **应当**首先使用任何适当的根证书验证该证书。UAC **应当**还确定证书主题并将此值与响应的 To 字段比较；尽管二者很可能不同，而这并不一定表示发生了安全入侵。若证书因自签名或由未知权威机构签名而无法验证，UAC **必须**将该证书的状态（包括证书主题、签名者以及任何密钥指纹信息）通知其用户，并在继续之前请求明确许可。若证书验证成功且证书主题与响应中的 To 头字段对应，或者用户（在收到通知后）明确授权使用该证书，则 UAC **应当**将该证书加入本地密钥环，以证书持有者的记录地址为索引。若 UAC 在任何先前事务中未向 UAS 发送自身证书，则**应当**在其下一次请求或响应中使用 CMS SignedData 消息体。

此后，当 UA 收到包含与其密钥环中某值相对应之 From 头字段的请求或响应时，**应当**将这些消息中提供的证书与密钥环中已有证书比较。若存在差异，UA **必须**将其用户通知证书变更（最好以表明这可能是安全入侵的措辞），并在继续处理信令前获得用户许可。若用户授权该证书，则**应当**将其与该记录地址此前的证书值一并加入密钥环。

但务必注意，当使用自签名证书或由冷门权威机构签名的证书时，此密钥交换机制并不能保证密钥的安全交换——它易受已知攻击。不过作者认为，它所提供的安全性按俗语所说总比没有强；实际上与广泛使用的 SSH 应用相当。这些局限性在 Section 26.4.2 中有更详细探讨。

若 UA 收到使用接收方未知公钥加密的 S/MIME 消息体，则**必须**以 `493 (Undecipherable)` 响应拒绝该请求。该响应**应当**在 MIME 消息体中包含响应方有效的证书（若可能，对应于被拒请求 To 头字段中给出的任何记录地址），且该 MIME 消息体带有 `'certs-only'` 的 `"smime-type"` 参数。

不带任何证书发送的 `493 (Undecipherable)` 指示响应方不能或不愿使用 S/MIME 加密消息，尽管其可能仍支持 S/MIME 签名。

注意，收到包含非可选 S/MIME 消息体（Content-Disposition 头字段 `"handling"` 参数为 `"required"`）之请求的用户代理，若无法理解该 MIME 类型，**必须**以 `415 Unsupported Media Type` 响应拒绝该请求。在发送 S/MIME 时收到此类响应的用户代理**应当**通知其用户远端设备不支持 S/MIME，并且**可以**在适当情况下随后不使用 S/MIME 重发请求；但此 415 响应可能构成降级攻击。

若用户代理在请求中发送 S/MIME 消息体，但收到的响应包含未受保护的 MIME 消息体，UAC **应当**通知其用户该会话无法得到保护。然而，若支持 S/MIME 的用户代理收到含未受保护消息体的请求，则**不建议**以保护消息体响应；但若它预期发送方使用 S/MIME（例如因为发送方的 From 头字段值对应于其密钥链中的身份），UAS **应当**通知其用户该会话无法得到保护。

上述文字中有若干情形要求在发生异常证书管理事件时通知用户。用户可能会问在这种情况下该怎么做。首先，证书的意外变更或在本应有安全性的场合缺少安全性，是应当谨慎的理由，但未必表示攻击正在进行。用户可以中止任何连接尝试或拒绝收到的连接请求；用电话术语来说，就是挂断并回拨。用户可能希望寻找其他方式联系对方，确认其密钥确实已合法变更。注意，用户有时被迫更换证书，例如怀疑其私钥保密性已遭破坏时。当私钥不再私密时，用户必须合法地生成新密钥，并与所有持有其旧密钥的用户重新建立信任。

最后，若在对话过程中 UA 收到 CMS SignedData 消息中的证书与对话中先前交换的证书不一致，则 UA **必须**将该变更通知用户，最好以表明这可能是安全入侵的措辞。

## 23.3 保护 MIME 消息体

SIP 关注两类安全 MIME 消息体：其使用应遵循 S/MIME 规范 `[24]`，并略有变化。

- o  `"multipart/signed"` **必须**仅与 CMS 分离签名（detached signatures）一起使用。这允许与不兼容 S/MIME 的接收方向后兼容。
- o  S/MIME 消息体**应当**带有 Content-Disposition 头字段，且 `"handling"` 参数值**应当**为 `"required"`。
- o  若 UAC 的密钥环中没有与其欲发送请求之记录地址关联的证书，则无法发送加密的 `"application/pkcs7-mime"` MIME 消息。UAC **可以**发送带 CMS 分离签名的初始请求（如 OPTIONS 消息）以索取对端证书（该签名**应当**针对 Section 23.4 所述类型的 `"message/sip"` 消息体）。注意，未来关于 S/MIME 的标准化工作可能定义基于非证书的密钥。
- o  S/MIME 消息体的发送方**应当**使用 `"SMIMECapabilities"` 属性（见 `[24]` Section 2.5.2）表达其后续通信的能力与偏好。特别要注意，发送方**可以**使用 `"preferSignedData"` 能力鼓励接收方以 CMS SignedData 消息响应（例如在上述发送 OPTIONS 请求时）。
- o  S/MIME 实现**必须**至少支持 SHA1 作为数字签名算法、3DES 作为加密算法。所有其他签名与加密算法**可以**支持。实现可通过 `"SMIMECapabilities"` 属性协商对这些算法的支持。
- o  SIP 消息中的每个 S/MIME 消息体**应当**仅用一个证书签名。若 UA 收到带多个签名的消息，则最外层签名应被视为该消息体的单一证书。**不建议**使用并行签名。

以下为 SIP 消息中加密的 S/MIME SDP 消息体示例：

```text
        INVITE sip:bob@biloxi.com SIP/2.0
        Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8
        To: Bob <sip:bob@biloxi.com>
        From: Alice <sip:alice@atlanta.com>;tag=1928301774
        Call-ID: a84b4c76e66710
        CSeq: 314159 INVITE
        Max-Forwards: 70
        Contact: <sip:alice@pc33.atlanta.com>
        Content-Type: application/pkcs7-mime; smime-type=enveloped-data;
             name=smime.p7m
        Content-Disposition: attachment; filename=smime.p7m
           handling=required

      *******************************************************
      * Content-Type: application/sdp                       *
      *                                                     *
      * v=0                                                 *
      * o=alice 53655765 2353687637 IN IP4 pc33.atlanta.com *
      * s=-                                                 *
      * t=0 0                                               *
      * c=IN IP4 pc33.atlanta.com                           *
      * m=audio 3456 RTP/AVP 0 1 3 99                       *
      * a=rtpmap:0 PCMU/8000                                *
      *******************************************************
```

## 23.4 使用 S/MIME 保护 SIP 头字段的完整性与机密性：隧道化 SIP

作为为 SIP 头字段提供某种程度端到端认证、完整性或机密性的手段，S/MIME 可将整个 SIP 消息封装在类型为 `"message/sip"` 的 MIME 消息体中，然后以与典型 SIP 消息体相同的方式对这些消息体应用 MIME 安全机制。这些被封装的 SIP 请求与响应并不构成独立的对话或事务；它们只是「外层」消息的副本，用于验证完整性或提供附加信息。

若 UAS 收到包含隧道化 `"message/sip"` S/MIME 消息体的请求，则**应当**在响应中包含具有相同 `smime-type` 的隧道化 `"message/sip"` 消息体。

任何传统 MIME 消息体（如 SDP）**应当**附加到「内层」消息上，从而也能受益于 S/MIME 安全保护。注意，若请求中还需传输某些未受保护的 MIME 类型，则 `"message/sip"` 消息体可作为 MIME `"multipart/mixed"` 消息体的一部分发送。

### 23.4.1 SIP 头字段的完整性与机密性属性

当使用 S/MIME 完整性或机密性机制时，「内层」消息中的值与「外层」消息中的值可能存在差异。本节给出处理本文档所述所有头字段此类差异的规则。

注意，为便于松散时间戳（loose timestamping），所有隧道化 `"message/sip"` 的 SIP 消息**应当**在「内层」与「外层」头中均包含 Date 头字段。

#### 23.4.1.1 完整性

每当执行完整性检查时，头字段的完整性**应当**通过按 Section 20 所述的 SIP 比较规则，将签名消息体中该头字段的值与「外层」消息中的值进行匹配来判定。

可合法被代理服务器修改的头字段为：Request-URI、Via、Record-Route、Route、Max-Forwards 与 Proxy-Authorization。若这些头字段未能端到端保持完整，实现**不建议**将其视为安全破坏。对本文档定义的任何其他头字段的更改构成完整性违规；**必须**将差异通知用户。

#### 23.4.1.2 机密性

当消息被加密时，加密消息体中可包含「外层」消息中不存在的头字段。

某些头字段必须始终拥有明文版本，因为它们是请求与响应中的必需头字段，包括：

To、From、Call-ID、CSeq、Contact。虽然为 Call-ID、CSeq 或 Contact 提供加密替代项可能并无用处，但允许为「外层」To 或 From 中的信息提供替代项。注意，加密消息体中的值不用于标识事务或对话——它们仅具信息性。若加密消息体中的 From 头字段与「外层」消息中的值不同，**应当**向用户显示加密消息体中的值，但**不得**将其用于任何未来消息的「外层」头字段。

用户代理主要希望加密具有端到端语义的头字段，包括：Subject、Reply-To、Organization、Accept、Accept-Encoding、Accept-Language、Alert-Info、Error-Info、Authentication-Info、Expires、In-Reply-To、Require、Supported、Unsupported、Retry-After、User-Agent、Server 与 Warning。若这些头字段中任何一个出现在加密消息体中，则应优先使用它们而非任何「外层」头字段，无论这是向用户显示头字段值还是在 UA 中设置内部状态。但**不建议**将它们用于任何未来消息的「外层」头字段。

若存在 Date 头字段，则「内层」与「外层」头中的值**必须**始终相同。

由于 MIME 消息体附加在「内层」消息上，实现通常会加密 MIME 专用头字段，包括：MIME-Version、Content-Type、Content-Length、Content-Language、Content-Encoding 与 Content-Disposition。「外层」消息将具有适用于 S/MIME 消息体的正确 MIME 头字段。这些头字段（及其引导的任何 MIME 消息体）应被视为 SIP 消息中收到的普通 MIME 头字段与消息体。

加密以下头字段并无特别用处：Min-Expires、Timestamp、Authorization、Priority 与 WWW-Authenticate。此类别还包括上节所述可被代理服务器修改的头字段。若这些头字段未出现在「外层」消息中，则 UA **不得**将其纳入「内层」消息。在加密消息体中收到此类头字段的 UA **应当**忽略其加密值。

注意，SIP 扩展可能定义额外头字段；这些扩展的作者应描述此类头字段的完整性与机密性属性。若 SIP UA 遇到存在完整性违规的未知头字段，则**必须**忽略该头字段。

### 23.4.2 隧道化的完整性与认证

将 SIP 消息隧道化在 S/MIME 消息体中，可通过将发送方希望保护的头字段复制到以 CMS 分离签名签名的 `"message/sip"` MIME 消息体中，为 SIP 头字段提供完整性保护。

只要 `"message/sip"` 消息体至少包含基本对话标识符（To、From、Call-ID、CSeq），签名 MIME 消息体即可提供有限的认证。至少，若接收方不知道用于签名消息体的证书且无法验证它，则该签名可用于确定对话中较后的请求由发起该对话的同一证书持有者发送。若签名 MIME 消息体的接收方有更强理由信任该证书（能够验证它、从可信存储库获取它，或经常使用它），则该签名可视为对证书主题身份的更强断言。

为消除关于增删整条头字段可能引起的混淆，发送方**应当**在签名消息体中复制请求中的所有头字段。任何需要完整性保护的消息体**必须**附加到「内层」消息上。

若带签名体的消息中存在 Date 头字段，则接收方**应当**在适用时将该头字段值与自身内部时钟比较。若检测到显著时间偏差（约一小时或更长），用户代理**应当**向用户警示该异常，并指出这可能是安全入侵。

若消息的接收方检测到完整性违规，则若该消息是请求，**可以**以 `403 (Forbidden)` 响应拒绝它，或者**可以**终止任何现有对话。UA **应当**将此情况通知用户并请求明确指示如何继续。

以下为使用隧道化 `"message/sip"` 消息体的示例：

```text
      INVITE sip:bob@biloxi.com SIP/2.0
      Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8
      To: Bob <sip:bob@biloxi.com>
      From: Alice <sip:alice@atlanta.com>;tag=1928301774
      Call-ID: a84b4c76e66710
      CSeq: 314159 INVITE
      Max-Forwards: 70
      Date: Thu, 21 Feb 2002 13:02:03 GMT
      Contact: <sip:alice@pc33.atlanta.com>
      Content-Type: multipart/signed;
        protocol="application/pkcs7-signature";
        micalg=sha1; boundary=boundary42
      Content-Length: 568
```

```text
      --boundary42
      Content-Type: message/sip
```

```text
      INVITE sip:bob@biloxi.com SIP/2.0
      Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8
      To: Bob <bob@biloxi.com>
      From: Alice <alice@atlanta.com>;tag=1928301774
      Call-ID: a84b4c76e66710
      CSeq: 314159 INVITE
      Max-Forwards: 70
      Date: Thu, 21 Feb 2002 13:02:03 GMT
      Contact: <sip:alice@pc33.atlanta.com>
      Content-Type: application/sdp
      Content-Length: 147
```

```text
      v=0
      o=UserA 2890844526 2890844526 IN IP4 here.com
      s=Session SDP
      c=IN IP4 pc33.atlanta.com
      t=0 0
      m=audio 49172 RTP/AVP 0
      a=rtpmap:0 PCMU/8000
```

```text
      --boundary42
      Content-Type: application/pkcs7-signature; name=smime.p7s
      Content-Transfer-Encoding: base64
      Content-Disposition: attachment; filename=smime.p7s;
         handling=required
```

```text
      ghyHhHUujhJhjH77n8HHGTrfvbnj756tbB9HG4VQpfyF467GhIGfHfYT6
      4VQpfyF467GhIGfHfYT6jH77n8HHGghyHhHUujhJh756tbB9HGTrfvbnj
      n8HHGTrfvhJhjH776tbB9HG4VQbnj7567GhIGfHfYT6ghyHhHUujpfyF4
      7GhIGfHfYT64VQbnj756
```

```text
      --boundary42-
```

### 23.4.3 隧道化加密

也可能希望使用此机制在 CMS EnvelopedData 消息 S/MIME 消息体中加密 `"message/sip"` MIME 消息体，但在实践中，大多数头字段至少对网络有某种用途；S/MIME 加密的一般用途是保护 SDP 之类的消息体，而非消息头。某些信息性头字段（如 Subject 或 Organization）或许可能需要端到端安全。未来 SIP 应用定义的头字段也可能需要混淆处理。

加密头字段的另一种可能应用是选择性匿名。可构造一个 From 头字段不含个人信息的请求（例如 `sip:anonymous@anonymizer.invalid`）。然而，可在 `"message/sip"` MIME 消息体中加密包含发起方真实记录地址的第二个 From 头字段，使其仅对对话端点可见。

- 注意，若将此机制用于匿名，则消息接收方将无法再以 From 头字段作为索引来查询其证书密钥链以取得与发送方关联的适当 S/MIME 密钥。必须先解密消息，并且**必须**使用「内层」From 头字段作为索引。

为提供端到端完整性，加密的 `"message/sip"` MIME 消息体**应当**由发送方签名。这将产生一个 `"multipart/signed"` MIME 消息体，其中包含一个加密消息体与一个签名，二者类型均为 `"application/pkcs7-mime"`。

在以下加密并签名消息的示例中，以星号（`"*"`）框出的文本为加密部分：

```text
        INVITE sip:bob@biloxi.com SIP/2.0
        Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8
        To: Bob <sip:bob@biloxi.com>
        From: Anonymous <sip:anonymous@atlanta.com>;tag=1928301774
        Call-ID: a84b4c76e66710
        CSeq: 314159 INVITE
        Max-Forwards: 70
        Date: Thu, 21 Feb 2002 13:02:03 GMT
        Contact: <sip:pc33.atlanta.com>
        Content-Type: multipart/signed;
          protocol="application/pkcs7-signature";
          micalg=sha1; boundary=boundary42
        Content-Length: 568
```

```text
        --boundary42
        Content-Type: application/pkcs7-mime; smime-type=enveloped-data;
             name=smime.p7m
        Content-Transfer-Encoding: base64
        Content-Disposition: attachment; filename=smime.p7m
           handling=required
        Content-Length: 231
```

```text
      ***********************************************************
      * Content-Type: message/sip                               *
      *                                                         *
      * INVITE sip:bob@biloxi.com SIP/2.0                       *
      * Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8 *
      * To: Bob <bob@biloxi.com>                                *
      * From: Alice <alice@atlanta.com>;tag=1928301774          *
      * Call-ID: a84b4c76e66710                                 *
      * CSeq: 314159 INVITE                                     *
      * Max-Forwards: 70                                        *
      * Date: Thu, 21 Feb 2002 13:02:03 GMT                     *
      * Contact: <sip:alice@pc33.atlanta.com>                   *
      *                                                         *
      * Content-Type: application/sdp                           *
      *                                                         *
      * v=0                                                     *
      * o=alice 53655765 2353687637 IN IP4 pc33.atlanta.com     *
      * s=Session SDP                                           *
      * t=0 0                                                   *
      * c=IN IP4 pc33.atlanta.com                               *
      * m=audio 3456 RTP/AVP 0 1 3 99                           *
      * a=rtpmap:0 PCMU/8000                                    *
      ***********************************************************
```

```text
        --boundary42
        Content-Type: application/pkcs7-signature; name=smime.p7s
        Content-Transfer-Encoding: base64
        Content-Disposition: attachment; filename=smime.p7s;
           handling=required
```

```text
        ghyHhHUujhJhjH77n8HHGTrfvbnj756tbB9HG4VQpfyF467GhIGfHfYT6
        4VQpfyF467GhIGfHfYT6jH77n8HHGghyHhHUujhJh756tbB9HGTrfvbnj
        n8HHGTrfvhJhjH776tbB9HG4VQbnj7567GhIGfHfYT6ghyHhHUujpfyF4
        7GhIGfHfYT64VQbnj756
```

```text
        --boundary42-
```

# 24 示例

在以下示例中，为简洁起见，经常省略消息体以及相应的 Content-Length 与 Content-Type 头字段。

## 24.1 注册

Bob 在启动时进行注册。消息流如图 9 所示。为简化起见，未展示注册通常所需的认证。

```text
                  biloxi.com         Bob's
                   registrar       softphone
                      |                |
                      |   REGISTER F1  |
                      |<---------------|
                      |    200 OK F2   |
                      |--------------->|
```

```text
                  Figure 9: SIP Registration Example
```

F1 REGISTER Bob -> Registrar

```text
       REGISTER sip:registrar.biloxi.com SIP/2.0
       Via: SIP/2.0/UDP bobspc.biloxi.com:5060;branch=z9hG4bKnashds7
       Max-Forwards: 70
       To: Bob <sip:bob@biloxi.com>
       From: Bob <sip:bob@biloxi.com>;tag=456248
       Call-ID: 843817637684230@998sdasdh09
       CSeq: 1826 REGISTER
       Contact: <sip:bob@192.0.2.4>
       Expires: 7200
       Content-Length: 0
```

注册在两小时后过期。注册服务器以 200 OK 响应：

F2 200 OK Registrar -> Bob

```text
        SIP/2.0 200 OK
        Via: SIP/2.0/UDP bobspc.biloxi.com:5060;branch=z9hG4bKnashds7
         ;received=192.0.2.4
        To: Bob <sip:bob@biloxi.com>;tag=2493k59kd
        From: Bob <sip:bob@biloxi.com>;tag=456248
        Call-ID: 843817637684230@998sdasdh09
        CSeq: 1826 REGISTER
        Contact: <sip:bob@192.0.2.4>
        Expires: 7200
        Content-Length: 0
```

## 24.2 会话建立

本示例包含 Section 4 中会话建立示例的完整细节。消息流如图 1 所示。注意，这些流只展示所需头字段的最小集合——通常还会出现 Allow 与 Supported 等其他头字段。

F1 INVITE Alice -> atlanta.com proxy

```text
INVITE sip:bob@biloxi.com SIP/2.0
Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8
Max-Forwards: 70
To: Bob <sip:bob@biloxi.com>
From: Alice <sip:alice@atlanta.com>;tag=1928301774
Call-ID: a84b4c76e66710
CSeq: 314159 INVITE
Contact: <sip:alice@pc33.atlanta.com>
Content-Type: application/sdp
Content-Length: 142
```

（未展示 Alice 的 SDP）

F2 100 Trying atlanta.com proxy -> Alice

```text
SIP/2.0 100 Trying
Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8
 ;received=192.0.2.1
To: Bob <sip:bob@biloxi.com>
From: Alice <sip:alice@atlanta.com>;tag=1928301774
Call-ID: a84b4c76e66710
CSeq: 314159 INVITE
Content-Length: 0
```

F3 INVITE atlanta.com proxy -> biloxi.com proxy

```text
INVITE sip:bob@biloxi.com SIP/2.0
Via: SIP/2.0/UDP bigbox3.site3.atlanta.com;branch=z9hG4bK77ef4c2312983.1
Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8
 ;received=192.0.2.1
Max-Forwards: 69
To: Bob <sip:bob@biloxi.com>
From: Alice <sip:alice@atlanta.com>;tag=1928301774
Call-ID: a84b4c76e66710
CSeq: 314159 INVITE
Contact: <sip:alice@pc33.atlanta.com>
Content-Type: application/sdp
Content-Length: 142
```

（未展示 Alice 的 SDP）

F4 100 Trying biloxi.com proxy -> atlanta.com proxy

```text
SIP/2.0 100 Trying
Via: SIP/2.0/UDP bigbox3.site3.atlanta.com;branch=z9hG4bK77ef4c2312983.1
 ;received=192.0.2.2
Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8
 ;received=192.0.2.1
To: Bob <sip:bob@biloxi.com>
From: Alice <sip:alice@atlanta.com>;tag=1928301774
Call-ID: a84b4c76e66710
CSeq: 314159 INVITE
Content-Length: 0
```

F5 INVITE biloxi.com proxy -> Bob

```text
INVITE sip:bob@192.0.2.4 SIP/2.0
Via: SIP/2.0/UDP server10.biloxi.com;branch=z9hG4bK4b43c2ff8.1
Via: SIP/2.0/UDP bigbox3.site3.atlanta.com;branch=z9hG4bK77ef4c2312983.1
 ;received=192.0.2.2
Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8
 ;received=192.0.2.1
Max-Forwards: 68
To: Bob <sip:bob@biloxi.com>
From: Alice <sip:alice@atlanta.com>;tag=1928301774
Call-ID: a84b4c76e66710
CSeq: 314159 INVITE
Contact: <sip:alice@pc33.atlanta.com>
Content-Type: application/sdp
Content-Length: 142
```

（未展示 Alice 的 SDP）

F6 180 Ringing Bob -> biloxi.com proxy

```text
SIP/2.0 180 Ringing
Via: SIP/2.0/UDP server10.biloxi.com;branch=z9hG4bK4b43c2ff8.1
 ;received=192.0.2.3
Via: SIP/2.0/UDP bigbox3.site3.atlanta.com;branch=z9hG4bK77ef4c2312983.1
 ;received=192.0.2.2
Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8
 ;received=192.0.2.1
To: Bob <sip:bob@biloxi.com>;tag=a6c85cf
From: Alice <sip:alice@atlanta.com>;tag=1928301774
Call-ID: a84b4c76e66710
Contact: <sip:bob@192.0.2.4>
CSeq: 314159 INVITE
Content-Length: 0
```

F7 180 Ringing biloxi.com proxy -> atlanta.com proxy

```text
SIP/2.0 180 Ringing
Via: SIP/2.0/UDP bigbox3.site3.atlanta.com;branch=z9hG4bK77ef4c2312983.1
 ;received=192.0.2.2
Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8
 ;received=192.0.2.1
To: Bob <sip:bob@biloxi.com>;tag=a6c85cf
From: Alice <sip:alice@atlanta.com>;tag=1928301774
Call-ID: a84b4c76e66710
Contact: <sip:bob@192.0.2.4>
CSeq: 314159 INVITE
Content-Length: 0
```

F8 180 Ringing atlanta.com proxy -> Alice

```text
SIP/2.0 180 Ringing
Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8
 ;received=192.0.2.1
To: Bob <sip:bob@biloxi.com>;tag=a6c85cf
From: Alice <sip:alice@atlanta.com>;tag=1928301774
Call-ID: a84b4c76e66710
Contact: <sip:bob@192.0.2.4>
CSeq: 314159 INVITE
Content-Length: 0
```

F9 200 OK Bob -> biloxi.com proxy

```text
SIP/2.0 200 OK
Via: SIP/2.0/UDP server10.biloxi.com;branch=z9hG4bK4b43c2ff8.1
 ;received=192.0.2.3
Via: SIP/2.0/UDP bigbox3.site3.atlanta.com;branch=z9hG4bK77ef4c2312983.1
 ;received=192.0.2.2
Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8
 ;received=192.0.2.1
To: Bob <sip:bob@biloxi.com>;tag=a6c85cf
From: Alice <sip:alice@atlanta.com>;tag=1928301774
Call-ID: a84b4c76e66710
CSeq: 314159 INVITE
Contact: <sip:bob@192.0.2.4>
Content-Type: application/sdp
Content-Length: 131
```

（未展示 Bob 的 SDP）

F10 200 OK biloxi.com proxy -> atlanta.com proxy

```text
SIP/2.0 200 OK
Via: SIP/2.0/UDP bigbox3.site3.atlanta.com;branch=z9hG4bK77ef4c2312983.1
 ;received=192.0.2.2
Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8
 ;received=192.0.2.1
To: Bob <sip:bob@biloxi.com>;tag=a6c85cf
From: Alice <sip:alice@atlanta.com>;tag=1928301774
Call-ID: a84b4c76e66710
CSeq: 314159 INVITE
Contact: <sip:bob@192.0.2.4>
Content-Type: application/sdp
Content-Length: 131
```

（未展示 Bob 的 SDP）

F11 200 OK atlanta.com proxy -> Alice

```text
SIP/2.0 200 OK
Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds8
 ;received=192.0.2.1
To: Bob <sip:bob@biloxi.com>;tag=a6c85cf
From: Alice <sip:alice@atlanta.com>;tag=1928301774
Call-ID: a84b4c76e66710
CSeq: 314159 INVITE
Contact: <sip:bob@192.0.2.4>
Content-Type: application/sdp
Content-Length: 131
```

（未展示 Bob 的 SDP）

F12 ACK Alice -> Bob

```text
ACK sip:bob@192.0.2.4 SIP/2.0
Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKnashds9
Max-Forwards: 70
To: Bob <sip:bob@biloxi.com>;tag=a6c85cf
From: Alice <sip:alice@atlanta.com>;tag=1928301774
Call-ID: a84b4c76e66710
CSeq: 314159 ACK
Content-Length: 0
```

Alice 与 Bob 之间的媒体会话现已建立。

Bob 首先挂断。注意，Bob 的 SIP 电话维护其自身的 CSeq 编号空间，在本示例中从 231 开始。由于是 Bob 发起请求，To 与 From 的 URI 及 tag 已互换。

F13 BYE Bob -> Alice

```text
BYE sip:alice@pc33.atlanta.com SIP/2.0
Via: SIP/2.0/UDP 192.0.2.4;branch=z9hG4bKnashds10
Max-Forwards: 70
From: Bob <sip:bob@biloxi.com>;tag=a6c85cf
To: Alice <sip:alice@atlanta.com>;tag=1928301774
Call-ID: a84b4c76e66710
CSeq: 231 BYE
Content-Length: 0
```

F14 200 OK Alice -> Bob

```text
SIP/2.0 200 OK
Via: SIP/2.0/UDP 192.0.2.4;branch=z9hG4bKnashds10
From: Bob <sip:bob@biloxi.com>;tag=a6c85cf
To: Alice <sip:alice@atlanta.com>;tag=1928301774
Call-ID: a84b4c76e66710
CSeq: 231 BYE
Content-Length: 0
```

SIP Call Flows 文档 `[40]` 包含更多 SIP 消息示例。

# 25 SIP 协议的扩充巴科斯范式（ABNF）

本文档规定的所有机制均以散文与 RFC 2234 `[10]` 所定义的扩充巴科斯范式（Augmented Backus-Naur Form，BNF）两种方式描述。RFC 2234 的 Section 6.1 定义了本规范使用但此处不再重复的一组核心规则。实现者需熟悉 RFC 2234 的记法与内容才能理解本规范。某些基本规则采用大写形式，如 SP、LWS、HTAB、CRLF、DIGIT、ALPHA 等。定义中使用尖括号以澄清规则名的使用。

方括号的使用在语法上是冗余的。它用作语义提示，表明特定参数在使用时为可选。

## 25.1 基本规则

以下规则贯穿本规范，用于描述基本解析结构。US-ASCII 编码字符集由 ANSI X3.4-1986 定义。

```text
      alphanum  =  ALPHA / DIGIT
```

若干规则引自 RFC 2396 `[5]`，但已更新以符合 RFC 2234 `[10]`。这些规则包括：

```text
      reserved    =  ";" / "/" / "?" / ":" / "@" / "&" / "=" / "+"
                     / "$" / ","
      unreserved  =  alphanum / mark
      mark        =  "-" / "_" / "." / "!" / "~" / "*" / "'"
                     / "(" / ")"
      escaped     =  "%" HEXDIG HEXDIG
```

若续行以空格或水平制表符开头，则 SIP 头字段值可折行至多行。所有线性空白（包括折行）与 SP 具有相同语义。接收方**可以**在解释字段值或向下游转发消息前，将任何线性空白替换为单个 SP。其行为应与 RFC 2616 `[8]` 所述的 HTTP/1.1 完全一致。当线性空白为可选时（通常位于 token 与分隔符之间），使用 SWS 结构。

```text
      LWS  =  [*WSP CRLF] 1*WSP ; linear whitespace
      SWS  =  [LWS] ; sep whitespace
```

为将头字段名称与其余值分隔，使用冒号；按上述规则，冒号前允许空白但不允许换行，冒号后允许包括换行在内的空白。HCOLON 定义此结构。

```text
      HCOLON  =  *( SP / HTAB ) ":" SWS
```

TEXT-UTF8 规则仅用于描述性字段内容以及不拟由消息解析器解释的值。`*TEXT-UTF8` 的单词包含 UTF-8 字符集（RFC 2279 `[7]`）中的字符。TEXT-UTF8-TRIM 规则用于非带引号字符串的描述性字段内容，其中前导与尾随 LWS 无意义。在这方面，SIP 与使用 ISO 8859-1 字符集的 HTTP 不同。

```text
      TEXT-UTF8-TRIM  =  1*TEXT-UTF8char *(*LWS TEXT-UTF8char)
      TEXT-UTF8char   =  %x21-7E / UTF8-NONASCII
      UTF8-NONASCII   =  %xC0-DF 1UTF8-CONT
                      /  %xE0-EF 2UTF8-CONT
                      /  %xF0-F7 3UTF8-CONT
                      /  %xF8-Fb 4UTF8-CONT
                      /  %xFC-FD 5UTF8-CONT
      UTF8-CONT       =  %x80-BF
```

TEXT-UTF8-TRIM 定义中允许出现 CRLF，仅作为头字段续行的一部分。预期折行 LWS 在解释 TEXT-UTF8-TRIM 值之前将被替换为单个 SP。

若干协议元素使用十六进制数字字符。某些元素（认证）强制十六进制字母为小写。

```text
      LHEX  =  DIGIT / %x61-66 ;lowercase a-f
```

许多 SIP 头字段值由以 LWS 或特殊字符分隔的单词组成。除非另有说明，token 不区分大小写。若要在参数值中使用这些特殊字符，**必须**将其置于带引号的字符串中。word 结构用于 Call-ID，以允许使用大多数分隔符。

```text
      token       =  1*(alphanum / "-" / "." / "!" / "%" / "*"
                     / "_" / "+" / "`" / "'" / "~" )
      separators  =  "(" / ")" / "<" / ">" / "@" /
                     "," / ";" / ":" / "\" / DQUOTE /
                     "/" / "[" / "]" / "?" / "=" /
                     "{" / "}" / SP / HTAB
      word        =  1*(alphanum / "-" / "." / "!" / "%" / "*" /
                     "_" / "+" / "`" / "'" / "~" /
                     "(" / ")" / "<" / ">" /
                     ":" / "\" / DQUOTE /
                     "/" / "[" / "]" / "?" /
                     "{" / "}" )
```

当使用 token 或在元素之间使用分隔符时，这些字符前后通常允许出现空白：

```text
      STAR    =  SWS "*" SWS ; asterisk
      SLASH   =  SWS "/" SWS ; slash
      EQUAL   =  SWS "=" SWS ; equal
      LPAREN  =  SWS "(" SWS ; left parenthesis
      RPAREN  =  SWS ")" SWS ; right parenthesis
      RAQUOT  =  ">" SWS ; right angle quote
      LAQUOT  =  SWS "<"; left angle quote
      COMMA   =  SWS "," SWS ; comma
      SEMI    =  SWS ";" SWS ; semicolon
      COLON   =  SWS ":" SWS ; colon
      LDQUOT  =  SWS DQUOTE; open double quotation mark
      RDQUOT  =  DQUOTE SWS ; close double quotation mark
```

某些 SIP 头字段中可用括号包围注释文本以包含注释。仅在字段值定义中包含 `"comment"` 的字段中允许注释。在所有其他字段中，括号被视为字段值的一部分。

```text
      comment  =  LPAREN *(ctext / quoted-pair / comment) RPAREN
      ctext    =  %x21-27 / %x2A-5B / %x5D-7E / UTF8-NONASCII
                  / LWS
```

`ctext` 包含除左右括号与反斜杠之外的所有字符。若文本字符串用双引号括起，则被解析为单个单词。在带引号字符串中，引号 `"` 与反斜杠 `\` 需要转义。

```text
      quoted-string  =  SWS DQUOTE *(qdtext / quoted-pair ) DQUOTE
      qdtext         =  LWS / %x21 / %x23-5B / %x5D-7E
                        / UTF8-NONASCII
```

反斜杠字符（`"\")` **可以**仅用于 quoted-string 与 comment 结构中，作为单字符引用机制。与 HTTP/1.1 不同，CR 与 LF 字符不能通过此机制转义，以免与折行及头字段分隔冲突。

```text
quoted-pair  =  "\" (%x00-09 / %x0B-0C
                / %x0E-7F)
```

```text
SIP-URI          =  "sip:" [ userinfo ] hostport
                    uri-parameters [ headers ]
SIPS-URI         =  "sips:" [ userinfo ] hostport
                    uri-parameters [ headers ]
userinfo         =  ( user / telephone-subscriber ) [ ":" password ] "@"
user             =  1*( unreserved / escaped / user-unreserved )
user-unreserved  =  "&" / "=" / "+" / "$" / "," / ";" / "?" / "/"
password         =  *( unreserved / escaped /
                    "&" / "=" / "+" / "$" / "," )
hostport         =  host [ ":" port ]
host             =  hostname / IPv4address / IPv6reference
hostname         =  *( domainlabel "." ) toplabel [ "." ]
domainlabel      =  alphanum
                    / alphanum *( alphanum / "-" ) alphanum
toplabel         =  ALPHA / ALPHA *( alphanum / "-" ) alphanum
```

```text
IPv4address    =  1*3DIGIT "." 1*3DIGIT "." 1*3DIGIT "." 1*3DIGIT
IPv6reference  =  "[" IPv6address "]"
IPv6address    =  hexpart [ ":" IPv4address ]
hexpart        =  hexseq / hexseq "::" [ hexseq ] / "::" [ hexseq ]
hexseq         =  hex4 *( ":" hex4)
hex4           =  1*4HEXDIG
port           =  1*DIGIT
```

`telephone-subscriber` 的 BNF 见 RFC 2806 `[9]`。但注意，其中允许出现而 SIP URI 的 user 部分不允许出现的任何字符，**必须**转义。

```text
uri-parameters    =  *( ";" uri-parameter)
uri-parameter     =  transport-param / user-param / method-param
                     / ttl-param / maddr-param / lr-param / other-param
transport-param   =  "transport="
                     ( "udp" / "tcp" / "sctp" / "tls"
                     / other-transport)
other-transport   =  token
user-param        =  "user=" ( "phone" / "ip" / other-user)
other-user        =  token
method-param      =  "method=" Method
ttl-param         =  "ttl=" ttl
maddr-param       =  "maddr=" host
lr-param          =  "lr"
other-param       =  pname [ "=" pvalue ]
pname             =  1*paramchar
pvalue            =  1*paramchar
paramchar         =  param-unreserved / unreserved / escaped
param-unreserved  =  "[" / "]" / "/" / ":" / "&" / "+" / "$"
```

```text
headers         =  "?" header *( "&" header )
header          =  hname "=" hvalue
hname           =  1*( hnv-unreserved / unreserved / escaped )
hvalue          =  *( hnv-unreserved / unreserved / escaped )
hnv-unreserved  =  "[" / "]" / "/" / "?" / ":" / "+" / "$"
```

```text
SIP-message    =  Request / Response
Request        =  Request-Line
                  *( message-header )
                  CRLF
                  [ message-body ]
Request-Line   =  Method SP Request-URI SP SIP-Version CRLF
Request-URI    =  SIP-URI / SIPS-URI / absoluteURI
absoluteURI    =  scheme ":" ( hier-part / opaque-part )
hier-part      =  ( net-path / abs-path ) [ "?" query ]
net-path       =  "//" authority [ abs-path ]
abs-path       =  "/" path-segments
```

```text
opaque-part    =  uric-no-slash *uric
uric           =  reserved / unreserved / escaped
uric-no-slash  =  unreserved / escaped / ";" / "?" / ":" / "@"
                  / "&" / "=" / "+" / "$" / ","
path-segments  =  segment *( "/" segment )
segment        =  *pchar *( ";" param )
param          =  *pchar
pchar          =  unreserved / escaped /
                  ":" / "@" / "&" / "=" / "+" / "$" / ","
scheme         =  ALPHA *( ALPHA / DIGIT / "+" / "-" / "." )
authority      =  srvr / reg-name
srvr           =  [ [ userinfo "@" ] hostport ]
reg-name       =  1*( unreserved / escaped / "$" / ","
                  / ";" / ":" / "@" / "&" / "=" / "+" )
query          =  *uric
SIP-Version    =  "SIP" "/" 1*DIGIT "." 1*DIGIT
```

```text
message-header  =  (Accept
                /  Accept-Encoding
                /  Accept-Language
                /  Alert-Info
                /  Allow
                /  Authentication-Info
                /  Authorization
                /  Call-ID
                /  Call-Info
                /  Contact
                /  Content-Disposition
                /  Content-Encoding
                /  Content-Language
                /  Content-Length
                /  Content-Type
                /  CSeq
                /  Date
                /  Error-Info
                /  Expires
                /  From
                /  In-Reply-To
                /  Max-Forwards
                /  MIME-Version
                /  Min-Expires
                /  Organization
                /  Priority
                /  Proxy-Authenticate
                /  Proxy-Authorization
                /  Proxy-Require
                /  Record-Route
                /  Reply-To
```

```text
                /  Require
                /  Retry-After
                /  Route
                /  Server
                /  Subject
                /  Supported
                /  Timestamp
                /  To
                /  Unsupported
                /  User-Agent
                /  Via
                /  Warning
                /  WWW-Authenticate
                /  extension-header) CRLF
```

```text
INVITEm           =  %x49.4E.56.49.54.45 ; INVITE in caps
ACKm              =  %x41.43.4B ; ACK in caps
OPTIONSm          =  %x4F.50.54.49.4F.4E.53 ; OPTIONS in caps
BYEm              =  %x42.59.45 ; BYE in caps
CANCELm           =  %x43.41.4E.43.45.4C ; CANCEL in caps
REGISTERm         =  %x52.45.47.49.53.54.45.52 ; REGISTER in caps
Method            =  INVITEm / ACKm / OPTIONSm / BYEm
                     / CANCELm / REGISTERm
                     / extension-method
extension-method  =  token
Response          =  Status-Line
                     *( message-header )
                     CRLF
                     [ message-body ]
```

```text
Status-Line     =  SIP-Version SP Status-Code SP Reason-Phrase CRLF
Status-Code     =  Informational
               /   Redirection
               /   Success
               /   Client-Error
               /   Server-Error
               /   Global-Failure
               /   extension-code
extension-code  =  3DIGIT
Reason-Phrase   =  *(reserved / unreserved / escaped
                   / UTF8-NONASCII / UTF8-CONT / SP / HTAB)
```

```text
Informational  =  "100"  ;  Trying
              /   "180"  ;  Ringing
              /   "181"  ;  Call Is Being Forwarded
              /   "182"  ;  Queued
              /   "183"  ;  Session Progress
```

```text
Success  =  "200"  ;  OK
```

```text
Redirection  =  "300"  ;  Multiple Choices
            /   "301"  ;  Moved Permanently
            /   "302"  ;  Moved Temporarily
            /   "305"  ;  Use Proxy
            /   "380"  ;  Alternative Service
```

```text
Client-Error  =  "400"  ;  Bad Request
             /   "401"  ;  Unauthorized
             /   "402"  ;  Payment Required
             /   "403"  ;  Forbidden
             /   "404"  ;  Not Found
             /   "405"  ;  Method Not Allowed
             /   "406"  ;  Not Acceptable
             /   "407"  ;  Proxy Authentication Required
             /   "408"  ;  Request Timeout
             /   "410"  ;  Gone
             /   "413"  ;  Request Entity Too Large
             /   "414"  ;  Request-URI Too Large
             /   "415"  ;  Unsupported Media Type
             /   "416"  ;  Unsupported URI Scheme
             /   "420"  ;  Bad Extension
             /   "421"  ;  Extension Required
             /   "423"  ;  Interval Too Brief
             /   "480"  ;  Temporarily not available
             /   "481"  ;  Call Leg/Transaction Does Not Exist
             /   "482"  ;  Loop Detected
             /   "483"  ;  Too Many Hops
             /   "484"  ;  Address Incomplete
             /   "485"  ;  Ambiguous
             /   "486"  ;  Busy Here
             /   "487"  ;  Request Terminated
             /   "488"  ;  Not Acceptable Here
             /   "491"  ;  Request Pending
             /   "493"  ;  Undecipherable
```

```text
Server-Error  =  "500"  ;  Internal Server Error
             /   "501"  ;  Not Implemented
             /   "502"  ;  Bad Gateway
             /   "503"  ;  Service Unavailable
             /   "504"  ;  Server Time-out
             /   "505"  ;  SIP Version not supported
             /   "513"  ;  Message Too Large
```

```text
Global-Failure  =  "600"  ;  Busy Everywhere
               /   "603"  ;  Decline
               /   "604"  ;  Does not exist anywhere
               /   "606"  ;  Not Acceptable
```

```text
Accept         =  "Accept" HCOLON
                   [ accept-range *(COMMA accept-range) ]
accept-range   =  media-range *(SEMI accept-param)
media-range    =  ( "*/*"
                  / ( m-type SLASH "*" )
                  / ( m-type SLASH m-subtype )
                  ) *( SEMI m-parameter )
accept-param   =  ("q" EQUAL qvalue) / generic-param
qvalue         =  ( "0" [ "." 0*3DIGIT ] )
                  / ( "1" [ "." 0*3("0") ] )
generic-param  =  token [ EQUAL gen-value ]
gen-value      =  token / host / quoted-string
```

```text
Accept-Encoding  =  "Accept-Encoding" HCOLON
                     [ encoding *(COMMA encoding) ]
encoding         =  codings *(SEMI accept-param)
codings          =  content-coding / "*"
content-coding   =  token
```

```text
Accept-Language  =  "Accept-Language" HCOLON
                     [ language *(COMMA language) ]
language         =  language-range *(SEMI accept-param)
language-range   =  ( ( 1*8ALPHA *( "-" 1*8ALPHA ) ) / "*" )
```

```text
Alert-Info   =  "Alert-Info" HCOLON alert-param *(COMMA alert-param)
alert-param  =  LAQUOT absoluteURI RAQUOT *( SEMI generic-param )
```

```text
Allow  =  "Allow" HCOLON [Method *(COMMA Method)]
```

```text
Authorization     =  "Authorization" HCOLON credentials
credentials       =  ("Digest" LWS digest-response)
                     / other-response
digest-response   =  dig-resp *(COMMA dig-resp)
dig-resp          =  username / realm / nonce / digest-uri
                      / dresponse / algorithm / cnonce
                      / opaque / message-qop
                      / nonce-count / auth-param
username          =  "username" EQUAL username-value
username-value    =  quoted-string
digest-uri        =  "uri" EQUAL LDQUOT digest-uri-value RDQUOT
digest-uri-value  =  rquest-uri ; Equal to request-uri as specified
                     by HTTP/1.1
message-qop       =  "qop" EQUAL qop-value
```

```text
cnonce            =  "cnonce" EQUAL cnonce-value
cnonce-value      =  nonce-value
nonce-count       =  "nc" EQUAL nc-value
nc-value          =  8LHEX
dresponse         =  "response" EQUAL request-digest
request-digest    =  LDQUOT 32LHEX RDQUOT
auth-param        =  auth-param-name EQUAL
                     ( token / quoted-string )
auth-param-name   =  token
other-response    =  auth-scheme LWS auth-param
                     *(COMMA auth-param)
auth-scheme       =  token
```

```text
Authentication-Info  =  "Authentication-Info" HCOLON ainfo
                        *(COMMA ainfo)
ainfo                =  nextnonce / message-qop
                         / response-auth / cnonce
                         / nonce-count
nextnonce            =  "nextnonce" EQUAL nonce-value
response-auth        =  "rspauth" EQUAL response-digest
response-digest      =  LDQUOT *LHEX RDQUOT
```

```text
Call-ID  =  ( "Call-ID" / "i" ) HCOLON callid
callid   =  word [ "@" word ]
```

```text
Call-Info   =  "Call-Info" HCOLON info *(COMMA info)
info        =  LAQUOT absoluteURI RAQUOT *( SEMI info-param)
info-param  =  ( "purpose" EQUAL ( "icon" / "info"
               / "card" / token ) ) / generic-param
```

```text
Contact        =  ("Contact" / "m" ) HCOLON
                  ( STAR / (contact-param *(COMMA contact-param)))
contact-param  =  (name-addr / addr-spec) *(SEMI contact-params)
name-addr      =  [ display-name ] LAQUOT addr-spec RAQUOT
addr-spec      =  SIP-URI / SIPS-URI / absoluteURI
display-name   =  *(token LWS)/ quoted-string
```

```text
contact-params     =  c-p-q / c-p-expires
                      / contact-extension
c-p-q              =  "q" EQUAL qvalue
c-p-expires        =  "expires" EQUAL delta-seconds
contact-extension  =  generic-param
delta-seconds      =  1*DIGIT
```

```text
Content-Disposition   =  "Content-Disposition" HCOLON
                         disp-type *( SEMI disp-param )
disp-type             =  "render" / "session" / "icon" / "alert"
                         / disp-extension-token
```

```text
disp-param            =  handling-param / generic-param
handling-param        =  "handling" EQUAL
                         ( "optional" / "required"
                         / other-handling )
other-handling        =  token
disp-extension-token  =  token
```

```text
Content-Encoding  =  ( "Content-Encoding" / "e" ) HCOLON
                     content-coding *(COMMA content-coding)
```

```text
Content-Language  =  "Content-Language" HCOLON
                     language-tag *(COMMA language-tag)
language-tag      =  primary-tag *( "-" subtag )
primary-tag       =  1*8ALPHA
subtag            =  1*8ALPHA
```

```text
Content-Length  =  ( "Content-Length" / "l" ) HCOLON 1*DIGIT
Content-Type     =  ( "Content-Type" / "c" ) HCOLON media-type
media-type       =  m-type SLASH m-subtype *(SEMI m-parameter)
m-type           =  discrete-type / composite-type
discrete-type    =  "text" / "image" / "audio" / "video"
                    / "application" / extension-token
composite-type   =  "message" / "multipart" / extension-token
extension-token  =  ietf-token / x-token
ietf-token       =  token
x-token          =  "x-" token
m-subtype        =  extension-token / iana-token
iana-token       =  token
m-parameter      =  m-attribute EQUAL m-value
m-attribute      =  token
m-value          =  token / quoted-string
```

```text
CSeq  =  "CSeq" HCOLON 1*DIGIT LWS Method
```

```text
Date          =  "Date" HCOLON SIP-date
SIP-date      =  rfc1123-date
rfc1123-date  =  wkday "," SP date1 SP time SP "GMT"
date1         =  2DIGIT SP month SP 4DIGIT
                 ; day month year (e.g., 02 Jun 1982)
time          =  2DIGIT ":" 2DIGIT ":" 2DIGIT
                 ; 00:00:00 - 23:59:59
wkday         =  "Mon" / "Tue" / "Wed"
                 / "Thu" / "Fri" / "Sat" / "Sun"
month         =  "Jan" / "Feb" / "Mar" / "Apr"
                 / "May" / "Jun" / "Jul" / "Aug"
                 / "Sep" / "Oct" / "Nov" / "Dec"
```

```text
Error-Info  =  "Error-Info" HCOLON error-uri *(COMMA error-uri)
```

```text
error-uri   =  LAQUOT absoluteURI RAQUOT *( SEMI generic-param )
```

```text
Expires     =  "Expires" HCOLON delta-seconds
From        =  ( "From" / "f" ) HCOLON from-spec
from-spec   =  ( name-addr / addr-spec )
               *( SEMI from-param )
from-param  =  tag-param / generic-param
tag-param   =  "tag" EQUAL token
```

```text
In-Reply-To  =  "In-Reply-To" HCOLON callid *(COMMA callid)
```

```text
Max-Forwards  =  "Max-Forwards" HCOLON 1*DIGIT
```

```text
MIME-Version  =  "MIME-Version" HCOLON 1*DIGIT "." 1*DIGIT
```

```text
Min-Expires  =  "Min-Expires" HCOLON delta-seconds
```

```text
Organization  =  "Organization" HCOLON [TEXT-UTF8-TRIM]
```

```text
Priority        =  "Priority" HCOLON priority-value
priority-value  =  "emergency" / "urgent" / "normal"
                   / "non-urgent" / other-priority
other-priority  =  token
```

```text
Proxy-Authenticate  =  "Proxy-Authenticate" HCOLON challenge
challenge           =  ("Digest" LWS digest-cln *(COMMA digest-cln))
                       / other-challenge
other-challenge     =  auth-scheme LWS auth-param
                       *(COMMA auth-param)
digest-cln          =  realm / domain / nonce
                        / opaque / stale / algorithm
                        / qop-options / auth-param
realm               =  "realm" EQUAL realm-value
realm-value         =  quoted-string
domain              =  "domain" EQUAL LDQUOT URI
                       *( 1*SP URI ) RDQUOT
URI                 =  absoluteURI / abs-path
nonce               =  "nonce" EQUAL nonce-value
nonce-value         =  quoted-string
opaque              =  "opaque" EQUAL quoted-string
stale               =  "stale" EQUAL ( "true" / "false" )
algorithm           =  "algorithm" EQUAL ( "MD5" / "MD5-sess"
                       / token )
qop-options         =  "qop" EQUAL LDQUOT qop-value
                       *("," qop-value) RDQUOT
qop-value           =  "auth" / "auth-int" / token
```

```text
Proxy-Authorization  =  "Proxy-Authorization" HCOLON credentials
```

```text
Proxy-Require  =  "Proxy-Require" HCOLON option-tag
                  *(COMMA option-tag)
option-tag     =  token
```

```text
Record-Route  =  "Record-Route" HCOLON rec-route *(COMMA rec-route)
rec-route     =  name-addr *( SEMI rr-param )
rr-param      =  generic-param
```

```text
Reply-To      =  "Reply-To" HCOLON rplyto-spec
rplyto-spec   =  ( name-addr / addr-spec )
                 *( SEMI rplyto-param )
rplyto-param  =  generic-param
Require       =  "Require" HCOLON option-tag *(COMMA option-tag)
```

```text
Retry-After  =  "Retry-After" HCOLON delta-seconds
                [ comment ] *( SEMI retry-param )
retry-param  =  ("duration" EQUAL delta-seconds)
                / generic-param
```

```text
Route        =  "Route" HCOLON route-param *(COMMA route-param)
route-param  =  name-addr *( SEMI rr-param )
```

```text
Server           =  "Server" HCOLON server-val *(LWS server-val)
server-val       =  product / comment
product          =  token [SLASH product-version]
product-version  =  token
```

```text
Subject  =  ( "Subject" / "s" ) HCOLON [TEXT-UTF8-TRIM]
```

```text
Supported  =  ( "Supported" / "k" ) HCOLON
              [option-tag *(COMMA option-tag)]
```

```text
Timestamp  =  "Timestamp" HCOLON 1*(DIGIT)
               [ "." *(DIGIT) ] [ LWS delay ]
delay      =  *(DIGIT) [ "." *(DIGIT) ]
```

```text
To        =  ( "To" / "t" ) HCOLON ( name-addr
             / addr-spec ) *( SEMI to-param )
to-param  =  tag-param / generic-param
```

```text
Unsupported  =  "Unsupported" HCOLON option-tag *(COMMA option-tag)
User-Agent  =  "User-Agent" HCOLON server-val *(LWS server-val)
```

```text
Via               =  ( "Via" / "v" ) HCOLON via-parm *(COMMA via-parm)
via-parm          =  sent-protocol LWS sent-by *( SEMI via-params )
via-params        =  via-ttl / via-maddr
                     / via-received / via-branch
                     / via-extension
via-ttl           =  "ttl" EQUAL ttl
via-maddr         =  "maddr" EQUAL host
via-received      =  "received" EQUAL (IPv4address / IPv6address)
via-branch        =  "branch" EQUAL token
via-extension     =  generic-param
sent-protocol     =  protocol-name SLASH protocol-version
                     SLASH transport
protocol-name     =  "SIP" / token
protocol-version  =  token
transport         =  "UDP" / "TCP" / "TLS" / "SCTP"
                     / other-transport
sent-by           =  host [ COLON port ]
ttl               =  1*3DIGIT ; 0 to 255
```

```text
Warning        =  "Warning" HCOLON warning-value *(COMMA warning-value)
warning-value  =  warn-code SP warn-agent SP warn-text
warn-code      =  3DIGIT
warn-agent     =  hostport / pseudonym
                  ;  the name or pseudonym of the server adding
                  ;  the Warning header, for use in debugging
warn-text      =  quoted-string
pseudonym      =  token
```

```text
WWW-Authenticate  =  "WWW-Authenticate" HCOLON challenge
```

```text
extension-header  =  header-name HCOLON header-value
header-name       =  token
header-value      =  *(TEXT-UTF8char / UTF8-CONT / LWS)
message-body  =  *OCTET
```

# 26 安全考量：威胁模型与安全使用建议

SIP 并非一种易于保障安全的协议。它对中介网元的依赖、多方面的信任关系、预期在毫无信任关系的网元之间使用，以及用户对用户的操作方式，都使安全远非易事。我们需要能够在当前即可部署、无需广泛协调、适用于多种环境与用途的安全方案。为满足这些多样化需求，需要若干适用于 SIP 不同方面与不同用途的独立机制。

注意，SIP 信令本身的安全性与和 SIP 协同使用的协议（如 RTP）的安全性无关，也与 SIP 可能承载的特定消息体的安全含义无关（尽管 MIME 安全在保护 SIP 方面发挥重要作用）。与会话关联的任何媒体都可以独立于相关 SIP 信令进行端到端加密。媒体加密超出本文档范围。

以下考量首先检视一组经典威胁模型，以宽泛地识别 SIP 的安全需求；随后详述应对这些威胁所需的安全服务，并解释可用于提供这些服务的若干安全机制；接着列举对 SIP 实现者的要求，并给出可运用这些安全机制提升 SIP 安全性的示例部署；最后以若干关于隐私的说明结束本节。

## 26.1 攻击与威胁模型

本节详述若干在大多数 SIP 部署中可能常见的威胁。选择这些威胁专门用于说明 SIP 所需的各项安全服务。

以下示例绝不构成针对 SIP 威胁的穷尽列表；它们只是「经典」威胁，用以说明对特定安全服务的需求，这些服务有潜力防止整类威胁。

这些攻击假设攻击者有可能读取网络上的任何数据包——预期 SIP 将频繁用于公共互联网。网络上的攻击者可能能够修改数据包（或许在某个被攻陷的中介处）。攻击者可能企图窃取服务、窃听通信或破坏会话。

### 26.1.1 注册劫持

SIP 注册机制允许 UA 向注册服务器表明自身是某用户（由记录地址指定）所在的设备。注册服务器评估 REGISTER 消息 From 头字段中所声明的身份，以判断该请求是否可修改 To 头字段中记录地址对应的联系地址。虽然这两个字段通常相同，但在许多有效部署中，第三方可代表用户注册联系地址。

然而，SIP 请求的 From 头字段可由 UA 所有者任意修改，这为恶意注册敞开了大门。若攻击者成功冒充有权更改某记录地址关联联系地址的一方，例如可注销某 URI 所有现有联系地址，再将其自身设备注册为相应联系地址，从而将发往受影响用户的全部请求引向攻击者设备。

此类威胁属于依赖请求发起方缺乏密码学保证的一大类威胁。任何代表有价值服务的 SIP UAS（例如将 SIP 请求与传统电话呼叫互通的网关）都可能希望通过认证收到的请求来控制对其资源的访问。即使是最终用户 UA（例如 SIP 电话），也有兴趣确认请求发起方的身份。

此威胁说明需要使 SIP 网元能够认证请求发起方的安全服务。

### 26.1.2 冒充服务器

请求的目标域通常在 Request-URI 中指定。UA 通常直接联系该域中的服务器以投递请求。然而，始终存在攻击者冒充远端服务器、使 UA 请求被其他方截获的可能性。

例如，考虑某域 `chicago.com` 的重定向服务器冒充另一域 `biloxi.com` 的重定向服务器。UA 向 `biloxi.com` 发送请求，但 `chicago.com` 的重定向服务器以伪造响应应答，该响应带有看似来自 `biloxi.com` 的适当 SIP 头字段。重定向响应中伪造的联系地址可能将发起方 UA 引导至不当或不安全的资源，或干脆使发往 `biloxi.com` 的请求无法成功。

此类威胁家族成员众多，其中许多十分严重。作为注册劫持威胁的反面，考虑如下情形：发往 `biloxi.com` 的注册被 `chicago.com` 截获，后者以伪造的 `301 (Moved Permanently)` 响应回复被截获的注册。该响应看似来自 `biloxi.com`，却指定 `chicago.com` 为合适的注册服务器。于是发起方 UA 后续所有 REGISTER 请求都将发往 `chicago.com`。

防范此类威胁需要一种使 UA 能够认证其发送请求之服务器的手段。

### 26.1.3 篡改消息体

通常，SIP UA 会通过可信代理服务器路由请求。无论这种信任如何建立（代理认证在本节其他地方讨论），UA 可能信任代理服务器来路由请求，但不信任其检查或修改该请求中包含的消息体。

考虑一个使用 SIP 消息体为媒体会话传送会话加密密钥的 UA。尽管它信任所联系域的代理服务器能正确投递信令，但可能不希望该域的管理员能够解密后续任何媒体会话。更糟的是，若代理服务器怀有主动恶意，它可能修改会话密钥，充当中间人，或改变发起方 UA 所要求的安全特性。

此类威胁不仅适用于会话密钥，也适用于在 SIP 中端到端承载的几乎所有可想象形式的内容，包括应向用户呈现的 MIME 消息体、SDP 或封装的电话信令等。例如，攻击者可能试图修改 SDP 消息体，将 RTP 媒体流指向窃听设备，以窃听后续语音通信。

还应注意，SIP 中某些头字段具有端到端意义，例如 Subject。UA 可能同样希望保护这些头字段与消息体（例如恶意中介更改 Subject 头字段可能使重要请求看似垃圾邮件）。然而，由于请求路由过程中许多头字段会被代理服务器合法检查或更改，并非所有头字段都应端到端保护。

基于这些原因，UA 可能希望端到端保护 SIP 消息体，并在有限情况下保护头字段。消息体所需的安全服务包括机密性、完整性与认证。这些端到端服务应独立于保护与代理服务器等中介交互之手段。

### 26.1.4 拆除会话

一旦通过初始消息建立对话，后续请求即可修改对话和/或会话的状态。会话中的主体必须能够确信此类请求并非攻击者伪造，这一点至关重要。

考虑如下情形：第三方攻击者截获双方对话的部分初始消息以获知会话参数（To tag、From tag 等），随后向会话中插入 BYE 请求。攻击者可选择伪造该请求使其看似来自任一参与者。一旦目标收到 BYE，会话将被过早拆除。

类似的会话中威胁还包括发送伪造的 re-INVITE 以改变会话（可能降低会话安全性，或作为窃听攻击的一部分重定向媒体流）。

对此威胁最有效的对策是认证 BYE 的发送方。在此情形下，接收方只需知道 BYE 来自与之建立相应对话的同一方（而不必确定发送方的绝对身份）。此外，若攻击者因机密性而无法获知会话参数，则无法伪造 BYE。不过，某些中介（如代理服务器）在会话建立时需要检查这些参数。

### 26.1.5 拒绝服务与放大攻击

拒绝服务攻击通常通过向特定网元接口灌入过量网络流量，使其不可用。分布式拒绝服务攻击使一个网络用户能够驱使多个网络主机向目标主机发送大量流量。

在许多架构中，SIP 代理服务器面向公共互联网，以接受来自全球 IP 端点的请求。SIP 为分布式拒绝服务攻击创造了若干潜在机会，SIP 系统的实现者与运营者必须认识并应对这些机会。

攻击者可构造伪造请求，包含伪造的源 IP 地址以及相应 Via 头字段，将目标主机标识为请求发起方，随后将此请求发送给大量 SIP 网元，从而利用无辜的 SIP UA 或代理生成指向目标主机的拒绝服务流量。

类似地，攻击者可在请求中使用伪造的 Route 头字段值标识目标主机，随后将此类消息发送给分叉代理，以放大发往目标的消息量。

当攻击者确信请求所发起的 SIP 对话将导致大量反方向事务时，Record-Route 也可用于类似效果。

若注册服务器未对 REGISTER 请求进行适当的认证与授权，将引发多种拒绝服务攻击。攻击者可注销某管理域中部分或全部用户，使其无法被邀请加入新会话。攻击者还可为给定记录地址注册大量指向同一主机的联系地址，从而将注册服务器及相关代理服务器用作拒绝服务攻击的放大器。攻击者也可能试图通过注册海量绑定来耗尽注册服务器的内存与磁盘资源。

使用组播传输 SIP 请求会大幅增加拒绝服务攻击的潜在可能。

这些问题表明，总体上需要定义能够最小化拒绝服务风险的架构，并且在推荐安全机制时需留意此类攻击。

## 26.2 安全机制

由上述威胁可知，SIP 协议所需的基本安全服务为：保护消息的机密性与完整性、防止重放攻击或消息欺骗、为会话参与者提供认证与隐私，以及防止拒绝服务攻击。SIP 消息内的消息体另行需要机密性、完整性与认证等安全服务。

SIP 尽可能复用源自 HTTP 与 SMTP 领域的现有安全模型，而非定义 SIP 专有的新安全机制。

全消息加密是保护信令机密性的最佳手段——它还能保证消息不被任何恶意中介修改。然而，SIP 请求与响应不能简单地整体端到端加密，因为 Request-URI、Route 与 Via 等消息字段在大多数网络架构中需要对代理可见，才能正确路由 SIP 请求。注意，为使 SIP 正常工作，代理服务器还必须修改消息的某些部分（例如添加 Via 头字段值）。因此，SIP UA 必须在某种程度上信任代理服务器。为此，推荐针对 SIP 的低层安全机制：在逐跳基础上加密线路上的整个 SIP 请求或响应，并使端点能够验证其发送请求之代理服务器的身份。

SIP 网元还需要以安全方式相互识别。当 SIP 端点向对端 UA 或代理服务器声明其用户身份时，该身份应能以某种方式被验证。SIP 提供密码学认证机制以满足此需求。

针对 SIP 消息体的独立安全机制，提供了端到端双向认证的替代手段，并限制了用户代理必须信任中介的程度。

### 26.2.1 传输层与网络层安全

传输层或网络层安全对信令流量加密，保证消息的机密性与完整性。

建立低层安全时通常使用证书，这些证书在许多架构中也可用于提供认证手段。

在传输层与网络层提供安全的两种常见方案分别是 TLS `[25]` 与 IPSec `[26]`。

IPSec 是一组网络层协议工具，合起来可作为传统 IP（Internet Protocol）的安全替代。IPSec 最常用于一组主机或管理域之间已存在信任关系的架构。IPSec 通常实现于主机的操作系统层，或实现于安全网关上，为其从特定接口收到的所有流量提供机密性与完整性（如 VPN 架构中）。IPSec 也可逐跳使用。

在许多架构中 IPSec 无需与 SIP 应用集成；当难以直接向 SIP 主机添加安全性时，IPSec 可能最适合此类部署。与首跳代理服务器具有预共享密钥关系的 UA 也是使用 IPSec 的理想候选。任何将 IPSec 用于 SIP 的部署都需要一份 IPSec profile，描述保护 SIP 所需的协议工具。本文档不提供此类 profile。

TLS 在面向连接的协议（在本文档中即 TCP）之上提供传输层安全；`"tls"`（表示基于 TCP 的 TLS）可在 Via 头字段值或 SIP-URI 中指定为期望的传输协议。TLS 最适合需要逐跳安全、且主机之间无预存信任关联的架构。例如，Alice 信任其本地代理服务器，后者经证书交换后决定信任 Bob 的本地代理服务器，而 Bob 信任它，于是 Bob 与 Alice 可安全通信。

TLS 必须与 SIP 应用紧密耦合。注意，SIP 中传输机制是逐跳指定的，因此通过 TLS 向代理服务器发送请求的 UA 无法保证端到端都使用 TLS。

当 TLS 用于 SIP 应用时，实现者**必须**至少支持 `TLS_RSA_WITH_AES_128_CBC_SHA` 密码套件 `[6]`。为向后兼容，代理服务器、重定向服务器与注册服务器**应当**支持 `TLS_RSA_WITH_3DES_EDE_CBC_SHA`。实现者**可以**支持任何其他密码套件。

### 26.2.2 SIPS URI Scheme

SIPS URI scheme 遵循 SIP URI 的语法（见 19 描述），只是 scheme 字符串为 `"sips"` 而非 `"sip"`。然而 SIPS 的语义与 SIP URI 截然不同。SIPS 允许资源指明应以安全方式被访问。

SIPS URI 可用作某特定用户的记录地址——即用户规范性的 URI（印在名片上、其请求的 From 头字段中、REGISTER 请求的 To 头字段中）。当用作请求的 Request-URI 时，SIPS scheme 表示请求转发的每一跳（直至请求到达对 Request-URI 的域部分负责的 SIP 实体）**必须**以 TLS 保护；一旦到达相关域，即按本地安全与路由策略处理，很可能对通往 UAS 的最后一跳也使用 TLS。当由请求发起方使用时（例如其采用 SIPS URI 作为目标的记录地址），SIPS 要求通往目标域的整个请求路径均如此保护。

除 Request-URI 之外，SIPS scheme 也适用于当今 SIP 中使用 SIP URI 的许多其他方式，包括记录地址、联系地址（Contact 头字段内容，含 REGISTER 方法中的 Contact）以及 Route 头字段。在每一种情形中，SIPS URI scheme 都使这些既有字段能够指定安全资源。在任何这些上下文中解引用 SIPS URI 的方式各有其安全属性，详见 `[4]`。

使用 SIPS 特别要求**应当**采用双向 TLS 认证，也**应当**采用 `TLS_RSA_WITH_AES_128_CBC_SHA` 密码套件。认证过程中收到的证书**应当**用客户端持有的根证书验证；证书验证失败**应当**导致请求失败。

- 注意，在 SIPS URI scheme 中，传输与 TLS 相互独立，因此 `"sips:alice@atlanta.com;transport=tcp"` 与 `"sips:alice@atlanta.com;transport=sctp"` 均有效（但注意 UDP 不是 SIPS 的有效传输）。因此 `"transport=tls"` 的使用已被弃用，部分原因是它仅针对请求的单跳。这是相对 RFC 2543 的一项变更。

将 SIPS URI 作为记录地址分发的用户，可选择运行拒绝非安全传输请求的设备。

### 26.2.3 HTTP 认证

SIP 提供基于 HTTP 认证的质询能力，依赖 401 与 407 响应码以及承载质询与凭据的头字段。无需重大修改即可在 SIP 中复用 HTTP Digest 认证方案，从而实现重放保护与单向认证。

Digest 认证在 SIP 中的用法详见 Section 22。

### 26.2.4 S/MIME

如上所述，为机密性而端到端加密整个 SIP 消息并不合适，因为网络中介（如代理服务器）需要查看某些头字段才能正确路由消息；若将这些中介排除在安全关联之外，SIP 消息实际上将无法路由。

不过，S/MIME 允许 SIP UA 加密 SIP 内的 MIME 消息体，在不影响消息头的情况下端到端保护这些消息体。S/MIME 可为消息体提供端到端机密性、完整性与双向认证。也可通过 SIP 消息隧道化，使用 S/MIME 为 SIP 头字段提供某种形式的完整性与机密性。

S/MIME 在 SIP 中的用法详见 Section 23。

## 26.3 安全机制的实现

### 26.3.1 对 SIP 实现者的要求

代理服务器、重定向服务器与注册服务器**必须**实现 TLS，且**必须**支持双向与单向认证。强烈**推荐** UA 具备发起 TLS 的能力；UA **可以**也具备充当 TLS 服务器的能力。代理服务器、重定向服务器与注册服务器**应当**拥有主题与其规范主机名相对应的站点证书。UA **可以**拥有自身证书用于 TLS 双向认证，但本文档未就证书使用规定具体条款。所有支持 TLS 的 SIP 网元**必须**具备验证 TLS 协商期间收到证书的机制；这要求持有一个或多个由证书颁发机构签发的根证书（最好是与为 Web 浏览器签发根证书者相当的知名站点证书分发者）。

所有支持 TLS 的 SIP 网元**必须**同时支持 SIPS URI scheme。

代理服务器、重定向服务器、注册服务器与 UA **可以**也实现 IPSec 或其他低层安全协议。

当 UA 试图联系代理服务器、重定向服务器或注册服务器时，UAC **应当**发起 TLS 连接并在其上发送 SIP 消息。在某些架构中，UAS **可以**也通过此类 TLS 连接接收请求。

代理服务器、重定向服务器、注册服务器与 UA **必须**实现 Digest 授权，涵盖 22 中要求的全部方面。代理服务器、重定向服务器与注册服务器**应当**配置至少一个 Digest realm，且给定服务器支持的至少一个 `"realm"` 字符串**应当**对应该服务器的主机名或域名。

UA **可以**支持 MIME 消息体的签名与加密，以及 Section 23 所述通过 S/MIME 传送凭据。若 UA 持有证书颁发机构的一个或多个根证书以验证 TLS 或 IPSec 证书，则**应当**在适当情况下能够复用这些根证书验证 S/MIME 证书。UA **可以**持有专门用于验证 S/MIME 证书的根证书。

- 注意，预期未来安全扩展可能随 S/MIME 实现的出现与问题空间的进一步明确，提升 S/MIME 相关的规范性强度。

### 26.3.2 安全解决方案

这些安全机制协同运行的方式，在某种程度上可遵循现有 Web 与电子邮件安全模型。在高层面上，UA 以 Digest 用户名与密码向服务器（代理服务器、重定向服务器与注册服务器）认证自身；服务器以 TLS 交付的站点证书向一跳之隔的 UA 或另一服务器认证自身（反之亦然）。

在对等层面，UA 通常信任网络来完成相互认证；然而，当网络不提供此功能或网络本身不可信时，也可使用 S/MIME 提供直接认证。

以下是一个说明性示例，展示各 UA 与服务器如何运用这些安全机制防止 Section 26.1 所述各类威胁。虽然实现者与网络管理员**可以**遵循本节余下部分给出的规范性准则，但这些准则仅作为示例实现提供。

#### 26.3.2.1 注册

当 UA 上线并向其本地管理域注册时，**应当**与其注册服务器建立 TLS 连接（Section 10 描述 UA 如何到达其注册服务器）。注册服务器**应当**向 UA 提供证书，且证书所标识的站点**必须**与 UA 拟注册的域相对应；例如，若 UA 拟注册记录地址 `'alice@atlanta.com'`，则站点证书必须标识 `atlanta.com` 域内的主机（如 `sip.atlanta.com`）。收到 TLS Certificate 消息时，UA **应当**验证证书并检查证书所标识的站点。若证书无效、已吊销或未标识适当一方，则 UA **不得**发送 REGISTER 消息或以其他方式继续注册流程。

- 当注册服务器提供了有效证书时，UA 即知该注册服务器不是可能重定向 UA、窃取密码或实施类似攻击的攻击者。

随后 UA 创建 REGISTER 请求，其 Request-URI **应当**指向与从注册服务器收到的站点证书相对应的地址。当 UA 在既有 TLS 连接上发送 REGISTER 请求时，注册服务器**应当**以 `401 (Proxy Authentication Required)` 响应质询该请求（译者注：原文如此；按 Section 22.1 与 22.3，代理质询应为 `407 (Proxy Authentication Required)`，且此处后续文字提及 Proxy-Authenticate 与 Proxy-Authorization 头字段，一般认为是 RFC 3261 的笔误）。响应中 Proxy-Authenticate 头字段的 `"realm"` 参数**应当**与站点证书此前给出的域相对应。当 UAC 收到质询时，**应当**提示用户输入凭据，或从与质询中 `"realm"` 参数对应的密钥环中取出适当凭据。该凭据的用户名**应当**与 REGISTER 请求 To 头字段中 URI 的 `"userinfo"` 部分相对应。将 Digest 凭据插入适当的 Proxy-Authorization 头字段后，应将该 REGISTER 重新提交给注册服务器。

- 由于注册服务器要求 UA 认证自身，攻击者很难为该用户的记录地址伪造 REGISTER 请求。另注意，由于 REGISTER 通过机密 TLS 连接发送，攻击者无法截获 REGISTER 以记录凭据用于可能发生的重放攻击。

一旦注册被注册服务器接受，若该注册服务器同时充当本管理域内用户请求所发往的代理服务器，则 UA **应当**保持此 TLS 连接打开。该既有 TLS 连接将被复用于向刚完成注册的 UA 投递传入请求。

- 由于 UA 已认证了 TLS 连接另一端的服务器，因此经此连接而来的所有请求都可确定经过了该代理服务器——攻击者无法伪造看似经该代理服务器发送的请求。

#### 26.3.2.2 跨域请求

现在假设 Alice 的 UA 希望与远端管理域中的用户（即 `"bob@biloxi.com"`）发起会话。同时假设本地管理域（`atlanta.com`）有一台本地出站代理。

处理某管理域入站请求的代理服务器也可充当本地出站代理；为简化起见，假设 `atlanta.com` 即如此（否则 UA 此时需向另一台服务器发起新的 TLS 连接）。假设客户端已完成上一节所述的注册流程，则向另一用户发送 INVITE 请求时，**应当**复用通往本地代理服务器的 TLS 连接。UA **应当**在 INVITE 中复用缓存的凭据，以避免不必要地提示用户。

本地出站代理服务器验证 UA 在 INVITE 中提供的凭据后，**应当**检查 Request-URI 以确定如何路由该消息（见 `[4]`）。若 Request-URI 的 `"domainname"` 部分对应本地域（`atlanta.com`）而非 `biloxi.com`，则代理服务器应查询其位置服务以确定到达所请求用户的最佳方式。

- 若 `"alice@atlanta.com"` 试图联系例如 `"alex@atlanta.com"`，则本地代理会将请求代理至 Alex 注册时与注册服务器建立的 TLS 连接。由于 Alex 在其已认证信道上收到此请求，他可以确信 Alice 的请求已获本地管理域代理服务器的授权。

然而在本例中，Request-URI 指向远端域。因此 `atlanta.com` 的本地出站代理服务器**应当**与 `biloxi.com` 的远端代理服务器建立 TLS 连接。由于此 TLS 连接的双方均为持有站点证书的服务器，**应当**进行双向 TLS 认证。连接双方**应当**验证并检查对方证书，记录证书中出现的域名以与 SIP 消息头字段比较。例如，`atlanta.com` 代理服务器**应当**在此阶段验证从远端收到的证书对应于 `biloxi.com` 域。完成验证与 TLS 协商、在两个代理间形成安全信道后，`atlanta.com` 代理即可将 INVITE 请求转发至 `biloxi.com`。

`biloxi.com` 代理服务器**应当**依次检查 `atlanta.com` 代理服务器的证书，并将证书声明的域与 INVITE 请求 From 头字段的 `"domainname"` 部分比较。`biloxi` 代理**可以**采取严格安全策略，要求拒绝与代理来源管理域不匹配的请求。

- 制定此类安全策略可防止 SIP 版的 SMTP「开放中继（open relays）」，后者常被用于生成垃圾邮件。

然而，此策略仅保证请求来自其自称的域；它无法让 `biloxi.com` 确定 `atlanta.com` 是如何认证 Alice 的。仅当 `biloxi.com` 另有途径知悉 `atlanta.com` 的认证策略时，才可能确定 Alice 如何证明身份。`biloxi.com` 随后可实施更严格的策略，禁止来自与 `biloxi.com` 在管理上不明知共享同一认证策略之域的请求。

一旦 INVITE 获 `biloxi` 代理批准，该代理服务器**应当**识别与此请求目标用户（本例中为 `"bob@biloxi.com"`）关联的既有 TLS 信道（若有）。INVITE 应经此信道代理至 Bob。由于请求是在此前已认证为 `biloxi` 代理的 TLS 连接上收到的，Bob 知道 From 头字段未被篡改，且 `atlanta.com` 已验证 Alice（但未必意味着信任 Alice 的身份）。

在转发请求之前，两台代理服务器**应当**向请求添加 Record-Route 头字段，使此对话中的后续所有请求均经由这些代理服务器。借此代理服务器可在此对话存续期间持续提供安全服务。若代理服务器未将自身加入 Record-Route，则后续消息将直接在 Alice 与 Bob 之间端到端传递而不受任何安全服务保护（除非双方约定某种独立端到端安全机制，如 S/MIME）。在这方面，SIP 梯形模型可提供一个良好结构：站点代理之间的约定协议能够在 Alice 与 Bob 之间提供相当安全的信道。

- 攻击此架构的攻击者例如无法伪造 BYE 请求并插入 Bob 与 Alice 之间的信令流，因为攻击者无法获知会话参数，且完整性机制可传递性地保护 Alice 与 Bob 之间的流量。

#### 26.3.2.3 对等请求

或者，考虑一个声明身份为 `"carol@chicago.com"` 且没有本地出站代理的 UA。当 Carol 希望向 `"bob@biloxi.com"` 发送 INVITE 时，其 UA **应当**直接与 `biloxi` 代理建立 TLS 连接（使用 `[4]` 所述机制确定到达给定 Request-URI 的最佳方式）。当她的 UA 收到 `biloxi` 代理的证书时，**应当**在通过 TLS 连接发送 INVITE 之前按常规验证该证书。然而，Carol 无法向 `biloxi` 代理证明自身身份，但她在 INVITE 中针对 `"message/sip"` 消息体带有 CMS 分离签名。由于她与 `biloxi.com` 无正式关联，此情形下 Carol 不太可能在 `biloxi.com` realm 中拥有任何凭据。`biloxi` 代理**也可以**采取严格策略，甚至不对 From 头字段 `"domainname"` 部分不含 `biloxi.com` 的请求发起质询——它将这些用户视为未认证。

`biloxi` 代理对 Bob 有一条策略：所有未认证请求均应重定向至针对 `'bob@biloxi.com'` 注册的相应联系地址，即 `<sip:bob@192.0.2.4>`。Carol 在其与 `biloxi` 代理建立的 TLS 连接上收到重定向响应，因此她信任该联系地址的真实性。

随后 Carol **应当**与指定地址建立 TCP 连接，并发送新的 INVITE，其 Request-URI 包含收到的联系地址（在准备请求时重新计算消息体中的签名）。Bob 在不安全接口上收到此 INVITE，但其 UA 检查并在此情形下识别出请求的 From 头字段，随后将本地缓存证书与 INVITE 消息体签名中提供的证书匹配。他以类似方式应答，向 Carol 认证自身，于是安全对话开始。

- 有时管理域中的防火墙或 NAT 可能阻止与 UA 直接建立 TCP 连接。在这些情况下，代理服务器也可能按本地策略以无信任影响的方式向 UA 中继请求（例如放弃既有 TLS 连接，改用明文 TCP 转发请求）。

#### 26.3.2.4 DoS 防护

为尽量降低针对采用这些安全方案之架构的拒绝服务攻击风险，实现者应注意以下准则。

当 SIP 代理服务器所在主机可从公共互联网路由到达时，**应当**将其部署在具有防御性运维策略的管理域中（阻断源路由流量，最好过滤 ping 流量）。TLS 与 IPSec 均可利用参与安全关联之管理域边缘的堡垒主机（bastion hosts）来聚合安全隧道与套接字。这些堡垒主机还可承受拒绝服务攻击的主要冲击，确保管理域内的 SIP 主机不被多余消息拖累。

无论部署何种安全方案，指向代理服务器的消息洪泛都可能锁住代理服务器资源，阻止正常流量抵达目的地。在代理服务器处理 SIP 事务存在计算开销，且有状态代理服务器的这一开销大于无状态代理服务器。因此，有状态代理比无状态代理更易受洪泛影响。

UA 与代理服务器**应当**仅以单个 `401 (Unauthorized)` 或 `407 (Proxy Authentication Required)` 质询可疑请求，放弃常规响应重传算法，从而对未认证请求表现为无状态。

- 重传 `401 (Unauthorized)` 或 `407 (Proxy Authentication Required)` 状态响应会放大攻击者利用伪造头字段值（如 Via）将流量引导至第三方的问题。

总之，通过 TLS 等机制实现代理服务器的双向认证，可显著降低流氓中介引入伪造请求或响应以致拒绝服务的可能性。这相应地也使攻击者更难将无辜 SIP 节点变为放大攻击的代理。

## 26.4 局限性

尽管这些安全机制若运用得当可挫败许多威胁，但其适用范围仍存在局限，实现者与网络运营者必须理解这些局限。

### 26.4.1 HTTP Digest

在 SIP 中使用 HTTP Digest 的主要局限之一在于：Digest 中的完整性机制对 SIP 效果不佳。具体而言，它保护 Request-URI 与消息方法，却不保护 UA 最可能希望保护的任何头字段。

RFC 2617 中描述的既有重放保护机制对 SIP 也有一定局限。例如，`next-nonce` 机制不支持流水线请求。应使用 `nonce-count` 机制进行重放保护。

HTTP Digest 的另一局限是 realm 的范围。当用户希望向与其已有关联的某个资源（例如用户作为客户的服务提供商——这是相当常见的场景，因此 Digest 提供了极其有用的功能）认证自身时，Digest 很有价值。相比之下，TLS 的作用范围是跨域或多 realm 的，因为证书通常可全局验证，使 UA 无需预存关联即可认证服务器。

### 26.4.2 S/MIME

S/MIME 机制最大的未决缺陷是缺少面向最终用户的普及型公钥基础设施。若使用自签名证书（或对话中某一参与方无法验证的证书），则 Section 23.2 所述基于 SIP 的密钥交换机制易受中间人攻击，攻击者可能查看并修改 S/MIME 消息体。攻击者需截获对话双方首次密钥交换，从请求与响应中移除现有 CMS 分离签名，并插入包含攻击者提供证书（但看似是对应正确记录地址的证书）的另一 CMS 分离签名。双方会以为彼此已交换密钥，而实际上各自持有的是攻击者的公钥。

重要的是，攻击者只能利用此漏洞于双方首次密钥交换——在后续场合，密钥的更改会被 UA 察觉。攻击者也很长时间内（可能数天、数周或数年）难以始终停留在双方所有对话的路径上。

SSH 在首次密钥交换时同样易受此类中间人攻击；但人们普遍承认，尽管 SSH 并不完美，它确实提升了连接安全性。密钥指纹可为 SIP 提供一定帮助，正如对 SSH 一样。例如，若双方用 SIP 建立语音通信会话，各自可念出从对方收到的密钥指纹，与原始指纹比对。中间人伪装参与者声音无疑比伪装其信令更困难（基于 Clipper 芯片的安全电话曾采用此做法）。

若 UA 的密钥环中持有目标记录地址的证书，则 S/MIME 机制允许 UA 无需前导消息即可发送加密请求。然而，为某记录地址注册的特定设备可能并不持有该设备当前用户此前使用的证书，因而可能无法正确处理加密请求，导致一些本可避免的错误信令。当加密请求被分叉时，这种情况尤其可能发生。

与 S/MIME 关联的密钥在关联特定用户（记录地址）而非设备（UA）时最为有用。当用户在设备间移动时，在 UA 之间安全迁移私钥可能很困难；设备如何获取此类密钥超出本文档范围。

S/MIME 机制另一个较为平淡的困难是可能产生非常大的消息，尤其是在使用 Section 23.4 所述 SIP 隧道机制时。因此，当采用 S/MIME 隧道时，**推荐**使用 TCP 作为传输协议。

### 26.4.3 TLS

关于 TLS 最常被提及的担忧是它无法运行在 UDP 之上；TLS 要求面向连接的底层传输协议，在本文档中即 TCP。

本地出站代理服务器和/或注册服务器要同时维持与众多 UA 的许多长期 TLS 连接也可能很繁重。这带来一些合理的可扩展性顾虑，尤其对计算密集的密码套件而言。维持长寿命 TLS 连接的冗余（尤其当 UA 独自负责建立这些连接时）也可能很麻烦。

TLS 只允许 SIP 网元认证其相邻服务器；TLS 严格提供逐跳安全。TLS 以及本文档规定的任何其他机制，都不允许客户端认证其无法建立直接 TCP 连接的代理服务器。

### 26.4.4 SIPS URI

要在请求路径的每一段实际使用 TLS，意味着终止 UAS 必须可通过 TLS 到达（例如以 SIPS URI 作为联系地址注册）。这是 SIPS 的首选用法。然而，许多有效架构使用 TLS 保护请求路径的一部分，而对例如通往 UAS 的最后一跳依赖其他机制。因此 SIPS 无法保证 TLS 的使用真正端到端。注意，由于许多 UA 不接受入站 TLS 连接，即便那些支持 TLS 的 UA 也可能需如上节 TLS 局限性所述维持持久 TLS 连接，才能以 UAS 身份通过 TLS 接收请求。

位置服务无需为 SIPS Request-URI 提供 SIPS 绑定。尽管位置服务通常由用户注册填充（见 Section 10.2.1），但各种其他协议与接口也可能为 AOR 提供联系地址，且这些工具可酌情将 SIPS URI 映射为 SIP URI。查询绑定时，位置服务返回其联系地址，而不考虑收到请求的 Request-URI 是否为 SIPS。若重定向服务器访问位置服务，则由处理重定向之 Contact 头字段的网元判断这些联系地址是否适当。

确保通往目标域的所有请求段均使用 TLS 颇为复杂。路径上经密码学认证的代理服务器若不合规或被攻陷，可能选择无视与 SIPS 关联的转发规则（以及 Section 16.6 的通用转发规则）。例如，此类恶意中介可能将请求目标从 SIPS URI 重定向为 SIP URI，以试图降级安全性。

反之，中介也可能合法地将请求目标从 SIP URI 重定向为 SIPS URI。因此，Request-URI 使用 SIPS URI scheme 的请求接收方，不能仅凭 Request-URI 就假定整个请求路径（自客户端起）均使用了 SIPS。

为解决这些担忧，**推荐** Request-URI 含 SIP 或 SIPS URI 的请求接收方检查 To 头字段值是否含 SIPS URI（但注意，若该 URI 具有相同 scheme 但与 To 头字段中的 URI 不等价，并不构成安全破坏）。尽管客户端可选择以不同方式填充请求的 Request-URI 与 To 头字段，但使用 SIPS 时这种差异可能被解读为潜在安全违规，从而被接收方拒绝。接收方**可以**也检查 Via 头字段链，以复核在到达本地管理域之前整个请求路径是否均使用 TLS。发起方 UAC 也可使用 S/MIME 协助确保 To 头字段的原始形式端到端传递。

若 UAS 有理由相信 Request-URI 的 scheme 在传输途中被不当修改，则 UA **应当**将其用户通知潜在安全破坏。

作为防止降级攻击的进一步措施，仅接受 SIPS 请求的网元**可以**也拒绝非安全端口上的连接。

最终用户无疑会分辨 SIPS 与 SIP URI 的差异，并可能据此手动修改。这既可能有益于安全，也可能损害安全。例如，若攻击者破坏 DNS 缓存，插入伪造记录集，实际移除某代理服务器的所有 SIPS 记录，则经由该代理服务器的 SIPS 请求可能失败。而当用户看到对某 SIPS AOR 的重复呼叫失败时，可能在某些设备上手动将 scheme 从 SIPS 改为 SIP 并重试。当然，对此有一些防护措施（若目标 UA 非常谨慎，可拒绝所有非 SIPS 请求），但这是值得注意的局限。从积极的一面看，用户也可能在仅见到 SIP URI 时推断出 `'SIPS'` 才是有效的。

## 26.5 隐私

SIP 消息经常包含关于发送方的敏感信息——不仅是其所述内容，还包括与谁通信、何时通信、持续多久，以及从何处参与会话。许多应用及其用户要求对无需知悉这些隐私信息的任何一方隐藏此类信息。

注意，隐私信息还有较不直接的泄露方式。若用户或服务选择使用一个可从姓名与所属机构推测出的地址（这描述了大多数记录地址），则通过不登记「电话号码」来确保隐私的传统方法即告失效。用户位置服务可能向主叫方泄露会话邀请接收方的具体所在位置，从而侵犯其隐私；因此，实现**应当**能够按用户限制向特定类别主叫方提供何种位置与可用性信息。这是一整类问题，预计将在后续 SIP 工作中进一步研究。

某些情形下，用户可能希望在承载身份的头字段中隐藏个人信息。这不仅适用于代表请求发起方的 From 及相关头字段，也适用于 To——例如，向最终目的地传达快速拨号昵称，或传达一组目标未展开的标识符，可能并不合适；这两者在请求路由时都会从 Request-URI 中移除，但若二者最初相同，则不会在 To 头字段中更改。因此，出于隐私原因**可以**希望构造与 Request-URI 不同的 To 头字段。

# 27 IANA 考量

SIP 应用中使用的所有方法名、头字段名称、状态码与 option tag，均通过 RFC 的 IANA Considerations 章节中的指引向 IANA 注册。

本规范指示 IANA 在 `http://www.iana.org/assignments/sip-parameters` 下创建四个新的子注册表：Option Tags、Warning Codes（warn-codes）、Methods 与 Response Codes，并加入到该处已有的 Header Fields 子注册表中。

## 27.1 Option Tags

本规范在 `http://www.iana.org/assignments/sip-parameters` 下建立 Option Tags 子注册表。

Option tag 用于 Require、Supported、Proxy-Require 与 Unsupported 等头字段，以支持 SIP 扩展的兼容性机制（Section 19.2）。option tag 本身是与某个特定 SIP 选项（即扩展）关联的字符串，向 SIP 端点标识该选项。

Option tag 在发表于标准跟踪 RFC 时由 IANA 注册。RFC 的 IANA Considerations 章节**必须**包含以下信息，这些信息将与该出版物的 RFC 编号一同出现在 IANA 注册表中：

- o  option tag 的名称。名称**可以**为任意长度，但**应当**不超过二十个字符。名称**必须**仅由 alphanum（Section 25）字符组成。
- o  描述该扩展的说明性文字。

## 27.2 Warn-Codes

本规范在 `http://www.iana.org/assignments/sip-parameters` 下建立 Warn-codes 子注册表，并以 Section 20.43 列出的 warn-codes 初始化其内容。附加 warn-codes 通过 RFC 出版进行注册。

warn-codes 表的说明性文字为：

当事务失败源于会话描述协议（Session Description Protocol，SDP）（RFC 2327 `[1]`）问题时，Warning codes 为 SIP 响应消息中的状态码提供补充信息。

`"warn-code"` 由三位数字组成。首位为 `"3"` 表示 SIP 专有警告。在未来规范描述 3xx 以外 warn-codes 的用法之前，仅可注册 3xx warn-codes。

300–329 保留用于指示会话描述中关键字的问题；330–339 为与会话描述所请求的基本网络服务相关的警告；370–379 为与会话描述所请求的定量 QoS 参数相关的警告；390–399 为不属于上述类别的杂项警告。

## 27.3 Header Field Names

本规范取代此前关于 `http://www.iana.org/assignments/sip-parameters` 下头字段子注册表的 IANA 指引。

注册新头字段名称时，RFC 出版物中需提供以下信息：

- o  注册该头字段的 RFC 编号；
- o  待注册头字段的名称；
- o  该头字段的紧凑形式（若已定义）。

某些常见且广泛使用的头字段**可以**被分配单字母紧凑形式（Section 7.3.3）。紧凑形式只有在经 SIP 工作组评审并随后出版 RFC 之后才能分配。

## 27.4 Method and Response Codes

本规范在 `http://www.iana.org/assignments/sip-parameters` 下建立 Method 与 Response-Code 子注册表，并按如下方式初始化。初始 Methods 表为：

```text
         INVITE                   [RFC3261]
         ACK                      [RFC3261]
         BYE                      [RFC3261]
         CANCEL                   [RFC3261]
         REGISTER                 [RFC3261]
         OPTIONS                  [RFC3261]
         INFO                     [RFC2976]
```

响应码表初始由 Section 21 中标注为 Informational、Success、Redirection、Client-Error、Server-Error 与 Global-Failure 的部分填充。该表格式如下：

- Type（例如 Informational） Number    Default Reason Phrase         [RFC3261]

注册新响应码或方法时，RFC 出版物中需提供以下信息：

- o  注册该方法或响应码的 RFC 编号；
- o  待注册响应码的编号或方法的名称；
- o  该响应码的默认原因短语（如适用）。

## 27.5 `"message/sip"` MIME 类型

本文档注册 `"message/sip"` MIME 媒体类型，以允许 SIP 消息作为消息体隧道化在 SIP 中，主要用于端到端安全目的。该媒体类型由以下信息定义：

- **Media type name（媒体类型名）**：message；Media subtype name（媒体子类型名）：sip；Required parameters（必需参数）：none
- **Optional parameters（可选参数）**：version。version：所封装消息的 SIP-Version 编号（例如 `"2.0"`）。若不存在，则版本默认为 `"2.0"`。Encoding scheme（编码方案）：SIP 消息由 8 位头字段组成，其后可选跟一个二进制 MIME 数据对象。因此，SIP 消息**必须**按二进制处理。通常情况下 SIP 消息通过支持二进制的传输传送，无需特殊编码。
- **Security considerations（安全考量）**：见下文。其作为与 S/MIME 协同之安全机制的动机与示例见 23.4。

## 27.6 新的 Content-Disposition 参数注册

本文档还注册四个新的 Content-Disposition 头字段 `"disposition-types"`：`alert`、`icon`、`session` 与 `render`。作者请求将这些值记入 IANA 的 Content-Dispositions 注册表。

这些 `"disposition-types"` 的描述（含动机与示例）见 Section 20.11。

适用于 IANA 注册表的简短描述为：

- `alert`：消息体为用于提醒用户的自定义振铃音
- `icon`：消息体作为图标显示给用户
- `render`：消息体应向用户显示
- `session`：消息体描述一个通信会话，例如 RFC 2327 SDP 消息体

# 28 相对 RFC 2543 的变更

本 RFC 修订 RFC 2543，与其大体向后兼容。此处描述的变更修正了 RFC 2543 中发现的许多错误，并补充了 RFC 2543 未详述之场景的信息。本协议在此以更清晰的分层模型呈现。

我们将差异分为两类：一类是相对 RFC 2543 有实质性变化、在某些情况下影响互操作性或正确运行的功能行为；另一类是相对 RFC 2543 有所不同、但不会引发互操作问题的功能行为。此外还有无数澄清性修改，此处不再逐一记录。

## 28.1 重大功能变更

o  当 UAC 希望在呼叫被应答前终止呼叫时，发送 CANCEL。若原 INVITE 仍返回 2xx，则 UAC 随后发送 BYE。BYE 只能在既有呼叫支路（本 RFC 中称为对话）上发送，而在 RFC 2543 中可随时发送。

o  SIP BNF 已转换为符合 RFC 2234 的形式。

o  SIP URL BNF 更加通用，允许用户部分使用更大的字符集。此外，比较规则简化为主要不区分大小写，并详细描述了存在参数时的比较处理。最实质的变化是：带有默认值参数的 URI 与不带该参数的 URI 不匹配。

o  移除 Via 隐藏（Via hiding）。它存在严重信任问题，因为它依赖下一跳执行混淆过程。取而代之的是，Via 隐藏可作为有状态代理的本地实现选择，因而不再写入文档。

o  在 RFC 2543 中，CANCEL 与 INVITE 事务混在一起，现已分离。用户发送 INVITE 后再发送 CANCEL 时，INVITE 事务仍正常终止。UAS 需要用 487 响应回复原 INVITE 请求。

o  类似地，CANCEL 与 BYE 事务此前也混在一起；RFC 2543 允许 UAS 在收到 BYE 时不向 INVITE 发送响应，此处禁止这样做。原 INVITE 需要有响应。

o  在 RFC 2543 中，UA 只需支持 UDP。在本 RFC 中，UA 需同时支持 UDP 与 TCP。

o  在 RFC 2543 中，分叉代理在收到下游多个质询时仅向上传递一个质询。在本 RFC 中，代理应收集所有质询并将其放入转发的响应中。

o  在 Digest 凭据中，URI 需要用引号括起；RFC 2617 与 RFC 2069 在此点上均不明确且相互不一致。

o  SDP 处理已拆分至独立规范 `[13]`，并更完整地规定为正式的 offer/answer 交换过程，实际上通过 SIP 隧道化。基线 SIP 实现允许在 INVITE/200 或 200/ACK 中使用 SDP；RFC 2543 曾暗示可在单个事务的 INVITE、200 与 ACK 中使用它，但未充分规定。扩展中允许更复杂的 SDP 用法。

o  在 URI 与 Via 头字段中完整支持 IPv6。Via 中对 IPv6 的支持要求其头字段参数允许方括号与冒号字符，而这些字符此前不被允许。理论上，这可能与旧实现产生互操作问题；但我们观察到大多数实现接受这些参数中的任意非控制 ASCII 字符。

o  DNS SRV 流程现已记录在独立规范 `[4]` 中。该流程同时使用 SRV 与 NAPTR 资源记录，不再像 RFC 2543 那样跨 SRV 记录合并数据。

o  环路检测已改为可选，取而代之的是强制使用 Max-Forwards。RFC 2543 的环路检测流程存在严重缺陷：会把「螺旋（spirals）」错误地报告为错误状况。可选环路检测流程在此处得到更完整、更正确的规定。

o  tag 的使用现为强制（在 RFC 2543 中为可选），因为它们现已成为对话标识的基本组成部分。

o  新增 Supported 头字段，允许客户端向服务器指明所支持的扩展，服务器可将这些扩展应用于响应，并在响应中以 Require 指示其使用。

o  若干头字段的 BNF 中遗漏了扩展参数，现已补入。

o  Route 与 Record-Route 构造的处理在 RFC 2543 中极不充分，且方法也不正确。本规范对其进行了实质性重构（并大幅简化），这可说是最大的变更。对于不使用「预装载路由（pre-loaded routes）」的部署仍提供向后兼容性：初始请求带有一组以 Record-Route 之外的方式获得的 Route 头字段值。在此类情形下，新机制无法互操作。

o  在 RFC 2543 中，消息中的行可用 CR、LF 或 CRLF 终止。本规范仅允许 CRLF。

o  RFC 2543 中未明确定义 CANCEL 与 ACK 中 Route 的使用。现已明确规定：若某请求带有 Route 头字段，则针对该请求的 CANCEL 或非 2xx 响应的 ACK 需携带相同的 Route 头字段值。针对 2xx 响应的 ACK 使用从 2xx 响应 Record-Route 学到的 Route 值。

o  RFC 2543 允许单个 UDP 数据包中包含多个请求。此用法已移除。

o  移除了 Expires 头字段与参数中绝对时间的使用。它在未时间同步的网元中引发互操作问题（这种情况很常见），现改用相对时间。

o  Via 头字段值中的 branch 参数现为所有网元强制使用。它现承担唯一事务标识符的角色，从而避免 RFC 2543 中复杂且多错的事务识别规则。参数值中使用 magic cookie 以判断上一跳是否已使该参数全局唯一，若不存在则回退到旧规则，从而保证互操作性。

o  在 RFC 2543 中，TCP 连接的关闭被视为等同于 CANCEL。对于代理之间的 TCP 连接，这几乎无法实现（且不正确）。现已消除该规定，使 TCP 连接状态与 SIP 处理之间不再耦合。

o  RFC 2543 未说明 UA 能否在与对端进行某事务的同时发起新事务。本规范现已明确规定：对非 INVITE 请求允许，对 INVITE 不允许。

o  移除 PGP。其规定不够充分，且与更完整的 PGP MIME 不兼容，已由 S/MIME 取代。

o  新增用于端到端 TLS 的 `"sips"` URI scheme。该 scheme 与 RFC 2543 不向后兼容：既有网元若收到 Request-URI 含 SIPS URI scheme 的请求，很可能拒绝该请求。这实际上是一项特性：它确保对 SIPS URI 的呼叫仅在所有路径跳均可受保护时才会被投递。

o  随 TLS 新增了更多安全特性，并在大幅扩充且更完整的安全考量章节中描述。

o  在 RFC 2543 中，代理无需向上游转发 101 至 199 的临时响应。现已改为**必须**。这很重要，因为许多后续特性依赖于 101 至 199 全部临时响应的投递。

o  RFC 2543 对 503 响应码着墨甚少。此后它被大量用于指示代理中的失败或过载状况，这需要某种特殊处理。具体而言，收到 503 应触发尝试联系 DNS SRV 查询结果中的下一个网元。此外，代理仅在某些条件下才向上游转发 503 响应。

o  RFC 2543 定义但未充分规定 UA 对服务器进行认证的机制。该机制已被移除，转而允许使用 RFC 2617 的双向认证流程。

o  UA 在收到对初始 INVITE 的 ACK 之前，不能发送该呼叫的 BYE。RFC 2543 允许此举，但会导致潜在竞态条件。

o  UA 或代理在收到请求的临时响应之前，不能为该事务发送 CANCEL。RFC 2543 允许此举，但会导致潜在竞态条件。

o  注册中的 `action` 参数已被弃用。它不足以支撑任何有用的业务，且在代理中应用应用处理时会引发冲突。

o  RFC 2543 对组播有若干特殊情形，例如抑制某些响应、调整定时器等。组播现在作用更为有限，协议运行不受使用组播还是单播的影响，由此带来的限制已记录在案。

o  Basic 认证已完全移除并禁止使用。

o  代理收到 6xx 后不再立即转发，而是立即 CANCEL 待处理分支。这避免了 UAC 先收到 6xx 随后又收到 2xx 的潜在竞态条件。除该竞态条件外，结果相同——6xx 会被向上游转发。

o  RFC 2543 未处理请求合并（request merging）问题。该情形发生于请求在代理处分叉、随后又在某网元处重新汇合时。合并处理仅在 UA 处完成，并定义了拒绝除首个请求之外所有请求的流程。

## 28.2 次要功能变更

o  新增 Alert-Info、Error-Info 与 Call-Info 头字段，用于向用户呈现可选内容。

o  新增 Content-Language、Content-Disposition 与 MIME-Version 头字段。

o  新增「冲突处理（glare handling）」机制，以处理双方同时向对方发送 re-INVITE 的情形。它使用新的 `491 (Request Pending)` 错误码。

o  新增 In-Reply-To 与 Reply-To 头字段，用于支持稍后回拨未接呼叫或消息。

o  新增 TLS 与 SCTP 作为有效 SIP 传输协议。

o  此前描述了在呼叫期间任何时候处理失败的各式机制；现已基本统一，通过发送 BYE 终止。

o  RFC 2543 强制通过 TCP 重传 INVITE 响应，但指出实际仅需针对 2xx 重传。这是协议分层不足造成的产物。本规范定义了更连贯的事务层后，不再需要此举：仅通过 TCP 重传对 INVITE 的 2xx 响应。

o  客户端与服务器事务状态机现基于超时而非重传次数驱动，从而能够为 TCP 与 UDP 正确规定状态机。

o  REGISTER 响应中使用 Date 头字段，为 UA 中日期的自动配置提供简单手段。

o  允许注册服务器拒绝过期时间过短的注册。为此定义了 `423` 响应码与 Min-Expires。

# 29 规范性引用

[1]  Handley, M. and V. Jacobson, "SDP: Session Description Protocol", RFC 2327, April 1998.

[2]  Bradner, S., "Key words for use in RFCs to Indicate Requirement Levels", BCP 14, RFC 2119, March 1997.

[3]  Resnick, P., "Internet Message Format", RFC 2822, April 2001.

[4]  Rosenberg, J. and H. Schulzrinne, "SIP: Locating SIP Servers", RFC 3263, June 2002.

[5]  Berners-Lee, T., Fielding, R. and L. Masinter, "Uniform Resource Identifiers (URI): Generic Syntax", RFC 2396, August 1998.

[6]  Chown, P., "Advanced Encryption Standard (AES) Ciphersuites for Transport Layer Security (TLS)", RFC 3268, June 2002.

[7]  Yergeau, F., "UTF-8, a transformation format of ISO 10646", RFC 2279, January 1998.

[8]  Fielding, R., Gettys, J., Mogul, J., Frystyk, H., Masinter, L., Leach, P. and T. Berners-Lee, "Hypertext Transfer Protocol -- HTTP/1.1", RFC 2616, June 1999.

[9]  Vaha-Sipila, A., "URLs for Telephone Calls", RFC 2806, April 2000.

[10] Crocker, D. and P. Overell, "Augmented BNF for Syntax Specifications: ABNF", RFC 2234, November 1997.

[11] Freed, F. and N. Borenstein, "Multipurpose Internet Mail Extensions (MIME) Part Two: Media Types", RFC 2046, November 1996.

[12] Eastlake, D., Crocker, S. and J. Schiller, "Randomness Recommendations for Security", RFC 1750, December 1994.

[13] Rosenberg, J. and H. Schulzrinne, "An Offer/Answer Model with SDP", RFC 3264, June 2002.

[14] Postel, J., "User Datagram Protocol", STD 6, RFC 768, August 1980.

[15] Postel, J., "DoD Standard Transmission Control Protocol", RFC 761, January 1980.

[16] Stewart, R., Xie, Q., Morneault, K., Sharp, C., Schwarzbauer, H., Taylor, T., Rytina, I., Kalla, M., Zhang, L. and V. Paxson, "Stream Control Transmission Protocol", RFC 2960, October 2000.

[17] Franks, J., Hallam-Baker, P., Hostetler, J., Lawrence, S., Leach, P., Luotonen, A. and L. Stewart, "HTTP authentication: Basic and Digest Access Authentication", RFC 2617, June 1999.

[18] Troost, R., Dorner, S. and K. Moore, "Communicating Presentation Information in Internet Messages: The Content-Disposition Header Field", RFC 2183, August 1997.

[19] Zimmerer, E., Peterson, J., Vemuri, A., Ong, L., Audet, F., Watson, M. and M. Zonoun, "MIME media types for ISUP and QSIG Objects", RFC 3204, December 2001.

[20] Braden, R., "Requirements for Internet Hosts - Application and Support", STD 3, RFC 1123, October 1989.

[21] Alvestrand, H., "IETF Policy on Character Sets and Languages", BCP 18, RFC 2277, January 1998.

[22] Galvin, J., Murphy, S., Crocker, S. and N. Freed, "Security Multiparts for MIME: Multipart/Signed and Multipart/Encrypted", RFC 1847, October 1995.

[23] Housley, R., "Cryptographic Message Syntax", RFC 2630, June 1999.

[24] Ramsdell B., "S/MIME Version 3 Message Specification", RFC 2633, June 1999.

[25] Dierks, T. and C. Allen, "The TLS Protocol Version 1.0", RFC 2246, January 1999.

[26] Kent, S. and R. Atkinson, "Security Architecture for the Internet Protocol", RFC 2401, November 1998.

# 30 参考性引用

[27] R. Pandya, "Emerging mobile and personal communication systems," IEEE Communications Magazine, Vol. 33, pp. 44--52, June 1995.

[28] Schulzrinne, H., Casner, S., Frederick, R. and V. Jacobson, "RTP:  A Transport Protocol for Real-Time Applications", RFC 1889, January 1996.

[29] Schulzrinne, H., Rao, R. and R. Lanphier, "Real Time Streaming Protocol (RTSP)", RFC 2326, April 1998.

[30] Cuervo, F., Greene, N., Rayhan, A., Huitema, C., Rosen, B. and J. Segers, "Megaco Protocol Version 1.0", RFC 3015, November 2000.

[31] Handley, M., Schulzrinne, H., Schooler, E. and J. Rosenberg, "SIP: Session Initiation Protocol", RFC 2543, March 1999.

[32] Hoffman, P., Masinter, L. and J. Zawinski, "The mailto URL scheme", RFC 2368, July 1998.

[33] E. M. Schooler, "A multicast user directory service for synchronous rendezvous," Master's Thesis CS-TR-96-18, Department of Computer Science, California Institute of Technology, Pasadena, California, Aug. 1996.

[34] Donovan, S., "The SIP INFO Method", RFC 2976, October 2000.

[35] Rivest, R., "The MD5 Message-Digest Algorithm", RFC 1321, April 1992.

[36] Dawson, F. and T. Howes, "vCard MIME Directory Profile", RFC 2426, September 1998.

[37] Good, G., "The LDAP Data Interchange Format (LDIF) - Technical Specification", RFC 2849, June 2000.

[38] Palme, J., "Common Internet Message Headers",  RFC 2076, February 1997.

[39] Franks, J., Hallam-Baker, P., Hostetler, J., Leach, P., Luotonen, A., Sink, E. and L. Stewart, "An Extension to HTTP: Digest Access Authentication", RFC 2069, January 1997.

[40] Johnston, A., Donovan, S., Sparks, R., Cunningham, C., Willis, D., Rosenberg, J., Summers, K. and H. Schulzrinne, "SIP Call Flow Examples", Work in Progress.

[41] E. M. Schooler, "Case study: multimedia conference control in a packet-switched teleconferencing system," Journal of Internetworking:  Research and Experience, Vol. 4, pp. 99--120, June 1993.  ISI reprint series ISI/RS-93-359.

[42] H. Schulzrinne, "Personal mobility for multimedia services in the Internet," in European Workshop on Interactive Distributed Multimedia Systems and Services (IDMS), (Berlin, Germany), Mar. 1996.

[43] Floyd, S., "Congestion Control Principles", RFC 2914, September 2000.

# A 定时器取值表

表 4 汇总本规范使用的各定时器的含义与默认值。

```text
Timer    Value            Section               Meaning
----------------------------------------------------------------------
T1       500ms default    Section 17.1.1.1     RTT Estimate
T2       4s               Section 17.1.2.2     The maximum retransmit
                                               interval for non-INVITE
                                               requests and INVITE
                                               responses
T4       5s               Section 17.1.2.2     Maximum duration a
                                               message will
                                               remain in the network
Timer A  initially T1     Section 17.1.1.2     INVITE request retransmit
                                               interval, for UDP only
Timer B  64*T1            Section 17.1.1.2     INVITE transaction
                                               timeout timer
Timer C  > 3min           Section 16.6         proxy INVITE transaction
                           bullet 11            timeout
Timer D  > 32s for UDP    Section 17.1.1.2     Wait time for response
         0s for TCP/SCTP                       retransmits
Timer E  initially T1     Section 17.1.2.2     non-INVITE request
                                               retransmit interval,
                                               UDP only
Timer F  64*T1            Section 17.1.2.2     non-INVITE transaction
                                               timeout timer
Timer G  initially T1     Section 17.2.1       INVITE response
                                               retransmit interval
Timer H  64*T1            Section 17.2.1       Wait time for
                                               ACK receipt
Timer I  T4 for UDP       Section 17.2.1       Wait time for
         0s for TCP/SCTP                       ACK retransmits
Timer J  64*T1 for UDP    Section 17.2.2       Wait time for
         0s for TCP/SCTP                       non-INVITE request
                                               retransmits
Timer K  T4 for UDP       Section 17.1.2.2     Wait time for
         0s for TCP/SCTP                       response retransmits
```

```text
                   Table 4: Summary of timers
```

# 致谢

感谢 IETF MMUSIC 与 SIP 工作组成员提出的意见与建议。以下人士提供了详尽意见：Ofir Arkin、Brian Bidulock、Jim Buller、Neil Deason、Dave Devanathan、Keith Drage、Bill Fenner、Cedric Fluckiger、Yaron Goland、John Hearty、Bernie Hoeneisen、Jo Hornsby、Phil Hoffer、Christian Huitema、Hisham Khartabil、Jean Jervis、Gadi Karmi、Peter Kjellerstedt、Anders Kristensen、Jonathan Lennox、Gethin Liddell、Allison Mankin、William Marshall、Rohan Mahy、Keith Moore、Vern Paxson、Bob Penfield、Moshe J. Sambol、Chip Sharp、Igor Slepchin、Eric Tremblay 与 Rick Workman。

Brian Rosen 提供了汇编后的 BNF。

Jean Mahoney 提供了技术写作协助。

本工作除其他外，基于 `[41,42]`。

# 作者地址

作者地址按编辑者、撰写者、再按 RFC 2543 原始作者的顺序以字母序排列。所列全部作者均为本文档贡献了大量文字。

```text
   Jonathan Rosenberg
   dynamicsoft
   72 Eagle Rock Ave
   East Hanover, NJ 07936
   USA

   EMail:  jdrosen@dynamicsoft.com


   Henning Schulzrinne
   Dept. of Computer Science
   Columbia University
   1214 Amsterdam Avenue
   New York, NY 10027
   USA

   EMail:  schulzrinne@cs.columbia.edu


   Gonzalo Camarillo
   Ericsson
   Advanced Signalling Research Lab.
   FIN-02420 Jorvas
   Finland

   EMail:  Gonzalo.Camarillo@ericsson.com


   Alan Johnston
   WorldCom
   100 South 4th Street
   St. Louis, MO 63102
   USA

   EMail:  alan.johnston@wcom.com


   Jon Peterson
   NeuStar, Inc
   1800 Sutter Street, Suite 570
   Concord, CA 94520
   USA

   EMail:  jon.peterson@neustar.com


   Robert Sparks
   dynamicsoft, Inc.
   5100 Tennyson Parkway
   Suite 1200
   Plano, Texas 75024
   USA

   EMail:  rsparks@dynamicsoft.com


   Mark Handley
   International Computer Science Institute
   1947 Center St, Suite 600
   Berkeley, CA 94704
   USA

   EMail:  mjh@icir.org


   Eve Schooler
   AT&T Labs-Research
   75 Willow Road
   Menlo Park, CA 94025
   USA

   EMail: schooler@research.att.com
```

# 完整版权声明

Copyright (C) The Internet Society (2002). All Rights Reserved.

本文档及其译文可被复制并提供给他人，评论或以其他方式解释本文档或协助其实现的衍生作品，可全部或部分地准备、复制、出版与分发，不受任何限制，前提是上述版权声明与本段文字包含于所有此类副本与衍生作品中。然而，本文档本身不得以任何方式修改，例如删除版权声明或对 Internet Society 或其他互联网组织的引用，但为制定互联网标准而需要的情形除外（此时必须遵循互联网标准流程中规定的版权程序），或为将其翻译成英文以外语言而需要的情形除外。

上述授予的有限许可为永久性，不得由 Internet Society 或其继承者或受让人撤销。

本文档及其中所含信息按「现状（AS IS）」提供，INTERNET SOCIETY 与 INTERNET ENGINEERING TASK FORCE 不作任何明示或默示保证，包括但不限于「使用本文信息不侵犯任何权利」之保证，以及任何隐含的适销性或特定用途适用性保证。

致谢

RFC 编辑职能的经费目前由 Internet Society 提供。

