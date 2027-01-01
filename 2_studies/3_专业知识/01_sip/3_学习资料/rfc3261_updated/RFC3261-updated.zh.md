# RFC 3261 整合更新版（含 21 份更新 RFC 的修改）

**SIP: Session Initiation Protocol（会话初始协议）**

| 项目 | 内容 |
| --- | --- |
| 源文档 | RFC 3261, June 2002, "SIP: Session Initiation Protocol" |
| 源文档地址 | <https://www.rfc-editor.org/rfc/rfc3261.txt> |
| 整合依据 | <https://www.rfc-editor.org/info/rfc3261/> 的 "Updated by" 列表 |
| 更新 RFC（21 份） | 3265, 3853, 4320, 4916, 5393, 5621, 5626, 5630, 5922, 5954, 6026, 6141, 6665, 6878, 7462, 7463, 8217, 8591, 8760, 8898, 8996 |
| 生成日期 | 2027-01-01 |

## 体例说明

1. RFC 3261 原文全文逐行保留，不删改原文任何一行；原文的页码与页眉属于 RFC 3261 原始排版的一部分，本版以正文流的方式重新排版（不再保留页眉行）。
2. 在受影响的章节处插入**更新块**。在纯文本整合版中的固定格式为：

   ```text
   ===================== [更新块 <编号>] =====================
   依据 : <更新 RFC 及节号>
   对象 : RFC 3261 <章节/段落>
   类型 : 替换 / 改写 / 删除 / 补充 / 新增
   说明 : <一句话要点>
   ---------------------------------------------------------------
   <更新后的文本与/或中文要点>
   =================== [结束更新块 <编号>] ===================
   ```

3. 插入位置：更新块紧跟其所修改的原文段落之后。标注为“替换/改写/删除”的块中同时给出原文与更新后文本，便于对照阅读；标注为“补充”的块为原规范未涵盖的新增规则。更新块按其在 RFC 3261 中出现的先后排列。
4. 本文件是非官方的整合阅读/实现参考版本；规范效力仍以各 RFC 原文为准。
5. 本 Markdown 版为中文译本：正文叙述译为中文，规范性关键字（MUST、MUST NOT、SHOULD、SHOULD NOT、MAY、OPTIONAL、RECOMMENDED 等，见 RFC 2119 / RFC 8174）保留英文大写形式；SIP 报文示例、ABNF 语法、示意图与表格保持原文；更新块本身为中文，原样保留。原文与译文的对照以各 RFC 原文为准。

## 更新清单（21 份，按 RFC 编号排序）

| 序号 | RFC | 日期 | 标题 | 关系 | 对 RFC 3261 的影响 | 要点 |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | [RFC 3265](https://www.rfc-editor.org/rfc/rfc3265.txt) | 2002-06 | SIP-Specific Event Notification | 已被 RFC 6665 作废；在 RFC 3261 之后最早的事件通知扩展 | RFC 3261 §12.1, §20, §21 | 定义 SUBSCRIBE/NOTIFY、Event/Allow-Events/Subscription-State、202、489 等 |
| 02 | [RFC 3853](https://www.rfc-editor.org/rfc/rfc3853.txt) | 2004-07 | S/MIME AES Requirement for SIP | 更新 | RFC 3261 §23.3 | S/MIME 必选算法由 SHA1+3DES 改为 RSA 签名 + SHA1 摘要 + AES 加密 |
| 03 | [RFC 4320](https://www.rfc-editor.org/rfc/rfc4320.txt) | 2006-01 | Actions Addressing Identified Issues with SIP Non-INVITE Transaction | 更新 | RFC 3261 §16.7, §17.2.2, §21 | 禁止 non-INVITE 非 100 临时响应与 408；禁止转发迟到 non-INVITE 响应 |
| 04 | [RFC 4916](https://www.rfc-editor.org/rfc/rfc4916.txt) | 2007-06 | Connected Identity in SIP | 更新 | RFC 3261 §12.2.1.1, §12.2.2 | 弃用 To/From URI 强制映射；新增 from-change 选项标签；中段请求身份更新 |
| 05 | [RFC 5393](https://www.rfc-editor.org/rfc/rfc5393.txt) | 2008-12 | Addressing an Amplification Vulnerability in SIP Forking Proxies | 更新 | RFC 3261 §16.3, §16.6, §20, §21 | forking 代理强制循环检测(branch 双段)、Max-Breadth 机制、440 |
| 06 | [RFC 5621](https://www.rfc-editor.org/rfc/rfc5621.txt) | 2009-09 | Message Body Handling in SIP | 更新 | RFC 3261 §7.4, §8.2.3 | 强制 multipart 支持、Content-Disposition handling 参数、by-reference |
| 07 | [RFC 5626](https://www.rfc-editor.org/rfc/rfc5626.txt) | 2009-10 | Managing Client-Initiated Connections (SIP Outbound) | 更新 | RFC 3261 §10.2, §18, §20, §21 | reg-id/+sip.instance/ob、流保活与恢复、Flow-Timer、430/439 |
| 08 | [RFC 5630](https://www.rfc-editor.org/rfc/rfc5630.txt) | 2009-10 | The Use of the SIPS URI Scheme in SIP | 更新 | RFC 3261 §8.1.3.5, §10.2.1, §16.7, §19.1, §20.43, §26.2.2, §26.4.4, §27.2 | SIPS 逐跳 TLS 语义重述 + 附录 A 的 RFC 3261 缺陷修订 |
| 09 | [RFC 5922](https://www.rfc-editor.org/rfc/rfc5922.txt) | 2010-06 | Domain Certificates in SIP | 更新 | RFC 3261 §26.3.1, §26.4.3 | TLS 域名证书身份提取/比较规则，禁止通配符与后缀匹配 |
| 10 | [RFC 5954](https://www.rfc-editor.org/rfc/rfc5954.txt) | 2010-08 | Essential Correction for IPv6 ABNF and URI Comparison in RFC 3261 | 更新 | RFC 3261 §19.1.4, §25 | IPv6/IPv4 ABNF 改用 RFC 3986；含 IP 文本的 URI 按二进制等价比较 |
| 11 | [RFC 6026](https://www.rfc-editor.org/rfc/rfc6026.txt) | 2010-09 | Correct Transaction Handling for 2xx Responses to SIP INVITE Requests | 更新 | RFC 3261 §13.3.1.4, §16.7, §17.1.1.2, §17.2.1, §17.2.4, §18.1.2, §18.2.1, 表4 | 新增 Accepted 状态与 Timer L/M；禁止转发 stray 响应 |
| 12 | [RFC 6141](https://www.rfc-editor.org/rfc/rfc6141.txt) | 2011-03 | Re-INVITE and Target-Refresh Request Handling in SIP | 更新 | RFC 3261 §9.2, §12.2.1.2, §12.2.2, §14.2 | 已执行变更的 re-INVITE 应回 2xx；target-refresh 非原子性；丢 Contact 恢复 |
| 13 | [RFC 6665](https://www.rfc-editor.org/rfc/rfc6665.txt) | 2012-07 | SIP-Specific Event Notification | 作废 RFC 3265，并更新 RFC 3261、4660 | RFC 3261 §12.1, §20, §21 | 事件通知现行规则；202 弃用、489、NOTIFY 必带 expires、SUBSCRIBE/NOTIFY 为 target-refresh |
| 14 | [RFC 6878](https://www.rfc-editor.org/rfc/rfc6878.txt) | 2013-03 | IANA Registry for the SIP "Priority" Header Field | 更新(仅行政/IANA) | RFC 3261 §20.26, §27 | 建立 Priority 取值注册表 (IETF Review) |
| 15 | [RFC 7462](https://www.rfc-editor.org/rfc/rfc7462.txt) | 2015-03 | URNs for the Alert-Info Header Field of SIP | 更新 | RFC 3261 §20.4 | Alert-Info 可用于任何非 100 临时响应；代理可增删该头字段/其值；urn:alert |
| 16 | [RFC 7463](https://www.rfc-editor.org/rfc/rfc7463.txt) | 2015-03 | Shared Appearances of a SIP Address of Record (AOR) | 更新 | RFC 3261 §20.4 | Alert-Info 增加 appearance 参数 (共享外观/桥接外观) |
| 17 | [RFC 8217](https://www.rfc-editor.org/rfc/rfc8217.txt) | 2017-08 | Clarifications for When to Use the name-addr Production in SIP Messages | 更新 | RFC 3261 §20 引言 | name-addr 约束泛化到所有 (name-addr / addr-spec) 头字段 |
| 18 | [RFC 8591](https://www.rfc-editor.org/rfc/rfc8591.txt) | 2019-04 | SIP-Based Messaging with S/MIME | 更新 | RFC 3261 §23.2, §23.3 | MESSAGE 中先签名后加密；延迟解密可先回 2xx；493 处理 |
| 19 | [RFC 8760](https://www.rfc-editor.org/rfc/rfc8760.txt) | 2020-03 | The Session Initiation Protocol (SIP) Digest Access Authentication Scheme | 更新 | RFC 3261 §22.2, §22.3, §22.4 | 以 RFC 7616 取代 RFC 2617；支持 SHA-256/512-256；qop 必发；ABNF 更新 |
| 20 | [RFC 8898](https://www.rfc-editor.org/rfc/rfc8898.txt) | 2020-09 | Third-Party Token-Based Authentication and Authorization for SIP | 更新 | RFC 3261 §22.2, §22.3, §22.4 | Bearer 方案；同一 realm 多认证方案挑战时按本地策略选一种 |
| 21 | [RFC 8996](https://www.rfc-editor.org/rfc/rfc8996.txt) | 2021-03 | Deprecating TLS 1.0 and TLS 1.1 | 更新(BCP 195) | RFC 3261 §26.2.1, §26.2.2, §26.3, §26.4.3 | TLS 1.0/1.1 MUST NOT 使用；最低 TLS 1.2；禁止版本回退 |

## 更新块索引（按在本文中出现顺序）

- [更新块 RFC5621-3.2/4.2/8](#upd-RFC5621-3-2-4-2-8)
- [更新块 RFC5630-8.1.3.5](#upd-RFC5630-8-1-3-5)
- [更新块 RFC5626-4/6](#upd-RFC5626-4-6)
- [更新块 RFC5630-10.2.1](#upd-RFC5630-10-2-1)
- [更新块 RFC6665-4.4.1](#upd-RFC6665-4-4-1)
- [更新块 RFC4916-4.4](#upd-RFC4916-4-4)
- [更新块 RFC6141-4.7](#upd-RFC6141-4-7)
- [更新块 RFC6141-4.6](#upd-RFC6141-4-6)
- [更新块 RFC6026-8.1](#upd-RFC6026-8-1)
- [更新块 RFC6141-3/5](#upd-RFC6141-3-5)
- [更新块 RFC5393-4.2.2](#upd-RFC5393-4-2-2)
- [更新块 RFC5393-4.2.1](#upd-RFC5393-4-2-1)
- [更新块 RFC4320-4.2](#upd-RFC4320-4-2)
- [更新块 RFC6026-8.2](#upd-RFC6026-8-2)
- [更新块 RFC5630-16.7](#upd-RFC5630-16-7)
- [更新块 RFC6026-8.3](#upd-RFC6026-8-3)
- [更新块 RFC6026-8.4](#upd-RFC6026-8-4)
- [更新块 RFC6026-8.5](#upd-RFC6026-8-5)
- [更新块 RFC6026-8.6/8.7](#upd-RFC6026-8-6-8-7)
- [更新块 RFC4320-4.1](#upd-RFC4320-4-1)
- [更新块 RFC6026-8.8](#upd-RFC6026-8-8)
- [更新块 RFC6026-8.9](#upd-RFC6026-8-9)
- [更新块 RFC6026-8.10](#upd-RFC6026-8-10)
- [更新块 RFC5630-19.1](#upd-RFC5630-19-1)
- [更新块 RFC5954-4.2](#upd-RFC5954-4-2)
- [更新块 RFC8217-3](#upd-RFC8217-3)
- [更新块 RFC7462-4.1/4.2](#upd-RFC7462-4-1-4-2)
- [更新块 RFC7463-7](#upd-RFC7463-7)
- [更新块 RFC6878-2](#upd-RFC6878-2)
- [更新块 RFC5630-20.43](#upd-RFC5630-20-43)
- [更新块 RFC6665-8](#upd-RFC6665-8)
- [更新块 RFC6665-8.3](#upd-RFC6665-8-3)
- [更新块 RFC5626-11.5/11.6](#upd-RFC5626-11-5-11-6)
- [更新块 RFC5393-6.2](#upd-RFC5393-6-2)
- [更新块 RFC8760-2.3/2.4](#upd-RFC8760-2-3-2-4)
- [更新块 RFC8898-2.1.1](#upd-RFC8898-2-1-1)
- [更新块 RFC8760-2.6/2.7](#upd-RFC8760-2-6-2-7)
- [更新块 RFC8591-4.3/7.3](#upd-RFC8591-4-3-7-3)
- [更新块 RFC3853-3](#upd-RFC3853-3)
- [更新块 RFC5954-4.1](#upd-RFC5954-4-1)
- [更新块 RFC8996-1.1/4/5](#upd-RFC8996-1-1-4-5)
- [更新块 RFC5630-26.2.2](#upd-RFC5630-26-2-2)
- [更新块 RFC5922-A.2.1](#upd-RFC5922-A-2-1)
- [更新块 RFC5922-7](#upd-RFC5922-7)
- [更新块 RFC5630-26.4.4](#upd-RFC5630-26-4-4)
- [更新块 RFC5630-27.2](#upd-RFC5630-27-2)
- [更新块 RFC6026-8.11](#upd-RFC6026-8-11)

---

## 第二部分 —— RFC 3261 原文（已插入更新块）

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

```text
SIP: Session Initiation Protocol
```

<a id="sec-status-of-this-memo"></a>

## 本备忘录的状态

本文档规定了一个面向 Internet 社区的标准跟踪协议，并征求讨论与改进意见。请参阅当前版本的 "Internet Official Protocol Standards"（STD 1），了解本协议的标准化状态与状态。本备忘录的发布不受限制。

<a id="sec-copyright-notice"></a>

## 版权声明

Copyright (C) The Internet Society (2002)。保留所有权利。

<a id="sec-abstract"></a>

## 摘要

本文档描述会话初始协议（Session Initiation Protocol，SIP）：一种用于与一个或多个参与者创建、修改和终止会话的应用层控制（信令）协议。这些会话包括 Internet 电话、多媒体分发以及多媒体会议。

用于创建会话的 SIP 邀请（invitation）携带会话描述，使参与者能够就一组兼容的媒体类型达成一致。SIP 使用称为代理服务器的元素来帮助把请求路由到用户的当前位置、对用户进行服务认证与授权、实现运营商的呼叫路由策略，并向用户提供各种特性。SIP 还提供注册功能，允许用户上传其当前位置以供代理服务器使用。SIP 运行在若干种不同的传输协议之上。

<a id="sec-table-of-contents"></a>

## 目录

- [本备忘录的状态](#sec-status-of-this-memo)
- [版权声明](#sec-copyright-notice)
- [摘要](#sec-abstract)
- [目录](#sec-table-of-contents)
- [1 引言](#sec-1)
- [2 SIP 功能概述](#sec-2)
- [3 术语](#sec-3)
- [4 操作概述](#sec-4)
- [5 协议结构](#sec-5)
- [6 定义](#sec-6)
- [7 SIP 消息](#sec-7)
  - [7.1 请求](#sec-7.1)
  - [7.2 响应](#sec-7.2)
  - [7.3 头字段](#sec-7.3)
    - [7.3.1 头字段格式](#sec-7.3.1)
    - [7.3.2 头字段分类](#sec-7.3.2)
    - [7.3.3 紧缩形式](#sec-7.3.3)
  - [7.4 消息体](#sec-7.4)
    - [7.4.1 消息体类型](#sec-7.4.1)
    - [7.4.2 消息体长度](#sec-7.4.2)
  - [7.5 SIP 消息的定界](#sec-7.5)
- [8 通用用户代理行为](#sec-8)
  - [8.1 UAC 行为](#sec-8.1)
    - [8.1.1 生成请求](#sec-8.1.1)
      - [8.1.1.1 Request-URI](#sec-8.1.1.1)
      - [8.1.1.2 To](#sec-8.1.1.2)
      - [8.1.1.3 From](#sec-8.1.1.3)
      - [8.1.1.4 Call-ID](#sec-8.1.1.4)
      - [8.1.1.5 CSeq](#sec-8.1.1.5)
      - [8.1.1.6 Max-Forwards](#sec-8.1.1.6)
      - [8.1.1.7 Via](#sec-8.1.1.7)
      - [8.1.1.8 Contact](#sec-8.1.1.8)
      - [8.1.1.9 Supported 与 Require](#sec-8.1.1.9)
      - [8.1.1.10 其他消息成分](#sec-8.1.1.10)
    - [8.1.2 发送请求](#sec-8.1.2)
    - [8.1.3 处理响应](#sec-8.1.3)
      - [8.1.3.1 事务层错误](#sec-8.1.3.1)
      - [8.1.3.2 无法识别的响应](#sec-8.1.3.2)
      - [8.1.3.3 Via](#sec-8.1.3.3)
      - [8.1.3.4 处理 3xx 响应](#sec-8.1.3.4)
      - [8.1.3.5 处理 4xx 响应](#sec-8.1.3.5)
  - [8.2 UAS 行为](#sec-8.2)
    - [8.2.1 方法检查](#sec-8.2.1)
    - [8.2.2 头字段检查](#sec-8.2.2)
      - [8.2.2.1 To 与 Request-URI](#sec-8.2.2.1)
      - [8.2.2.2 合并请求](#sec-8.2.2.2)
      - [8.2.2.3 Require](#sec-8.2.2.3)
    - [8.2.3 内容处理](#sec-8.2.3)
    - [8.2.4 应用扩展](#sec-8.2.4)
    - [8.2.5 处理请求](#sec-8.2.5)
    - [8.2.6 生成响应](#sec-8.2.6)
      - [8.2.6.1 发送临时响应](#sec-8.2.6.1)
      - [8.2.6.2 头字段与 tag](#sec-8.2.6.2)
    - [8.2.7 无状态 UAS 行为](#sec-8.2.7)
  - [8.3 重定向服务器](#sec-8.3)
- [9 取消请求](#sec-9)
  - [9.1 客户端行为](#sec-9.1)
  - [9.2 服务器行为](#sec-9.2)
- [10 注册](#sec-10)
  - [10.1 概述](#sec-10.1)
  - [10.2 构造 REGISTER 请求](#sec-10.2)
    - [10.2.1 添加绑定](#sec-10.2.1)
      - [10.2.1.1 设置联系地址的过期时间间隔](#sec-10.2.1.1)
      - [10.2.1.2 联系地址之间的优先级](#sec-10.2.1.2)
    - [10.2.2 移除绑定](#sec-10.2.2)
    - [10.2.3 获取绑定](#sec-10.2.3)
    - [10.2.4 刷新绑定](#sec-10.2.4)
    - [10.2.5 设置内部时钟](#sec-10.2.5)
    - [10.2.6 发现注册服务器](#sec-10.2.6)
    - [10.2.7 发送请求](#sec-10.2.7)
    - [10.2.8 错误响应](#sec-10.2.8)
  - [10.3 处理 REGISTER 请求](#sec-10.3)
- [11 查询能力](#sec-11)
  - [11.1 构造 OPTIONS 请求](#sec-11.1)
  - [11.2 处理 OPTIONS 请求](#sec-11.2)
- [12 对话](#sec-12)
  - [12.1 对话的建立](#sec-12.1)
    - [12.1.1 UAS 行为](#sec-12.1.1)
    - [12.1.2 UAC 行为](#sec-12.1.2)
  - [12.2 对话内的请求](#sec-12.2)
    - [12.2.1 UAC 行为](#sec-12.2.1)
      - [12.2.1.1 生成请求](#sec-12.2.1.1)
      - [12.2.1.2 处理响应](#sec-12.2.1.2)
    - [12.2.2 UAS 行为](#sec-12.2.2)
  - [12.3 对话的终止](#sec-12.3)
- [13 会话的发起](#sec-13)
  - [13.1 概述](#sec-13.1)
  - [13.2 UAC 处理](#sec-13.2)
    - [13.2.1 创建初始 INVITE](#sec-13.2.1)
    - [13.2.2 处理 INVITE 响应](#sec-13.2.2)
      - [13.2.2.1 1xx 响应](#sec-13.2.2.1)
      - [13.2.2.2 3xx 响应](#sec-13.2.2.2)
      - [13.2.2.3 4xx、5xx 和 6xx 响应](#sec-13.2.2.3)
      - [13.2.2.4 2xx 响应](#sec-13.2.2.4)
  - [13.3 UAS 处理](#sec-13.3)
    - [13.3.1 对 INVITE 的处理](#sec-13.3.1)
      - [13.3.1.1 进展](#sec-13.3.1.1)
      - [13.3.1.2 INVITE 被重定向](#sec-13.3.1.2)
      - [13.3.1.3 INVITE 被拒绝](#sec-13.3.1.3)
      - [13.3.1.4 INVITE 被接受](#sec-13.3.1.4)
- [14 修改现有会话](#sec-14)
  - [14.1 UAC 行为](#sec-14.1)
  - [14.2 UAS 行为](#sec-14.2)
- [15 终止会话](#sec-15)
  - [15.1 使用 BYE 请求终止会话](#sec-15.1)
    - [15.1.1 UAC 行为](#sec-15.1.1)
    - [15.1.2 UAS 行为](#sec-15.1.2)
- [16 代理行为](#sec-16)
  - [16.1 概述](#sec-16.1)
  - [16.2 有状态代理](#sec-16.2)
  - [16.3 请求校验](#sec-16.3)
  - [16.4 路由信息预处理](#sec-16.4)
  - [16.5 确定请求目标](#sec-16.5)
  - [16.6 请求转发](#sec-16.6)
  - [16.7 响应处理](#sec-16.7)
  - [16.8 处理定时器 C](#sec-16.8)
  - [16.9 处理传输错误](#sec-16.9)
  - [16.10 CANCEL 处理](#sec-16.10)
  - [16.11 无状态代理](#sec-16.11)
  - [16.12 代理路由处理小结](#sec-16.12)
    - [16.12.1 示例](#sec-16.12.1)
      - [16.12.1.1 基本 SIP 梯形](#sec-16.12.1.1)
      - [16.12.1.2 穿越严格路由代理](#sec-16.12.1.2)
      - [16.12.1.3 重写 Record-Route 头字段值](#sec-16.12.1.3)
- [17 事务](#sec-17)
  - [17.1 客户端事务](#sec-17.1)
    - [17.1.1 INVITE 客户端事务](#sec-17.1.1)
      - [17.1.1.1 INVITE 事务概述](#sec-17.1.1.1)
      - [17.1.1.2 形式化描述](#sec-17.1.1.2)
      - [17.1.1.3 ACK 请求的构造](#sec-17.1.1.3)
    - [17.1.2 非 INVITE 客户端事务](#sec-17.1.2)
      - [17.1.2.1 非 INVITE 事务概述](#sec-17.1.2.1)
      - [17.1.2.2 形式化描述](#sec-17.1.2.2)
    - [17.1.3 将响应匹配到客户端事务](#sec-17.1.3)
    - [17.1.4 处理传输错误](#sec-17.1.4)
  - [17.2 服务器事务](#sec-17.2)
    - [17.2.1 INVITE 服务器事务](#sec-17.2.1)
    - [17.2.2 非 INVITE 服务器事务](#sec-17.2.2)
    - [17.2.3 将请求匹配到服务器事务](#sec-17.2.3)
    - [17.2.4 处理传输错误](#sec-17.2.4)
- [18 传输](#sec-18)
  - [18.1 客户端](#sec-18.1)
    - [18.1.1 发送请求](#sec-18.1.1)
    - [18.1.2 接收响应](#sec-18.1.2)
  - [18.2 服务器](#sec-18.2)
    - [18.2.1 接收请求](#sec-18.2.1)
    - [18.2.2 发送响应](#sec-18.2.2)
  - [18.3 框架（Framing）](#sec-18.3)
  - [18.4 错误处理](#sec-18.4)
- [19 通用消息组件](#sec-19)
  - [19.1 SIP 和 SIPS 统一资源指示符](#sec-19.1)
    - [19.1.1 SIP 和 SIPS URI 组件](#sec-19.1.1)
    - [19.1.2 字符转义要求](#sec-19.1.2)
    - [19.1.3 SIP 和 SIPS URI 示例](#sec-19.1.3)
    - [19.1.4 URI 比较](#sec-19.1.4)
    - [19.1.5 从 URI 构造请求](#sec-19.1.5)
    - [19.1.6 SIP URI 与 tel URL 的关系](#sec-19.1.6)
  - [19.2 选项标签（Option Tags）](#sec-19.2)
  - [19.3 标签（Tags）](#sec-19.3)
- [20 头字段](#sec-20)
  - [20.1 Accept](#sec-20.1)
  - [20.2 Accept-Encoding](#sec-20.2)
  - [20.3 Accept-Language](#sec-20.3)
  - [20.4 Alert-Info](#sec-20.4)
  - [20.5 Allow](#sec-20.5)
  - [20.6 Authentication-Info](#sec-20.6)
  - [20.7 Authorization](#sec-20.7)
  - [20.8 Call-ID](#sec-20.8)
  - [20.9 Call-Info](#sec-20.9)
  - [20.10 Contact](#sec-20.10)
  - [20.11 Content-Disposition](#sec-20.11)
  - [20.12 Content-Encoding](#sec-20.12)
  - [20.13 Content-Language](#sec-20.13)
  - [20.14 Content-Length](#sec-20.14)
  - [20.15 Content-Type](#sec-20.15)
  - [20.16 CSeq](#sec-20.16)
  - [20.17 Date](#sec-20.17)
  - [20.18 Error-Info](#sec-20.18)
  - [20.19 Expires](#sec-20.19)
  - [20.20 From](#sec-20.20)
  - [20.21 In-Reply-To](#sec-20.21)
  - [20.22 Max-Forwards](#sec-20.22)
  - [20.23 Min-Expires](#sec-20.23)
  - [20.24 MIME-Version](#sec-20.24)
  - [20.25 Organization](#sec-20.25)
  - [20.26 Priority](#sec-20.26)
  - [20.27 Proxy-Authenticate](#sec-20.27)
  - [20.28 Proxy-Authorization](#sec-20.28)
  - [20.29 Proxy-Require](#sec-20.29)
  - [20.30 Record-Route](#sec-20.30)
  - [20.31 Reply-To](#sec-20.31)
  - [20.32 Require](#sec-20.32)
  - [20.33 Retry-After](#sec-20.33)
  - [20.34 Route](#sec-20.34)
  - [20.35 Server](#sec-20.35)
  - [20.36 Subject](#sec-20.36)
  - [20.37 Supported](#sec-20.37)
  - [20.38 Timestamp](#sec-20.38)
  - [20.39 To](#sec-20.39)
  - [20.40 Unsupported](#sec-20.40)
  - [20.41 User-Agent](#sec-20.41)
  - [20.42 Via](#sec-20.42)
  - [20.43 Warning](#sec-20.43)
  - [20.44 WWW-Authenticate](#sec-20.44)
- [21 响应码](#sec-21)
  - [21.1 临时响应 1xx](#sec-21.1)
    - [21.1.1 100 Trying](#sec-21.1.1)
    - [21.1.2 180 Ringing](#sec-21.1.2)
    - [21.1.3 181 Call Is Being Forwarded](#sec-21.1.3)
    - [21.1.4 182 Queued](#sec-21.1.4)
    - [21.1.5 183 Session Progress](#sec-21.1.5)
  - [21.2 成功 2xx](#sec-21.2)
    - [21.2.1 200 OK](#sec-21.2.1)
  - [21.3 重定向 3xx](#sec-21.3)
    - [21.3.1 300 Multiple Choices](#sec-21.3.1)
    - [21.3.2 301 Moved Permanently](#sec-21.3.2)
    - [21.3.3 302 Moved Temporarily](#sec-21.3.3)
    - [21.3.4 305 Use Proxy](#sec-21.3.4)
    - [21.3.5 380 Alternative Service](#sec-21.3.5)
  - [21.4 请求失败 4xx](#sec-21.4)
    - [21.4.1 400 Bad Request](#sec-21.4.1)
    - [21.4.2 401 Unauthorized](#sec-21.4.2)
    - [21.4.3 402 Payment Required](#sec-21.4.3)
    - [21.4.4 403 Forbidden](#sec-21.4.4)
    - [21.4.5 404 Not Found](#sec-21.4.5)
    - [21.4.6 405 Method Not Allowed](#sec-21.4.6)
    - [21.4.7 406 Not Acceptable](#sec-21.4.7)
    - [21.4.8 407 Proxy Authentication Required](#sec-21.4.8)
    - [21.4.9 408 Request Timeout](#sec-21.4.9)
    - [21.4.10 410 Gone](#sec-21.4.10)
    - [21.4.11 413 Request Entity Too Large](#sec-21.4.11)
    - [21.4.12 414 Request-URI Too Long](#sec-21.4.12)
    - [21.4.13 415 Unsupported Media Type](#sec-21.4.13)
    - [21.4.14 416 Unsupported URI Scheme](#sec-21.4.14)
    - [21.4.15 420 Bad Extension](#sec-21.4.15)
    - [21.4.16 421 Extension Required](#sec-21.4.16)
    - [21.4.17 423 Interval Too Brief](#sec-21.4.17)
    - [21.4.18 480 Temporarily Unavailable](#sec-21.4.18)
    - [21.4.19 481 Call/Transaction Does Not Exist](#sec-21.4.19)
    - [21.4.20 482 Loop Detected](#sec-21.4.20)
    - [21.4.21 483 Too Many Hops](#sec-21.4.21)
    - [21.4.22 484 Address Incomplete](#sec-21.4.22)
    - [21.4.23 485 Ambiguous](#sec-21.4.23)
    - [21.4.24 486 Busy Here](#sec-21.4.24)
    - [21.4.25 487 Request Terminated](#sec-21.4.25)
    - [21.4.26 488 Not Acceptable Here](#sec-21.4.26)
    - [21.4.27 491 Request Pending](#sec-21.4.27)
    - [21.4.28 493 Undecipherable](#sec-21.4.28)
  - [21.5 服务器失败 5xx](#sec-21.5)
    - [21.5.1 500 Server Internal Error](#sec-21.5.1)
    - [21.5.2 501 Not Implemented](#sec-21.5.2)
    - [21.5.3 502 Bad Gateway](#sec-21.5.3)
    - [21.5.4 503 Service Unavailable](#sec-21.5.4)
    - [21.5.5 504 Server Time-out](#sec-21.5.5)
    - [21.5.6 505 Version Not Supported](#sec-21.5.6)
    - [21.5.7 513 Message Too Large](#sec-21.5.7)
  - [21.6 全局失败 6xx](#sec-21.6)
    - [21.6.1 600 Busy Everywhere](#sec-21.6.1)
    - [21.6.2 603 Decline](#sec-21.6.2)
    - [21.6.3 604 Does Not Exist Anywhere](#sec-21.6.3)
    - [21.6.4 606 Not Acceptable](#sec-21.6.4)
- [22 HTTP 认证的使用](#sec-22)
  - [22.1 框架](#sec-22.1)
  - [22.2 用户到用户认证](#sec-22.2)
  - [22.3 代理到用户认证](#sec-22.3)
  - [22.4 Digest 认证方案](#sec-22.4)
- [23 S/MIME](#sec-23)
  - [23.1 S/MIME 证书](#sec-23.1)
  - [23.2 S/MIME 密钥交换](#sec-23.2)
  - [23.3 保护 MIME 体](#sec-23.3)
  - [23.4 使用 S/MIME 的 SIP 头部隐私与完整性：SIP 隧道化](#sec-23.4)
    - [23.4.1 SIP 头部的完整性与机密性属性](#sec-23.4.1)
      - [23.4.1.1 完整性](#sec-23.4.1.1)
      - [23.4.1.2 机密性](#sec-23.4.1.2)
    - [23.4.2 隧道化完整性与认证](#sec-23.4.2)
    - [23.4.3 隧道化加密](#sec-23.4.3)
- [24 示例](#sec-24)
  - [24.1 注册](#sec-24.1)
  - [24.2 会话建立](#sec-24.2)
- [25 SIP 协议的扩充 BNF](#sec-25)
  - [25.1 基本规则](#sec-25.1)
  - [26.1 攻击与威胁模型](#sec-26.1)
    - [26.1.1 注册劫持](#sec-26.1.1)
    - [26.1.2 冒充服务器](#sec-26.1.2)
    - [26.1.3 篡改消息体](#sec-26.1.3)
    - [26.1.4 拆除会话](#sec-26.1.4)
    - [26.1.5 拒绝服务与放大](#sec-26.1.5)
  - [26.2 安全机制](#sec-26.2)
    - [26.2.1 传输层与网络层安全](#sec-26.2.1)
    - [26.2.2 SIPS URI 方案](#sec-26.2.2)
    - [26.2.3 HTTP 认证](#sec-26.2.3)
    - [26.2.4 S/MIME](#sec-26.2.4)
  - [26.3 实现安全机制](#sec-26.3)
    - [26.3.1 对 SIP 实现者的要求](#sec-26.3.1)
    - [26.3.2 安全解决方案](#sec-26.3.2)
      - [26.3.2.1 注册](#sec-26.3.2.1)
      - [26.3.2.2 域间请求](#sec-26.3.2.2)
      - [26.3.2.3 对等请求](#sec-26.3.2.3)
      - [26.3.2.4 DoS 防护](#sec-26.3.2.4)
  - [26.4 局限性](#sec-26.4)
    - [26.4.1 HTTP Digest](#sec-26.4.1)
    - [26.4.2 S/MIME](#sec-26.4.2)
    - [26.4.3 TLS](#sec-26.4.3)
    - [26.4.4 SIPS URI](#sec-26.4.4)
  - [26.5 隐私](#sec-26.5)
- [27 IANA 考量](#sec-27)
  - [27.1 选项标签](#sec-27.1)
  - [27.2 警告码（Warn-Codes）](#sec-27.2)
  - [27.3 头字段名](#sec-27.3)
  - [27.4 方法和响应码](#sec-27.4)
  - [27.5 "message/sip" MIME 类型](#sec-27.5)
  - [27.6 新的 Content-Disposition 参数注册](#sec-27.6)
- [28 相对 RFC 2543 的变化](#sec-28)
  - [28.1 主要功能变化](#sec-28.1)
  - [28.2 次要功能变化](#sec-28.2)
- [29 规范性引用](#sec-29)
- [30 参考性引用](#sec-30)
- [定时器取值表](#sec-a-table-of-timer-values)
- [致谢](#sec-acknowledgments)
- [作者地址](#sec-authors-addresses)
- [完整版权声明](#sec-full-copyright-statement)
- [致谢（Acknowledgement）](#sec-acknowledgement)

- [本备忘录的状态](#sec-status-of-this-memo)
- [版权声明](#sec-copyright-notice)
- [摘要](#sec-abstract)
- [目录](#sec-table-of-contents)
- [1 引言](#sec-1)
- [2 SIP 功能概述](#sec-2)
- [3 术语](#sec-3)
- [4 操作概述](#sec-4)
- [5 协议结构](#sec-5)
- [6 定义](#sec-6)
- [7 SIP 消息](#sec-7)
  - [7.1 请求](#sec-7.1)
  - [7.2 响应](#sec-7.2)
  - [7.3 头字段](#sec-7.3)
    - [7.3.1 头字段格式](#sec-7.3.1)
    - [7.3.2 头字段分类](#sec-7.3.2)
    - [7.3.3 紧缩形式](#sec-7.3.3)
  - [7.4 消息体](#sec-7.4)
    - [7.4.1 消息体类型](#sec-7.4.1)
    - [7.4.2 消息体长度](#sec-7.4.2)
  - [7.5 SIP 消息的定界](#sec-7.5)
- [8 通用用户代理行为](#sec-8)
  - [8.1 UAC 行为](#sec-8.1)
    - [8.1.1 生成请求](#sec-8.1.1)
      - [8.1.1.1 Request-URI](#sec-8.1.1.1)
      - [8.1.1.2 To](#sec-8.1.1.2)
      - [8.1.1.3 From](#sec-8.1.1.3)
      - [8.1.1.4 Call-ID](#sec-8.1.1.4)
      - [8.1.1.5 CSeq](#sec-8.1.1.5)
      - [8.1.1.6 Max-Forwards](#sec-8.1.1.6)
      - [8.1.1.7 Via](#sec-8.1.1.7)
      - [8.1.1.8 Contact](#sec-8.1.1.8)
      - [8.1.1.9 Supported 与 Require](#sec-8.1.1.9)
      - [8.1.1.10 其他消息成分](#sec-8.1.1.10)
    - [8.1.2 发送请求](#sec-8.1.2)
    - [8.1.3 处理响应](#sec-8.1.3)
      - [8.1.3.1 事务层错误](#sec-8.1.3.1)
      - [8.1.3.2 无法识别的响应](#sec-8.1.3.2)
      - [8.1.3.3 Via](#sec-8.1.3.3)
      - [8.1.3.4 处理 3xx 响应](#sec-8.1.3.4)
      - [8.1.3.5 处理 4xx 响应](#sec-8.1.3.5)
  - [8.2 UAS 行为](#sec-8.2)
    - [8.2.1 方法检查](#sec-8.2.1)
    - [8.2.2 头字段检查](#sec-8.2.2)
      - [8.2.2.1 To 与 Request-URI](#sec-8.2.2.1)
      - [8.2.2.2 合并请求](#sec-8.2.2.2)
      - [8.2.2.3 Require](#sec-8.2.2.3)
    - [8.2.3 内容处理](#sec-8.2.3)
    - [8.2.4 应用扩展](#sec-8.2.4)
    - [8.2.5 处理请求](#sec-8.2.5)
    - [8.2.6 生成响应](#sec-8.2.6)
      - [8.2.6.1 发送临时响应](#sec-8.2.6.1)
      - [8.2.6.2 头字段与 tag](#sec-8.2.6.2)
    - [8.2.7 无状态 UAS 行为](#sec-8.2.7)
  - [8.3 重定向服务器](#sec-8.3)
- [9 取消请求](#sec-9)
  - [9.1 客户端行为](#sec-9.1)
  - [9.2 服务器行为](#sec-9.2)
- [10 注册](#sec-10)
  - [10.1 概述](#sec-10.1)
  - [10.2 构造 REGISTER 请求](#sec-10.2)
    - [10.2.1 添加绑定](#sec-10.2.1)
      - [10.2.1.1 设置联系地址的过期时间间隔](#sec-10.2.1.1)
      - [10.2.1.2 联系地址之间的优先级](#sec-10.2.1.2)
    - [10.2.2 移除绑定](#sec-10.2.2)
    - [10.2.3 获取绑定](#sec-10.2.3)
    - [10.2.4 刷新绑定](#sec-10.2.4)
    - [10.2.5 设置内部时钟](#sec-10.2.5)
    - [10.2.6 发现注册服务器](#sec-10.2.6)
    - [10.2.7 发送请求](#sec-10.2.7)
    - [10.2.8 错误响应](#sec-10.2.8)
  - [10.3 处理 REGISTER 请求](#sec-10.3)
- [11 查询能力](#sec-11)
  - [11.1 构造 OPTIONS 请求](#sec-11.1)
  - [11.2 处理 OPTIONS 请求](#sec-11.2)
- [12 对话](#sec-12)
  - [12.1 对话的建立](#sec-12.1)
    - [12.1.1 UAS 行为](#sec-12.1.1)
    - [12.1.2 UAC 行为](#sec-12.1.2)
  - [12.2 对话内的请求](#sec-12.2)
    - [12.2.1 UAC 行为](#sec-12.2.1)
      - [12.2.1.1 生成请求](#sec-12.2.1.1)
      - [12.2.1.2 处理响应](#sec-12.2.1.2)
    - [12.2.2 UAS 行为](#sec-12.2.2)
  - [12.3 对话的终止](#sec-12.3)
- [13 会话的发起](#sec-13)
  - [13.1 概述](#sec-13.1)
  - [13.2 UAC 处理](#sec-13.2)
    - [13.2.1 创建初始 INVITE](#sec-13.2.1)
    - [13.2.2 处理 INVITE 响应](#sec-13.2.2)
      - [13.2.2.1 1xx 响应](#sec-13.2.2.1)
      - [13.2.2.2 3xx 响应](#sec-13.2.2.2)
      - [13.2.2.3 4xx、5xx 和 6xx 响应](#sec-13.2.2.3)
      - [13.2.2.4 2xx 响应](#sec-13.2.2.4)
  - [13.3 UAS 处理](#sec-13.3)
    - [13.3.1 对 INVITE 的处理](#sec-13.3.1)
      - [13.3.1.1 进展](#sec-13.3.1.1)
      - [13.3.1.2 INVITE 被重定向](#sec-13.3.1.2)
      - [13.3.1.3 INVITE 被拒绝](#sec-13.3.1.3)
      - [13.3.1.4 INVITE 被接受](#sec-13.3.1.4)
- [14 修改现有会话](#sec-14)
  - [14.1 UAC 行为](#sec-14.1)
  - [14.2 UAS 行为](#sec-14.2)
- [15 终止会话](#sec-15)
  - [15.1 使用 BYE 请求终止会话](#sec-15.1)
    - [15.1.1 UAC 行为](#sec-15.1.1)
    - [15.1.2 UAS 行为](#sec-15.1.2)
- [16 代理行为](#sec-16)
  - [16.1 概述](#sec-16.1)
  - [16.2 有状态代理](#sec-16.2)
  - [16.3 请求校验](#sec-16.3)
  - [16.4 路由信息预处理](#sec-16.4)
  - [16.5 确定请求目标](#sec-16.5)
  - [16.6 请求转发](#sec-16.6)
  - [16.7 响应处理](#sec-16.7)
  - [16.8 处理定时器 C](#sec-16.8)
  - [16.9 处理传输错误](#sec-16.9)
  - [16.10 CANCEL 处理](#sec-16.10)
  - [16.11 无状态代理](#sec-16.11)
  - [16.12 代理路由处理小结](#sec-16.12)
    - [16.12.1 示例](#sec-16.12.1)
      - [16.12.1.1 基本 SIP 梯形](#sec-16.12.1.1)
      - [16.12.1.2 穿越严格路由代理](#sec-16.12.1.2)
      - [16.12.1.3 重写 Record-Route 头字段值](#sec-16.12.1.3)
- [17 事务](#sec-17)
  - [17.1 客户端事务](#sec-17.1)
    - [17.1.1 INVITE 客户端事务](#sec-17.1.1)
      - [17.1.1.1 INVITE 事务概述](#sec-17.1.1.1)
      - [17.1.1.2 形式化描述](#sec-17.1.1.2)
      - [17.1.1.3 ACK 请求的构造](#sec-17.1.1.3)
    - [17.1.2 非 INVITE 客户端事务](#sec-17.1.2)
      - [17.1.2.1 非 INVITE 事务概述](#sec-17.1.2.1)
      - [17.1.2.2 形式化描述](#sec-17.1.2.2)
    - [17.1.3 将响应匹配到客户端事务](#sec-17.1.3)
    - [17.1.4 处理传输错误](#sec-17.1.4)
  - [17.2 服务器事务](#sec-17.2)
    - [17.2.1 INVITE 服务器事务](#sec-17.2.1)
    - [17.2.2 非 INVITE 服务器事务](#sec-17.2.2)
    - [17.2.3 将请求匹配到服务器事务](#sec-17.2.3)
    - [17.2.4 处理传输错误](#sec-17.2.4)
- [18 传输](#sec-18)
  - [18.1 客户端](#sec-18.1)
    - [18.1.1 发送请求](#sec-18.1.1)
    - [18.1.2 接收响应](#sec-18.1.2)
  - [18.2 服务器](#sec-18.2)
    - [18.2.1 接收请求](#sec-18.2.1)
    - [18.2.2 发送响应](#sec-18.2.2)
  - [18.3 框架（Framing）](#sec-18.3)
  - [18.4 错误处理](#sec-18.4)
- [19 通用消息组件](#sec-19)
  - [19.1 SIP 和 SIPS 统一资源指示符](#sec-19.1)
    - [19.1.1 SIP 和 SIPS URI 组件](#sec-19.1.1)
    - [19.1.2 字符转义要求](#sec-19.1.2)
    - [19.1.3 SIP 和 SIPS URI 示例](#sec-19.1.3)
    - [19.1.4 URI 比较](#sec-19.1.4)
    - [19.1.5 从 URI 构造请求](#sec-19.1.5)
    - [19.1.6 SIP URI 与 tel URL 的关系](#sec-19.1.6)
  - [19.2 选项标签（Option Tags）](#sec-19.2)
  - [19.3 标签（Tags）](#sec-19.3)
- [20 头字段](#sec-20)
  - [20.1 Accept](#sec-20.1)
  - [20.2 Accept-Encoding](#sec-20.2)
  - [20.3 Accept-Language](#sec-20.3)
  - [20.4 Alert-Info](#sec-20.4)
  - [20.5 Allow](#sec-20.5)
  - [20.6 Authentication-Info](#sec-20.6)
  - [20.7 Authorization](#sec-20.7)
  - [20.8 Call-ID](#sec-20.8)
  - [20.9 Call-Info](#sec-20.9)
  - [20.10 Contact](#sec-20.10)
  - [20.11 Content-Disposition](#sec-20.11)
  - [20.12 Content-Encoding](#sec-20.12)
  - [20.13 Content-Language](#sec-20.13)
  - [20.14 Content-Length](#sec-20.14)
  - [20.15 Content-Type](#sec-20.15)
  - [20.16 CSeq](#sec-20.16)
  - [20.17 Date](#sec-20.17)
  - [20.18 Error-Info](#sec-20.18)
  - [20.19 Expires](#sec-20.19)
  - [20.20 From](#sec-20.20)
  - [20.21 In-Reply-To](#sec-20.21)
  - [20.22 Max-Forwards](#sec-20.22)
  - [20.23 Min-Expires](#sec-20.23)
  - [20.24 MIME-Version](#sec-20.24)
  - [20.25 Organization](#sec-20.25)
  - [20.26 Priority](#sec-20.26)
  - [20.27 Proxy-Authenticate](#sec-20.27)
  - [20.28 Proxy-Authorization](#sec-20.28)
  - [20.29 Proxy-Require](#sec-20.29)
  - [20.30 Record-Route](#sec-20.30)
  - [20.31 Reply-To](#sec-20.31)
  - [20.32 Require](#sec-20.32)
  - [20.33 Retry-After](#sec-20.33)
  - [20.34 Route](#sec-20.34)
  - [20.35 Server](#sec-20.35)
  - [20.36 Subject](#sec-20.36)
  - [20.37 Supported](#sec-20.37)
  - [20.38 Timestamp](#sec-20.38)
  - [20.39 To](#sec-20.39)
  - [20.40 Unsupported](#sec-20.40)
  - [20.41 User-Agent](#sec-20.41)
  - [20.42 Via](#sec-20.42)
  - [20.43 Warning](#sec-20.43)
  - [20.44 WWW-Authenticate](#sec-20.44)
- [21 响应码](#sec-21)
  - [21.1 临时响应 1xx](#sec-21.1)
    - [21.1.1 100 Trying](#sec-21.1.1)
    - [21.1.2 180 Ringing](#sec-21.1.2)
    - [21.1.3 181 Call Is Being Forwarded](#sec-21.1.3)
    - [21.1.4 182 Queued](#sec-21.1.4)
    - [21.1.5 183 Session Progress](#sec-21.1.5)
  - [21.2 成功 2xx](#sec-21.2)
    - [21.2.1 200 OK](#sec-21.2.1)
  - [21.3 重定向 3xx](#sec-21.3)
    - [21.3.1 300 Multiple Choices](#sec-21.3.1)
    - [21.3.2 301 Moved Permanently](#sec-21.3.2)
    - [21.3.3 302 Moved Temporarily](#sec-21.3.3)
    - [21.3.4 305 Use Proxy](#sec-21.3.4)
    - [21.3.5 380 Alternative Service](#sec-21.3.5)
  - [21.4 请求失败 4xx](#sec-21.4)
    - [21.4.1 400 Bad Request](#sec-21.4.1)
    - [21.4.2 401 Unauthorized](#sec-21.4.2)
    - [21.4.3 402 Payment Required](#sec-21.4.3)
    - [21.4.4 403 Forbidden](#sec-21.4.4)
    - [21.4.5 404 Not Found](#sec-21.4.5)
    - [21.4.6 405 Method Not Allowed](#sec-21.4.6)
    - [21.4.7 406 Not Acceptable](#sec-21.4.7)
    - [21.4.8 407 Proxy Authentication Required](#sec-21.4.8)
    - [21.4.9 408 Request Timeout](#sec-21.4.9)
    - [21.4.10 410 Gone](#sec-21.4.10)
    - [21.4.11 413 Request Entity Too Large](#sec-21.4.11)
    - [21.4.12 414 Request-URI Too Long](#sec-21.4.12)
    - [21.4.13 415 Unsupported Media Type](#sec-21.4.13)
    - [21.4.14 416 Unsupported URI Scheme](#sec-21.4.14)
    - [21.4.15 420 Bad Extension](#sec-21.4.15)
    - [21.4.16 421 Extension Required](#sec-21.4.16)
    - [21.4.17 423 Interval Too Brief](#sec-21.4.17)
    - [21.4.18 480 Temporarily Unavailable](#sec-21.4.18)
    - [21.4.19 481 Call/Transaction Does Not Exist](#sec-21.4.19)
    - [21.4.20 482 Loop Detected](#sec-21.4.20)
    - [21.4.21 483 Too Many Hops](#sec-21.4.21)
    - [21.4.22 484 Address Incomplete](#sec-21.4.22)
    - [21.4.23 485 Ambiguous](#sec-21.4.23)
    - [21.4.24 486 Busy Here](#sec-21.4.24)
    - [21.4.25 487 Request Terminated](#sec-21.4.25)
    - [21.4.26 488 Not Acceptable Here](#sec-21.4.26)
    - [21.4.27 491 Request Pending](#sec-21.4.27)
    - [21.4.28 493 Undecipherable](#sec-21.4.28)
  - [21.5 服务器失败 5xx](#sec-21.5)
    - [21.5.1 500 Server Internal Error](#sec-21.5.1)
    - [21.5.2 501 Not Implemented](#sec-21.5.2)
    - [21.5.3 502 Bad Gateway](#sec-21.5.3)
    - [21.5.4 503 Service Unavailable](#sec-21.5.4)
    - [21.5.5 504 Server Time-out](#sec-21.5.5)
    - [21.5.6 505 Version Not Supported](#sec-21.5.6)
    - [21.5.7 513 Message Too Large](#sec-21.5.7)
  - [21.6 全局失败 6xx](#sec-21.6)
    - [21.6.1 600 Busy Everywhere](#sec-21.6.1)
    - [21.6.2 603 Decline](#sec-21.6.2)
    - [21.6.3 604 Does Not Exist Anywhere](#sec-21.6.3)
    - [21.6.4 606 Not Acceptable](#sec-21.6.4)
- [22 HTTP 认证的使用](#sec-22)
  - [22.1 框架](#sec-22.1)
  - [22.2 用户到用户认证](#sec-22.2)
  - [22.3 代理到用户认证](#sec-22.3)
  - [22.4 Digest 认证方案](#sec-22.4)
- [23 S/MIME](#sec-23)
  - [23.1 S/MIME 证书](#sec-23.1)
  - [23.2 S/MIME 密钥交换](#sec-23.2)
  - [23.3 保护 MIME 体](#sec-23.3)
  - [23.4 使用 S/MIME 的 SIP 头部隐私与完整性：SIP 隧道化](#sec-23.4)
    - [23.4.1 SIP 头部的完整性与机密性属性](#sec-23.4.1)
      - [23.4.1.1 完整性](#sec-23.4.1.1)
      - [23.4.1.2 机密性](#sec-23.4.1.2)
    - [23.4.2 隧道化完整性与认证](#sec-23.4.2)
    - [23.4.3 隧道化加密](#sec-23.4.3)
- [24 示例](#sec-24)
  - [24.1 注册](#sec-24.1)
  - [24.2 会话建立](#sec-24.2)
- [25 SIP 协议的扩充 BNF](#sec-25)
  - [25.1 基本规则](#sec-25.1)
  - [26.1 攻击与威胁模型](#sec-26.1)
    - [26.1.1 注册劫持](#sec-26.1.1)
    - [26.1.2 冒充服务器](#sec-26.1.2)
    - [26.1.3 篡改消息体](#sec-26.1.3)
    - [26.1.4 拆除会话](#sec-26.1.4)
    - [26.1.5 拒绝服务与放大](#sec-26.1.5)
  - [26.2 安全机制](#sec-26.2)
    - [26.2.1 传输层与网络层安全](#sec-26.2.1)
    - [26.2.2 SIPS URI 方案](#sec-26.2.2)
    - [26.2.3 HTTP 认证](#sec-26.2.3)
    - [26.2.4 S/MIME](#sec-26.2.4)
  - [26.3 实现安全机制](#sec-26.3)
    - [26.3.1 对 SIP 实现者的要求](#sec-26.3.1)
    - [26.3.2 安全解决方案](#sec-26.3.2)
      - [26.3.2.1 注册](#sec-26.3.2.1)
      - [26.3.2.2 域间请求](#sec-26.3.2.2)
      - [26.3.2.3 对等请求](#sec-26.3.2.3)
      - [26.3.2.4 DoS 防护](#sec-26.3.2.4)
  - [26.4 局限性](#sec-26.4)
    - [26.4.1 HTTP Digest](#sec-26.4.1)
    - [26.4.2 S/MIME](#sec-26.4.2)
    - [26.4.3 TLS](#sec-26.4.3)
    - [26.4.4 SIPS URI](#sec-26.4.4)
  - [26.5 隐私](#sec-26.5)
- [27 IANA 考量](#sec-27)
  - [27.1 选项标签](#sec-27.1)
  - [27.2 警告码（Warn-Codes）](#sec-27.2)
  - [27.3 头字段名](#sec-27.3)
  - [27.4 方法和响应码](#sec-27.4)
  - [27.5 "message/sip" MIME 类型](#sec-27.5)
  - [27.6 新的 Content-Disposition 参数注册](#sec-27.6)
- [28 相对 RFC 2543 的变化](#sec-28)
  - [28.1 主要功能变化](#sec-28.1)
  - [28.2 次要功能变化](#sec-28.2)
- [29 规范性引用](#sec-29)
- [30 参考性引用](#sec-30)
- [定时器取值表](#sec-a-table-of-timer-values)
- [致谢](#sec-acknowledgments)
- [作者地址](#sec-authors-addresses)
- [完整版权声明](#sec-full-copyright-statement)
- [致谢（Acknowledgement）](#sec-acknowledgement)

- [本备忘录的状态](#sec-status-of-this-memo)
- [版权声明](#sec-copyright-notice)
- [摘要](#sec-abstract)
- [目录](#sec-table-of-contents)
- [1 引言](#sec-1)
- [2 SIP 功能概述](#sec-2)
- [3 术语](#sec-3)
- [4 操作概述](#sec-4)
- [5 协议结构](#sec-5)
- [6 定义](#sec-6)
- [7 SIP 消息](#sec-7)
  - [7.1 请求](#sec-7.1)
  - [7.2 响应](#sec-7.2)
  - [7.3 头字段](#sec-7.3)
    - [7.3.1 头字段格式](#sec-7.3.1)
    - [7.3.2 头字段分类](#sec-7.3.2)
    - [7.3.3 紧缩形式](#sec-7.3.3)
  - [7.4 消息体](#sec-7.4)
    - [7.4.1 消息体类型](#sec-7.4.1)
    - [7.4.2 消息体长度](#sec-7.4.2)
  - [7.5 SIP 消息的定界](#sec-7.5)
- [8 通用用户代理行为](#sec-8)
  - [8.1 UAC 行为](#sec-8.1)
    - [8.1.1 生成请求](#sec-8.1.1)
      - [8.1.1.1 Request-URI](#sec-8.1.1.1)
      - [8.1.1.2 To](#sec-8.1.1.2)
      - [8.1.1.3 From](#sec-8.1.1.3)
      - [8.1.1.4 Call-ID](#sec-8.1.1.4)
      - [8.1.1.5 CSeq](#sec-8.1.1.5)
      - [8.1.1.6 Max-Forwards](#sec-8.1.1.6)
      - [8.1.1.7 Via](#sec-8.1.1.7)
      - [8.1.1.8 Contact](#sec-8.1.1.8)
      - [8.1.1.9 Supported 与 Require](#sec-8.1.1.9)
      - [8.1.1.10 其他消息成分](#sec-8.1.1.10)
    - [8.1.2 发送请求](#sec-8.1.2)
    - [8.1.3 处理响应](#sec-8.1.3)
      - [8.1.3.1 事务层错误](#sec-8.1.3.1)
      - [8.1.3.2 无法识别的响应](#sec-8.1.3.2)
      - [8.1.3.3 Via](#sec-8.1.3.3)
      - [8.1.3.4 处理 3xx 响应](#sec-8.1.3.4)
      - [8.1.3.5 处理 4xx 响应](#sec-8.1.3.5)
  - [8.2 UAS 行为](#sec-8.2)
    - [8.2.1 方法检查](#sec-8.2.1)
    - [8.2.2 头字段检查](#sec-8.2.2)
      - [8.2.2.1 To 与 Request-URI](#sec-8.2.2.1)
      - [8.2.2.2 合并请求](#sec-8.2.2.2)
      - [8.2.2.3 Require](#sec-8.2.2.3)
    - [8.2.3 内容处理](#sec-8.2.3)
    - [8.2.4 应用扩展](#sec-8.2.4)
    - [8.2.5 处理请求](#sec-8.2.5)
    - [8.2.6 生成响应](#sec-8.2.6)
      - [8.2.6.1 发送临时响应](#sec-8.2.6.1)
      - [8.2.6.2 头字段与 tag](#sec-8.2.6.2)
    - [8.2.7 无状态 UAS 行为](#sec-8.2.7)
  - [8.3 重定向服务器](#sec-8.3)
- [9 取消请求](#sec-9)
  - [9.1 客户端行为](#sec-9.1)
  - [9.2 服务器行为](#sec-9.2)
- [10 注册](#sec-10)
  - [10.1 概述](#sec-10.1)
  - [10.2 构造 REGISTER 请求](#sec-10.2)
    - [10.2.1 添加绑定](#sec-10.2.1)
      - [10.2.1.1 设置联系地址的过期时间间隔](#sec-10.2.1.1)
      - [10.2.1.2 联系地址之间的优先级](#sec-10.2.1.2)
    - [10.2.2 移除绑定](#sec-10.2.2)
    - [10.2.3 获取绑定](#sec-10.2.3)
    - [10.2.4 刷新绑定](#sec-10.2.4)
    - [10.2.5 设置内部时钟](#sec-10.2.5)
    - [10.2.6 发现注册服务器](#sec-10.2.6)
    - [10.2.7 发送请求](#sec-10.2.7)
    - [10.2.8 错误响应](#sec-10.2.8)
  - [10.3 处理 REGISTER 请求](#sec-10.3)
- [11 查询能力](#sec-11)
  - [11.1 构造 OPTIONS 请求](#sec-11.1)
  - [11.2 处理 OPTIONS 请求](#sec-11.2)
- [12 对话](#sec-12)
  - [12.1 对话的建立](#sec-12.1)
    - [12.1.1 UAS 行为](#sec-12.1.1)
    - [12.1.2 UAC 行为](#sec-12.1.2)
  - [12.2 对话内的请求](#sec-12.2)
    - [12.2.1 UAC 行为](#sec-12.2.1)
      - [12.2.1.1 生成请求](#sec-12.2.1.1)
      - [12.2.1.2 处理响应](#sec-12.2.1.2)
    - [12.2.2 UAS 行为](#sec-12.2.2)
  - [12.3 对话的终止](#sec-12.3)
- [13 会话的发起](#sec-13)
  - [13.1 概述](#sec-13.1)
  - [13.2 UAC 处理](#sec-13.2)
    - [13.2.1 创建初始 INVITE](#sec-13.2.1)
    - [13.2.2 处理 INVITE 响应](#sec-13.2.2)
      - [13.2.2.1 1xx 响应](#sec-13.2.2.1)
      - [13.2.2.2 3xx 响应](#sec-13.2.2.2)
      - [13.2.2.3 4xx、5xx 和 6xx 响应](#sec-13.2.2.3)
      - [13.2.2.4 2xx 响应](#sec-13.2.2.4)
  - [13.3 UAS 处理](#sec-13.3)
    - [13.3.1 对 INVITE 的处理](#sec-13.3.1)
      - [13.3.1.1 进展](#sec-13.3.1.1)
      - [13.3.1.2 INVITE 被重定向](#sec-13.3.1.2)
      - [13.3.1.3 INVITE 被拒绝](#sec-13.3.1.3)
      - [13.3.1.4 INVITE 被接受](#sec-13.3.1.4)
- [14 修改现有会话](#sec-14)
  - [14.1 UAC 行为](#sec-14.1)
  - [14.2 UAS 行为](#sec-14.2)
- [15 终止会话](#sec-15)
  - [15.1 使用 BYE 请求终止会话](#sec-15.1)
    - [15.1.1 UAC 行为](#sec-15.1.1)
    - [15.1.2 UAS 行为](#sec-15.1.2)
- [16 代理行为](#sec-16)
  - [16.1 概述](#sec-16.1)
  - [16.2 有状态代理](#sec-16.2)
  - [16.3 请求校验](#sec-16.3)
  - [16.4 路由信息预处理](#sec-16.4)
  - [16.5 确定请求目标](#sec-16.5)
  - [16.6 请求转发](#sec-16.6)
  - [16.7 响应处理](#sec-16.7)
  - [16.8 处理定时器 C](#sec-16.8)
  - [16.9 处理传输错误](#sec-16.9)
  - [16.10 CANCEL 处理](#sec-16.10)
  - [16.11 无状态代理](#sec-16.11)
  - [16.12 代理路由处理小结](#sec-16.12)
    - [16.12.1 示例](#sec-16.12.1)
      - [16.12.1.1 基本 SIP 梯形](#sec-16.12.1.1)
      - [16.12.1.2 穿越严格路由代理](#sec-16.12.1.2)
      - [16.12.1.3 重写 Record-Route 头字段值](#sec-16.12.1.3)
- [17 事务](#sec-17)
  - [17.1 客户端事务](#sec-17.1)
    - [17.1.1 INVITE 客户端事务](#sec-17.1.1)
      - [17.1.1.1 INVITE 事务概述](#sec-17.1.1.1)
      - [17.1.1.2 形式化描述](#sec-17.1.1.2)
      - [17.1.1.3 ACK 请求的构造](#sec-17.1.1.3)
    - [17.1.2 非 INVITE 客户端事务](#sec-17.1.2)
      - [17.1.2.1 非 INVITE 事务概述](#sec-17.1.2.1)
      - [17.1.2.2 形式化描述](#sec-17.1.2.2)
    - [17.1.3 将响应匹配到客户端事务](#sec-17.1.3)
    - [17.1.4 处理传输错误](#sec-17.1.4)
  - [17.2 服务器事务](#sec-17.2)
    - [17.2.1 INVITE 服务器事务](#sec-17.2.1)
    - [17.2.2 非 INVITE 服务器事务](#sec-17.2.2)
    - [17.2.3 将请求匹配到服务器事务](#sec-17.2.3)
    - [17.2.4 处理传输错误](#sec-17.2.4)
- [18 传输](#sec-18)
  - [18.1 客户端](#sec-18.1)
    - [18.1.1 发送请求](#sec-18.1.1)
    - [18.1.2 接收响应](#sec-18.1.2)
  - [18.2 服务器](#sec-18.2)
    - [18.2.1 接收请求](#sec-18.2.1)
    - [18.2.2 发送响应](#sec-18.2.2)
  - [18.3 框架（Framing）](#sec-18.3)
  - [18.4 错误处理](#sec-18.4)
- [19 通用消息组件](#sec-19)
  - [19.1 SIP 和 SIPS 统一资源指示符](#sec-19.1)
    - [19.1.1 SIP 和 SIPS URI 组件](#sec-19.1.1)
    - [19.1.2 字符转义要求](#sec-19.1.2)
    - [19.1.3 SIP 和 SIPS URI 示例](#sec-19.1.3)
    - [19.1.4 URI 比较](#sec-19.1.4)
    - [19.1.5 从 URI 构造请求](#sec-19.1.5)
    - [19.1.6 SIP URI 与 tel URL 的关系](#sec-19.1.6)
  - [19.2 选项标签（Option Tags）](#sec-19.2)
  - [19.3 标签（Tags）](#sec-19.3)
- [20 头字段](#sec-20)
  - [20.1 Accept](#sec-20.1)
  - [20.2 Accept-Encoding](#sec-20.2)
  - [20.3 Accept-Language](#sec-20.3)
  - [20.4 Alert-Info](#sec-20.4)
  - [20.5 Allow](#sec-20.5)
  - [20.6 Authentication-Info](#sec-20.6)
  - [20.7 Authorization](#sec-20.7)
  - [20.8 Call-ID](#sec-20.8)
  - [20.9 Call-Info](#sec-20.9)
  - [20.10 Contact](#sec-20.10)
  - [20.11 Content-Disposition](#sec-20.11)
  - [20.12 Content-Encoding](#sec-20.12)
  - [20.13 Content-Language](#sec-20.13)
  - [20.14 Content-Length](#sec-20.14)
  - [20.15 Content-Type](#sec-20.15)
  - [20.16 CSeq](#sec-20.16)
  - [20.17 Date](#sec-20.17)
  - [20.18 Error-Info](#sec-20.18)
  - [20.19 Expires](#sec-20.19)
  - [20.20 From](#sec-20.20)
  - [20.21 In-Reply-To](#sec-20.21)
  - [20.22 Max-Forwards](#sec-20.22)
  - [20.23 Min-Expires](#sec-20.23)
  - [20.24 MIME-Version](#sec-20.24)
  - [20.25 Organization](#sec-20.25)
  - [20.26 Priority](#sec-20.26)
  - [20.27 Proxy-Authenticate](#sec-20.27)
  - [20.28 Proxy-Authorization](#sec-20.28)
  - [20.29 Proxy-Require](#sec-20.29)
  - [20.30 Record-Route](#sec-20.30)
  - [20.31 Reply-To](#sec-20.31)
  - [20.32 Require](#sec-20.32)
  - [20.33 Retry-After](#sec-20.33)
  - [20.34 Route](#sec-20.34)
  - [20.35 Server](#sec-20.35)
  - [20.36 Subject](#sec-20.36)
  - [20.37 Supported](#sec-20.37)
  - [20.38 Timestamp](#sec-20.38)
  - [20.39 To](#sec-20.39)
  - [20.40 Unsupported](#sec-20.40)
  - [20.41 User-Agent](#sec-20.41)
  - [20.42 Via](#sec-20.42)
  - [20.43 Warning](#sec-20.43)
  - [20.44 WWW-Authenticate](#sec-20.44)
- [21 响应码](#sec-21)
  - [21.1 临时响应 1xx](#sec-21.1)
    - [21.1.1 100 Trying](#sec-21.1.1)
    - [21.1.2 180 Ringing](#sec-21.1.2)
    - [21.1.3 181 Call Is Being Forwarded](#sec-21.1.3)
    - [21.1.4 182 Queued](#sec-21.1.4)
    - [21.1.5 183 Session Progress](#sec-21.1.5)
  - [21.2 成功 2xx](#sec-21.2)
    - [21.2.1 200 OK](#sec-21.2.1)
  - [21.3 重定向 3xx](#sec-21.3)
    - [21.3.1 300 Multiple Choices](#sec-21.3.1)
    - [21.3.2 301 Moved Permanently](#sec-21.3.2)
    - [21.3.3 302 Moved Temporarily](#sec-21.3.3)
    - [21.3.4 305 Use Proxy](#sec-21.3.4)
    - [21.3.5 380 Alternative Service](#sec-21.3.5)
  - [21.4 请求失败 4xx](#sec-21.4)
    - [21.4.1 400 Bad Request](#sec-21.4.1)
    - [21.4.2 401 Unauthorized](#sec-21.4.2)
    - [21.4.3 402 Payment Required](#sec-21.4.3)
    - [21.4.4 403 Forbidden](#sec-21.4.4)
    - [21.4.5 404 Not Found](#sec-21.4.5)
    - [21.4.6 405 Method Not Allowed](#sec-21.4.6)
    - [21.4.7 406 Not Acceptable](#sec-21.4.7)
    - [21.4.8 407 Proxy Authentication Required](#sec-21.4.8)
    - [21.4.9 408 Request Timeout](#sec-21.4.9)
    - [21.4.10 410 Gone](#sec-21.4.10)
    - [21.4.11 413 Request Entity Too Large](#sec-21.4.11)
    - [21.4.12 414 Request-URI Too Long](#sec-21.4.12)
    - [21.4.13 415 Unsupported Media Type](#sec-21.4.13)
    - [21.4.14 416 Unsupported URI Scheme](#sec-21.4.14)
    - [21.4.15 420 Bad Extension](#sec-21.4.15)
    - [21.4.16 421 Extension Required](#sec-21.4.16)
    - [21.4.17 423 Interval Too Brief](#sec-21.4.17)
    - [21.4.18 480 Temporarily Unavailable](#sec-21.4.18)
    - [21.4.19 481 Call/Transaction Does Not Exist](#sec-21.4.19)
    - [21.4.20 482 Loop Detected](#sec-21.4.20)
    - [21.4.21 483 Too Many Hops](#sec-21.4.21)
    - [21.4.22 484 Address Incomplete](#sec-21.4.22)
    - [21.4.23 485 Ambiguous](#sec-21.4.23)
    - [21.4.24 486 Busy Here](#sec-21.4.24)
    - [21.4.25 487 Request Terminated](#sec-21.4.25)
    - [21.4.26 488 Not Acceptable Here](#sec-21.4.26)
    - [21.4.27 491 Request Pending](#sec-21.4.27)
    - [21.4.28 493 Undecipherable](#sec-21.4.28)
  - [21.5 服务器失败 5xx](#sec-21.5)
    - [21.5.1 500 Server Internal Error](#sec-21.5.1)
    - [21.5.2 501 Not Implemented](#sec-21.5.2)
    - [21.5.3 502 Bad Gateway](#sec-21.5.3)
    - [21.5.4 503 Service Unavailable](#sec-21.5.4)
    - [21.5.5 504 Server Time-out](#sec-21.5.5)
    - [21.5.6 505 Version Not Supported](#sec-21.5.6)
    - [21.5.7 513 Message Too Large](#sec-21.5.7)
  - [21.6 全局失败 6xx](#sec-21.6)
    - [21.6.1 600 Busy Everywhere](#sec-21.6.1)
    - [21.6.2 603 Decline](#sec-21.6.2)
    - [21.6.3 604 Does Not Exist Anywhere](#sec-21.6.3)
    - [21.6.4 606 Not Acceptable](#sec-21.6.4)
- [22 HTTP 认证的使用](#sec-22)
  - [22.1 框架](#sec-22.1)
  - [22.2 用户到用户认证](#sec-22.2)
  - [22.3 代理到用户认证](#sec-22.3)
  - [22.4 Digest 认证方案](#sec-22.4)
- [23 S/MIME](#sec-23)
  - [23.1 S/MIME 证书](#sec-23.1)
  - [23.2 S/MIME 密钥交换](#sec-23.2)
  - [23.3 保护 MIME 体](#sec-23.3)
  - [23.4 使用 S/MIME 的 SIP 头部隐私与完整性：SIP 隧道化](#sec-23.4)
    - [23.4.1 SIP 头部的完整性与机密性属性](#sec-23.4.1)
      - [23.4.1.1 完整性](#sec-23.4.1.1)
      - [23.4.1.2 机密性](#sec-23.4.1.2)
    - [23.4.2 隧道化完整性与认证](#sec-23.4.2)
    - [23.4.3 隧道化加密](#sec-23.4.3)
- [24 示例](#sec-24)
  - [24.1 注册](#sec-24.1)
  - [24.2 会话建立](#sec-24.2)
- [25 SIP 协议的扩充 BNF](#sec-25)
  - [25.1 基本规则](#sec-25.1)
  - [26.1 攻击与威胁模型](#sec-26.1)
    - [26.1.1 注册劫持](#sec-26.1.1)
    - [26.1.2 冒充服务器](#sec-26.1.2)
    - [26.1.3 篡改消息体](#sec-26.1.3)
    - [26.1.4 拆除会话](#sec-26.1.4)
    - [26.1.5 拒绝服务与放大](#sec-26.1.5)
  - [26.2 安全机制](#sec-26.2)
    - [26.2.1 传输层与网络层安全](#sec-26.2.1)
    - [26.2.2 SIPS URI 方案](#sec-26.2.2)
    - [26.2.3 HTTP 认证](#sec-26.2.3)
    - [26.2.4 S/MIME](#sec-26.2.4)
  - [26.3 实现安全机制](#sec-26.3)
    - [26.3.1 对 SIP 实现者的要求](#sec-26.3.1)
    - [26.3.2 安全解决方案](#sec-26.3.2)
      - [26.3.2.1 注册](#sec-26.3.2.1)
      - [26.3.2.2 域间请求](#sec-26.3.2.2)
      - [26.3.2.3 对等请求](#sec-26.3.2.3)
      - [26.3.2.4 DoS 防护](#sec-26.3.2.4)
  - [26.4 局限性](#sec-26.4)
    - [26.4.1 HTTP Digest](#sec-26.4.1)
    - [26.4.2 S/MIME](#sec-26.4.2)
    - [26.4.3 TLS](#sec-26.4.3)
    - [26.4.4 SIPS URI](#sec-26.4.4)
  - [26.5 隐私](#sec-26.5)
- [27 IANA 考量](#sec-27)
  - [27.1 选项标签](#sec-27.1)
  - [27.2 警告码（Warn-Codes）](#sec-27.2)
  - [27.3 头字段名](#sec-27.3)
  - [27.4 方法和响应码](#sec-27.4)
  - [27.5 "message/sip" MIME 类型](#sec-27.5)
  - [27.6 新的 Content-Disposition 参数注册](#sec-27.6)
- [28 相对 RFC 2543 的变化](#sec-28)
  - [28.1 主要功能变化](#sec-28.1)
  - [28.2 次要功能变化](#sec-28.2)
- [29 规范性引用](#sec-29)
- [30 参考性引用](#sec-30)
- [定时器取值表](#sec-a-table-of-timer-values)
- [致谢](#sec-acknowledgments)
- [作者地址](#sec-authors-addresses)
- [完整版权声明](#sec-full-copyright-statement)
- [致谢（Acknowledgement）](#sec-acknowledgement)

- [本备忘录的状态](#sec-status-of-this-memo)
- [版权声明](#sec-copyright-notice)
- [摘要](#sec-abstract)
- [目录](#sec-table-of-contents)
- [1 引言](#sec-1)
- [2 SIP 功能概述](#sec-2)
- [3 术语](#sec-3)
- [4 操作概述](#sec-4)
- [5 协议结构](#sec-5)
- [6 定义](#sec-6)
- [7 SIP 消息](#sec-7)
  - [7.1 请求](#sec-7.1)
  - [7.2 响应](#sec-7.2)
  - [7.3 头字段](#sec-7.3)
    - [7.3.1 头字段格式](#sec-7.3.1)
    - [7.3.2 头字段分类](#sec-7.3.2)
    - [7.3.3 紧缩形式](#sec-7.3.3)
  - [7.4 消息体](#sec-7.4)
    - [7.4.1 消息体类型](#sec-7.4.1)
    - [7.4.2 消息体长度](#sec-7.4.2)
  - [7.5 SIP 消息的定界](#sec-7.5)
- [8 通用用户代理行为](#sec-8)
  - [8.1 UAC 行为](#sec-8.1)
    - [8.1.1 生成请求](#sec-8.1.1)
      - [8.1.1.1 Request-URI](#sec-8.1.1.1)
      - [8.1.1.2 To](#sec-8.1.1.2)
      - [8.1.1.3 From](#sec-8.1.1.3)
      - [8.1.1.4 Call-ID](#sec-8.1.1.4)
      - [8.1.1.5 CSeq](#sec-8.1.1.5)
      - [8.1.1.6 Max-Forwards](#sec-8.1.1.6)
      - [8.1.1.7 Via](#sec-8.1.1.7)
      - [8.1.1.8 Contact](#sec-8.1.1.8)
      - [8.1.1.9 Supported 与 Require](#sec-8.1.1.9)
      - [8.1.1.10 其他消息成分](#sec-8.1.1.10)
    - [8.1.2 发送请求](#sec-8.1.2)
    - [8.1.3 处理响应](#sec-8.1.3)
      - [8.1.3.1 事务层错误](#sec-8.1.3.1)
      - [8.1.3.2 无法识别的响应](#sec-8.1.3.2)
      - [8.1.3.3 Via](#sec-8.1.3.3)
      - [8.1.3.4 处理 3xx 响应](#sec-8.1.3.4)
      - [8.1.3.5 处理 4xx 响应](#sec-8.1.3.5)
  - [8.2 UAS 行为](#sec-8.2)
    - [8.2.1 方法检查](#sec-8.2.1)
    - [8.2.2 头字段检查](#sec-8.2.2)
      - [8.2.2.1 To 与 Request-URI](#sec-8.2.2.1)
      - [8.2.2.2 合并请求](#sec-8.2.2.2)
      - [8.2.2.3 Require](#sec-8.2.2.3)
    - [8.2.3 内容处理](#sec-8.2.3)
    - [8.2.4 应用扩展](#sec-8.2.4)
    - [8.2.5 处理请求](#sec-8.2.5)
    - [8.2.6 生成响应](#sec-8.2.6)
      - [8.2.6.1 发送临时响应](#sec-8.2.6.1)
      - [8.2.6.2 头字段与 tag](#sec-8.2.6.2)
    - [8.2.7 无状态 UAS 行为](#sec-8.2.7)
  - [8.3 重定向服务器](#sec-8.3)
- [9 取消请求](#sec-9)
  - [9.1 客户端行为](#sec-9.1)
  - [9.2 服务器行为](#sec-9.2)
- [10 注册](#sec-10)
  - [10.1 概述](#sec-10.1)
  - [10.2 构造 REGISTER 请求](#sec-10.2)
    - [10.2.1 添加绑定](#sec-10.2.1)
      - [10.2.1.1 设置联系地址的过期时间间隔](#sec-10.2.1.1)
      - [10.2.1.2 联系地址之间的优先级](#sec-10.2.1.2)
    - [10.2.2 移除绑定](#sec-10.2.2)
    - [10.2.3 获取绑定](#sec-10.2.3)
    - [10.2.4 刷新绑定](#sec-10.2.4)
    - [10.2.5 设置内部时钟](#sec-10.2.5)
    - [10.2.6 发现注册服务器](#sec-10.2.6)
    - [10.2.7 发送请求](#sec-10.2.7)
    - [10.2.8 错误响应](#sec-10.2.8)
  - [10.3 处理 REGISTER 请求](#sec-10.3)
- [11 查询能力](#sec-11)
  - [11.1 构造 OPTIONS 请求](#sec-11.1)
  - [11.2 处理 OPTIONS 请求](#sec-11.2)
- [12 对话](#sec-12)
  - [12.1 对话的建立](#sec-12.1)
    - [12.1.1 UAS 行为](#sec-12.1.1)
    - [12.1.2 UAC 行为](#sec-12.1.2)
  - [12.2 对话内的请求](#sec-12.2)
    - [12.2.1 UAC 行为](#sec-12.2.1)
      - [12.2.1.1 生成请求](#sec-12.2.1.1)
      - [12.2.1.2 处理响应](#sec-12.2.1.2)
    - [12.2.2 UAS 行为](#sec-12.2.2)
  - [12.3 对话的终止](#sec-12.3)
- [13 会话的发起](#sec-13)
  - [13.1 概述](#sec-13.1)
  - [13.2 UAC 处理](#sec-13.2)
    - [13.2.1 创建初始 INVITE](#sec-13.2.1)
    - [13.2.2 处理 INVITE 响应](#sec-13.2.2)
      - [13.2.2.1 1xx 响应](#sec-13.2.2.1)
      - [13.2.2.2 3xx 响应](#sec-13.2.2.2)
      - [13.2.2.3 4xx、5xx 和 6xx 响应](#sec-13.2.2.3)
      - [13.2.2.4 2xx 响应](#sec-13.2.2.4)
  - [13.3 UAS 处理](#sec-13.3)
    - [13.3.1 对 INVITE 的处理](#sec-13.3.1)
      - [13.3.1.1 进展](#sec-13.3.1.1)
      - [13.3.1.2 INVITE 被重定向](#sec-13.3.1.2)
      - [13.3.1.3 INVITE 被拒绝](#sec-13.3.1.3)
      - [13.3.1.4 INVITE 被接受](#sec-13.3.1.4)
- [14 修改现有会话](#sec-14)
  - [14.1 UAC 行为](#sec-14.1)
  - [14.2 UAS 行为](#sec-14.2)
- [15 终止会话](#sec-15)
  - [15.1 使用 BYE 请求终止会话](#sec-15.1)
    - [15.1.1 UAC 行为](#sec-15.1.1)
    - [15.1.2 UAS 行为](#sec-15.1.2)
- [16 代理行为](#sec-16)
  - [16.1 概述](#sec-16.1)
  - [16.2 有状态代理](#sec-16.2)
  - [16.3 请求校验](#sec-16.3)
  - [16.4 路由信息预处理](#sec-16.4)
  - [16.5 确定请求目标](#sec-16.5)
  - [16.6 请求转发](#sec-16.6)
  - [16.7 响应处理](#sec-16.7)
  - [16.8 处理定时器 C](#sec-16.8)
  - [16.9 处理传输错误](#sec-16.9)
  - [16.10 CANCEL 处理](#sec-16.10)
  - [16.11 无状态代理](#sec-16.11)
  - [16.12 代理路由处理小结](#sec-16.12)
    - [16.12.1 示例](#sec-16.12.1)
      - [16.12.1.1 基本 SIP 梯形](#sec-16.12.1.1)
      - [16.12.1.2 穿越严格路由代理](#sec-16.12.1.2)
      - [16.12.1.3 重写 Record-Route 头字段值](#sec-16.12.1.3)
- [17 事务](#sec-17)
  - [17.1 客户端事务](#sec-17.1)
    - [17.1.1 INVITE 客户端事务](#sec-17.1.1)
      - [17.1.1.1 INVITE 事务概述](#sec-17.1.1.1)
      - [17.1.1.2 形式化描述](#sec-17.1.1.2)
      - [17.1.1.3 ACK 请求的构造](#sec-17.1.1.3)
    - [17.1.2 非 INVITE 客户端事务](#sec-17.1.2)
      - [17.1.2.1 非 INVITE 事务概述](#sec-17.1.2.1)
      - [17.1.2.2 形式化描述](#sec-17.1.2.2)
    - [17.1.3 将响应匹配到客户端事务](#sec-17.1.3)
    - [17.1.4 处理传输错误](#sec-17.1.4)
  - [17.2 服务器事务](#sec-17.2)
    - [17.2.1 INVITE 服务器事务](#sec-17.2.1)
    - [17.2.2 非 INVITE 服务器事务](#sec-17.2.2)
    - [17.2.3 将请求匹配到服务器事务](#sec-17.2.3)
    - [17.2.4 处理传输错误](#sec-17.2.4)
- [18 传输](#sec-18)
  - [18.1 客户端](#sec-18.1)
    - [18.1.1 发送请求](#sec-18.1.1)
    - [18.1.2 接收响应](#sec-18.1.2)
  - [18.2 服务器](#sec-18.2)
    - [18.2.1 接收请求](#sec-18.2.1)
    - [18.2.2 发送响应](#sec-18.2.2)
  - [18.3 框架（Framing）](#sec-18.3)
  - [18.4 错误处理](#sec-18.4)
- [19 通用消息组件](#sec-19)
  - [19.1 SIP 和 SIPS 统一资源指示符](#sec-19.1)
    - [19.1.1 SIP 和 SIPS URI 组件](#sec-19.1.1)
    - [19.1.2 字符转义要求](#sec-19.1.2)
    - [19.1.3 SIP 和 SIPS URI 示例](#sec-19.1.3)
    - [19.1.4 URI 比较](#sec-19.1.4)
    - [19.1.5 从 URI 构造请求](#sec-19.1.5)
    - [19.1.6 SIP URI 与 tel URL 的关系](#sec-19.1.6)
  - [19.2 选项标签（Option Tags）](#sec-19.2)
  - [19.3 标签（Tags）](#sec-19.3)
- [20 头字段](#sec-20)
  - [20.1 Accept](#sec-20.1)
  - [20.2 Accept-Encoding](#sec-20.2)
  - [20.3 Accept-Language](#sec-20.3)
  - [20.4 Alert-Info](#sec-20.4)
  - [20.5 Allow](#sec-20.5)
  - [20.6 Authentication-Info](#sec-20.6)
  - [20.7 Authorization](#sec-20.7)
  - [20.8 Call-ID](#sec-20.8)
  - [20.9 Call-Info](#sec-20.9)
  - [20.10 Contact](#sec-20.10)
  - [20.11 Content-Disposition](#sec-20.11)
  - [20.12 Content-Encoding](#sec-20.12)
  - [20.13 Content-Language](#sec-20.13)
  - [20.14 Content-Length](#sec-20.14)
  - [20.15 Content-Type](#sec-20.15)
  - [20.16 CSeq](#sec-20.16)
  - [20.17 Date](#sec-20.17)
  - [20.18 Error-Info](#sec-20.18)
  - [20.19 Expires](#sec-20.19)
  - [20.20 From](#sec-20.20)
  - [20.21 In-Reply-To](#sec-20.21)
  - [20.22 Max-Forwards](#sec-20.22)
  - [20.23 Min-Expires](#sec-20.23)
  - [20.24 MIME-Version](#sec-20.24)
  - [20.25 Organization](#sec-20.25)
  - [20.26 Priority](#sec-20.26)
  - [20.27 Proxy-Authenticate](#sec-20.27)
  - [20.28 Proxy-Authorization](#sec-20.28)
  - [20.29 Proxy-Require](#sec-20.29)
  - [20.30 Record-Route](#sec-20.30)
  - [20.31 Reply-To](#sec-20.31)
  - [20.32 Require](#sec-20.32)
  - [20.33 Retry-After](#sec-20.33)
  - [20.34 Route](#sec-20.34)
  - [20.35 Server](#sec-20.35)
  - [20.36 Subject](#sec-20.36)
  - [20.37 Supported](#sec-20.37)
  - [20.38 Timestamp](#sec-20.38)
  - [20.39 To](#sec-20.39)
  - [20.40 Unsupported](#sec-20.40)
  - [20.41 User-Agent](#sec-20.41)
  - [20.42 Via](#sec-20.42)
  - [20.43 Warning](#sec-20.43)
  - [20.44 WWW-Authenticate](#sec-20.44)
- [21 响应码](#sec-21)
  - [21.1 临时响应 1xx](#sec-21.1)
    - [21.1.1 100 Trying](#sec-21.1.1)
    - [21.1.2 180 Ringing](#sec-21.1.2)
    - [21.1.3 181 Call Is Being Forwarded](#sec-21.1.3)
    - [21.1.4 182 Queued](#sec-21.1.4)
    - [21.1.5 183 Session Progress](#sec-21.1.5)
  - [21.2 成功 2xx](#sec-21.2)
    - [21.2.1 200 OK](#sec-21.2.1)
  - [21.3 重定向 3xx](#sec-21.3)
    - [21.3.1 300 Multiple Choices](#sec-21.3.1)
    - [21.3.2 301 Moved Permanently](#sec-21.3.2)
    - [21.3.3 302 Moved Temporarily](#sec-21.3.3)
    - [21.3.4 305 Use Proxy](#sec-21.3.4)
    - [21.3.5 380 Alternative Service](#sec-21.3.5)
  - [21.4 请求失败 4xx](#sec-21.4)
    - [21.4.1 400 Bad Request](#sec-21.4.1)
    - [21.4.2 401 Unauthorized](#sec-21.4.2)
    - [21.4.3 402 Payment Required](#sec-21.4.3)
    - [21.4.4 403 Forbidden](#sec-21.4.4)
    - [21.4.5 404 Not Found](#sec-21.4.5)
    - [21.4.6 405 Method Not Allowed](#sec-21.4.6)
    - [21.4.7 406 Not Acceptable](#sec-21.4.7)
    - [21.4.8 407 Proxy Authentication Required](#sec-21.4.8)
    - [21.4.9 408 Request Timeout](#sec-21.4.9)
    - [21.4.10 410 Gone](#sec-21.4.10)
    - [21.4.11 413 Request Entity Too Large](#sec-21.4.11)
    - [21.4.12 414 Request-URI Too Long](#sec-21.4.12)
    - [21.4.13 415 Unsupported Media Type](#sec-21.4.13)
    - [21.4.14 416 Unsupported URI Scheme](#sec-21.4.14)
    - [21.4.15 420 Bad Extension](#sec-21.4.15)
    - [21.4.16 421 Extension Required](#sec-21.4.16)
    - [21.4.17 423 Interval Too Brief](#sec-21.4.17)
    - [21.4.18 480 Temporarily Unavailable](#sec-21.4.18)
    - [21.4.19 481 Call/Transaction Does Not Exist](#sec-21.4.19)
    - [21.4.20 482 Loop Detected](#sec-21.4.20)
    - [21.4.21 483 Too Many Hops](#sec-21.4.21)
    - [21.4.22 484 Address Incomplete](#sec-21.4.22)
    - [21.4.23 485 Ambiguous](#sec-21.4.23)
    - [21.4.24 486 Busy Here](#sec-21.4.24)
    - [21.4.25 487 Request Terminated](#sec-21.4.25)
    - [21.4.26 488 Not Acceptable Here](#sec-21.4.26)
    - [21.4.27 491 Request Pending](#sec-21.4.27)
    - [21.4.28 493 Undecipherable](#sec-21.4.28)
  - [21.5 服务器失败 5xx](#sec-21.5)
    - [21.5.1 500 Server Internal Error](#sec-21.5.1)
    - [21.5.2 501 Not Implemented](#sec-21.5.2)
    - [21.5.3 502 Bad Gateway](#sec-21.5.3)
    - [21.5.4 503 Service Unavailable](#sec-21.5.4)
    - [21.5.5 504 Server Time-out](#sec-21.5.5)
    - [21.5.6 505 Version Not Supported](#sec-21.5.6)
    - [21.5.7 513 Message Too Large](#sec-21.5.7)
  - [21.6 全局失败 6xx](#sec-21.6)
    - [21.6.1 600 Busy Everywhere](#sec-21.6.1)
    - [21.6.2 603 Decline](#sec-21.6.2)
    - [21.6.3 604 Does Not Exist Anywhere](#sec-21.6.3)
    - [21.6.4 606 Not Acceptable](#sec-21.6.4)
- [22 HTTP 认证的使用](#sec-22)
  - [22.1 框架](#sec-22.1)
  - [22.2 用户到用户认证](#sec-22.2)
  - [22.3 代理到用户认证](#sec-22.3)
  - [22.4 Digest 认证方案](#sec-22.4)
- [23 S/MIME](#sec-23)
  - [23.1 S/MIME 证书](#sec-23.1)
  - [23.2 S/MIME 密钥交换](#sec-23.2)
  - [23.3 保护 MIME 体](#sec-23.3)
  - [23.4 使用 S/MIME 的 SIP 头部隐私与完整性：SIP 隧道化](#sec-23.4)
    - [23.4.1 SIP 头部的完整性与机密性属性](#sec-23.4.1)
      - [23.4.1.1 完整性](#sec-23.4.1.1)
      - [23.4.1.2 机密性](#sec-23.4.1.2)
    - [23.4.2 隧道化完整性与认证](#sec-23.4.2)
    - [23.4.3 隧道化加密](#sec-23.4.3)
- [24 示例](#sec-24)
  - [24.1 注册](#sec-24.1)
  - [24.2 会话建立](#sec-24.2)
- [25 SIP 协议的扩充 BNF](#sec-25)
  - [25.1 基本规则](#sec-25.1)
  - [26.1 攻击与威胁模型](#sec-26.1)
    - [26.1.1 注册劫持](#sec-26.1.1)
    - [26.1.2 冒充服务器](#sec-26.1.2)
    - [26.1.3 篡改消息体](#sec-26.1.3)
    - [26.1.4 拆除会话](#sec-26.1.4)
    - [26.1.5 拒绝服务与放大](#sec-26.1.5)
  - [26.2 安全机制](#sec-26.2)
    - [26.2.1 传输层与网络层安全](#sec-26.2.1)
    - [26.2.2 SIPS URI 方案](#sec-26.2.2)
    - [26.2.3 HTTP 认证](#sec-26.2.3)
    - [26.2.4 S/MIME](#sec-26.2.4)
  - [26.3 实现安全机制](#sec-26.3)
    - [26.3.1 对 SIP 实现者的要求](#sec-26.3.1)
    - [26.3.2 安全解决方案](#sec-26.3.2)
      - [26.3.2.1 注册](#sec-26.3.2.1)
      - [26.3.2.2 域间请求](#sec-26.3.2.2)
      - [26.3.2.3 对等请求](#sec-26.3.2.3)
      - [26.3.2.4 DoS 防护](#sec-26.3.2.4)
  - [26.4 局限性](#sec-26.4)
    - [26.4.1 HTTP Digest](#sec-26.4.1)
    - [26.4.2 S/MIME](#sec-26.4.2)
    - [26.4.3 TLS](#sec-26.4.3)
    - [26.4.4 SIPS URI](#sec-26.4.4)
  - [26.5 隐私](#sec-26.5)
- [27 IANA 考量](#sec-27)
  - [27.1 选项标签](#sec-27.1)
  - [27.2 警告码（Warn-Codes）](#sec-27.2)
  - [27.3 头字段名](#sec-27.3)
  - [27.4 方法和响应码](#sec-27.4)
  - [27.5 "message/sip" MIME 类型](#sec-27.5)
  - [27.6 新的 Content-Disposition 参数注册](#sec-27.6)
- [28 相对 RFC 2543 的变化](#sec-28)
  - [28.1 主要功能变化](#sec-28.1)
  - [28.2 次要功能变化](#sec-28.2)
- [29 规范性引用](#sec-29)
- [30 参考性引用](#sec-30)
- [定时器取值表](#sec-a-table-of-timer-values)
- [致谢](#sec-acknowledgments)
- [作者地址](#sec-authors-addresses)
- [完整版权声明](#sec-full-copyright-statement)
- [致谢（Acknowledgement）](#sec-acknowledgement)

- [本备忘录的状态](#sec-status-of-this-memo)
- [版权声明](#sec-copyright-notice)
- [摘要](#sec-abstract)
- [目录](#sec-table-of-contents)
- [1 引言](#sec-1)
- [2 SIP 功能概述](#sec-2)
- [3 术语](#sec-3)
- [4 操作概述](#sec-4)
- [5 协议结构](#sec-5)
- [6 定义](#sec-6)
- [7 SIP 消息](#sec-7)
  - [7.1 请求](#sec-7.1)
  - [7.2 响应](#sec-7.2)
  - [7.3 头字段](#sec-7.3)
    - [7.3.1 头字段格式](#sec-7.3.1)
    - [7.3.2 头字段分类](#sec-7.3.2)
    - [7.3.3 紧缩形式](#sec-7.3.3)
  - [7.4 消息体](#sec-7.4)
    - [7.4.1 消息体类型](#sec-7.4.1)
    - [7.4.2 消息体长度](#sec-7.4.2)
  - [7.5 SIP 消息的定界](#sec-7.5)
- [8 通用用户代理行为](#sec-8)
  - [8.1 UAC 行为](#sec-8.1)
    - [8.1.1 生成请求](#sec-8.1.1)
      - [8.1.1.1 Request-URI](#sec-8.1.1.1)
      - [8.1.1.2 To](#sec-8.1.1.2)
      - [8.1.1.3 From](#sec-8.1.1.3)
      - [8.1.1.4 Call-ID](#sec-8.1.1.4)
      - [8.1.1.5 CSeq](#sec-8.1.1.5)
      - [8.1.1.6 Max-Forwards](#sec-8.1.1.6)
      - [8.1.1.7 Via](#sec-8.1.1.7)
      - [8.1.1.8 Contact](#sec-8.1.1.8)
      - [8.1.1.9 Supported 与 Require](#sec-8.1.1.9)
      - [8.1.1.10 其他消息成分](#sec-8.1.1.10)
    - [8.1.2 发送请求](#sec-8.1.2)
    - [8.1.3 处理响应](#sec-8.1.3)
      - [8.1.3.1 事务层错误](#sec-8.1.3.1)
      - [8.1.3.2 无法识别的响应](#sec-8.1.3.2)
      - [8.1.3.3 Via](#sec-8.1.3.3)
      - [8.1.3.4 处理 3xx 响应](#sec-8.1.3.4)
      - [8.1.3.5 处理 4xx 响应](#sec-8.1.3.5)
  - [8.2 UAS 行为](#sec-8.2)
    - [8.2.1 方法检查](#sec-8.2.1)
    - [8.2.2 头字段检查](#sec-8.2.2)
      - [8.2.2.1 To 与 Request-URI](#sec-8.2.2.1)
      - [8.2.2.2 合并请求](#sec-8.2.2.2)
      - [8.2.2.3 Require](#sec-8.2.2.3)
    - [8.2.3 内容处理](#sec-8.2.3)
    - [8.2.4 应用扩展](#sec-8.2.4)
    - [8.2.5 处理请求](#sec-8.2.5)
    - [8.2.6 生成响应](#sec-8.2.6)
      - [8.2.6.1 发送临时响应](#sec-8.2.6.1)
      - [8.2.6.2 头字段与 tag](#sec-8.2.6.2)
    - [8.2.7 无状态 UAS 行为](#sec-8.2.7)
  - [8.3 重定向服务器](#sec-8.3)
- [9 取消请求](#sec-9)
  - [9.1 客户端行为](#sec-9.1)
  - [9.2 服务器行为](#sec-9.2)
- [10 注册](#sec-10)
  - [10.1 概述](#sec-10.1)
  - [10.2 构造 REGISTER 请求](#sec-10.2)
    - [10.2.1 添加绑定](#sec-10.2.1)
      - [10.2.1.1 设置联系地址的过期时间间隔](#sec-10.2.1.1)
      - [10.2.1.2 联系地址之间的优先级](#sec-10.2.1.2)
    - [10.2.2 移除绑定](#sec-10.2.2)
    - [10.2.3 获取绑定](#sec-10.2.3)
    - [10.2.4 刷新绑定](#sec-10.2.4)
    - [10.2.5 设置内部时钟](#sec-10.2.5)
    - [10.2.6 发现注册服务器](#sec-10.2.6)
    - [10.2.7 发送请求](#sec-10.2.7)
    - [10.2.8 错误响应](#sec-10.2.8)
  - [10.3 处理 REGISTER 请求](#sec-10.3)
- [11 查询能力](#sec-11)
  - [11.1 构造 OPTIONS 请求](#sec-11.1)
  - [11.2 处理 OPTIONS 请求](#sec-11.2)
- [12 对话](#sec-12)
  - [12.1 对话的建立](#sec-12.1)
    - [12.1.1 UAS 行为](#sec-12.1.1)
    - [12.1.2 UAC 行为](#sec-12.1.2)
  - [12.2 对话内的请求](#sec-12.2)
    - [12.2.1 UAC 行为](#sec-12.2.1)
      - [12.2.1.1 生成请求](#sec-12.2.1.1)
      - [12.2.1.2 处理响应](#sec-12.2.1.2)
    - [12.2.2 UAS 行为](#sec-12.2.2)
  - [12.3 对话的终止](#sec-12.3)
- [13 会话的发起](#sec-13)
  - [13.1 概述](#sec-13.1)
  - [13.2 UAC 处理](#sec-13.2)
    - [13.2.1 创建初始 INVITE](#sec-13.2.1)
    - [13.2.2 处理 INVITE 响应](#sec-13.2.2)
      - [13.2.2.1 1xx 响应](#sec-13.2.2.1)
      - [13.2.2.2 3xx 响应](#sec-13.2.2.2)
      - [13.2.2.3 4xx、5xx 和 6xx 响应](#sec-13.2.2.3)
      - [13.2.2.4 2xx 响应](#sec-13.2.2.4)
  - [13.3 UAS 处理](#sec-13.3)
    - [13.3.1 对 INVITE 的处理](#sec-13.3.1)
      - [13.3.1.1 进展](#sec-13.3.1.1)
      - [13.3.1.2 INVITE 被重定向](#sec-13.3.1.2)
      - [13.3.1.3 INVITE 被拒绝](#sec-13.3.1.3)
      - [13.3.1.4 INVITE 被接受](#sec-13.3.1.4)
- [14 修改现有会话](#sec-14)
  - [14.1 UAC 行为](#sec-14.1)
  - [14.2 UAS 行为](#sec-14.2)
- [15 终止会话](#sec-15)
  - [15.1 使用 BYE 请求终止会话](#sec-15.1)
    - [15.1.1 UAC 行为](#sec-15.1.1)
    - [15.1.2 UAS 行为](#sec-15.1.2)
- [16 代理行为](#sec-16)
  - [16.1 概述](#sec-16.1)
  - [16.2 有状态代理](#sec-16.2)
  - [16.3 请求校验](#sec-16.3)
  - [16.4 路由信息预处理](#sec-16.4)
  - [16.5 确定请求目标](#sec-16.5)
  - [16.6 请求转发](#sec-16.6)
  - [16.7 响应处理](#sec-16.7)
  - [16.8 处理定时器 C](#sec-16.8)
  - [16.9 处理传输错误](#sec-16.9)
  - [16.10 CANCEL 处理](#sec-16.10)
  - [16.11 无状态代理](#sec-16.11)
  - [16.12 代理路由处理小结](#sec-16.12)
    - [16.12.1 示例](#sec-16.12.1)
      - [16.12.1.1 基本 SIP 梯形](#sec-16.12.1.1)
      - [16.12.1.2 穿越严格路由代理](#sec-16.12.1.2)
      - [16.12.1.3 重写 Record-Route 头字段值](#sec-16.12.1.3)
- [17 事务](#sec-17)
  - [17.1 客户端事务](#sec-17.1)
    - [17.1.1 INVITE 客户端事务](#sec-17.1.1)
      - [17.1.1.1 INVITE 事务概述](#sec-17.1.1.1)
      - [17.1.1.2 形式化描述](#sec-17.1.1.2)
      - [17.1.1.3 ACK 请求的构造](#sec-17.1.1.3)
    - [17.1.2 非 INVITE 客户端事务](#sec-17.1.2)
      - [17.1.2.1 非 INVITE 事务概述](#sec-17.1.2.1)
      - [17.1.2.2 形式化描述](#sec-17.1.2.2)
    - [17.1.3 将响应匹配到客户端事务](#sec-17.1.3)
    - [17.1.4 处理传输错误](#sec-17.1.4)
  - [17.2 服务器事务](#sec-17.2)
    - [17.2.1 INVITE 服务器事务](#sec-17.2.1)
    - [17.2.2 非 INVITE 服务器事务](#sec-17.2.2)
    - [17.2.3 将请求匹配到服务器事务](#sec-17.2.3)
    - [17.2.4 处理传输错误](#sec-17.2.4)
- [18 传输](#sec-18)
  - [18.1 客户端](#sec-18.1)
    - [18.1.1 发送请求](#sec-18.1.1)
    - [18.1.2 接收响应](#sec-18.1.2)
  - [18.2 服务器](#sec-18.2)
    - [18.2.1 接收请求](#sec-18.2.1)
    - [18.2.2 发送响应](#sec-18.2.2)
  - [18.3 框架（Framing）](#sec-18.3)
  - [18.4 错误处理](#sec-18.4)
- [19 通用消息组件](#sec-19)
  - [19.1 SIP 和 SIPS 统一资源指示符](#sec-19.1)
    - [19.1.1 SIP 和 SIPS URI 组件](#sec-19.1.1)
    - [19.1.2 字符转义要求](#sec-19.1.2)
    - [19.1.3 SIP 和 SIPS URI 示例](#sec-19.1.3)
    - [19.1.4 URI 比较](#sec-19.1.4)
    - [19.1.5 从 URI 构造请求](#sec-19.1.5)
    - [19.1.6 SIP URI 与 tel URL 的关系](#sec-19.1.6)
  - [19.2 选项标签（Option Tags）](#sec-19.2)
  - [19.3 标签（Tags）](#sec-19.3)
- [20 头字段](#sec-20)
  - [20.1 Accept](#sec-20.1)
  - [20.2 Accept-Encoding](#sec-20.2)
  - [20.3 Accept-Language](#sec-20.3)
  - [20.4 Alert-Info](#sec-20.4)
  - [20.5 Allow](#sec-20.5)
  - [20.6 Authentication-Info](#sec-20.6)
  - [20.7 Authorization](#sec-20.7)
  - [20.8 Call-ID](#sec-20.8)
  - [20.9 Call-Info](#sec-20.9)
  - [20.10 Contact](#sec-20.10)
  - [20.11 Content-Disposition](#sec-20.11)
  - [20.12 Content-Encoding](#sec-20.12)
  - [20.13 Content-Language](#sec-20.13)
  - [20.14 Content-Length](#sec-20.14)
  - [20.15 Content-Type](#sec-20.15)
  - [20.16 CSeq](#sec-20.16)
  - [20.17 Date](#sec-20.17)
  - [20.18 Error-Info](#sec-20.18)
  - [20.19 Expires](#sec-20.19)
  - [20.20 From](#sec-20.20)
  - [20.21 In-Reply-To](#sec-20.21)
  - [20.22 Max-Forwards](#sec-20.22)
  - [20.23 Min-Expires](#sec-20.23)
  - [20.24 MIME-Version](#sec-20.24)
  - [20.25 Organization](#sec-20.25)
  - [20.26 Priority](#sec-20.26)
  - [20.27 Proxy-Authenticate](#sec-20.27)
  - [20.28 Proxy-Authorization](#sec-20.28)
  - [20.29 Proxy-Require](#sec-20.29)
  - [20.30 Record-Route](#sec-20.30)
  - [20.31 Reply-To](#sec-20.31)
  - [20.32 Require](#sec-20.32)
  - [20.33 Retry-After](#sec-20.33)
  - [20.34 Route](#sec-20.34)
  - [20.35 Server](#sec-20.35)
  - [20.36 Subject](#sec-20.36)
  - [20.37 Supported](#sec-20.37)
  - [20.38 Timestamp](#sec-20.38)
  - [20.39 To](#sec-20.39)
  - [20.40 Unsupported](#sec-20.40)
  - [20.41 User-Agent](#sec-20.41)
  - [20.42 Via](#sec-20.42)
  - [20.43 Warning](#sec-20.43)
  - [20.44 WWW-Authenticate](#sec-20.44)
- [21 响应码](#sec-21)
  - [21.1 临时响应 1xx](#sec-21.1)
    - [21.1.1 100 Trying](#sec-21.1.1)
    - [21.1.2 180 Ringing](#sec-21.1.2)
    - [21.1.3 181 Call Is Being Forwarded](#sec-21.1.3)
    - [21.1.4 182 Queued](#sec-21.1.4)
    - [21.1.5 183 Session Progress](#sec-21.1.5)
  - [21.2 成功 2xx](#sec-21.2)
    - [21.2.1 200 OK](#sec-21.2.1)
  - [21.3 重定向 3xx](#sec-21.3)
    - [21.3.1 300 Multiple Choices](#sec-21.3.1)
    - [21.3.2 301 Moved Permanently](#sec-21.3.2)
    - [21.3.3 302 Moved Temporarily](#sec-21.3.3)
    - [21.3.4 305 Use Proxy](#sec-21.3.4)
    - [21.3.5 380 Alternative Service](#sec-21.3.5)
  - [21.4 请求失败 4xx](#sec-21.4)
    - [21.4.1 400 Bad Request](#sec-21.4.1)
    - [21.4.2 401 Unauthorized](#sec-21.4.2)
    - [21.4.3 402 Payment Required](#sec-21.4.3)
    - [21.4.4 403 Forbidden](#sec-21.4.4)
    - [21.4.5 404 Not Found](#sec-21.4.5)
    - [21.4.6 405 Method Not Allowed](#sec-21.4.6)
    - [21.4.7 406 Not Acceptable](#sec-21.4.7)
    - [21.4.8 407 Proxy Authentication Required](#sec-21.4.8)
    - [21.4.9 408 Request Timeout](#sec-21.4.9)
    - [21.4.10 410 Gone](#sec-21.4.10)
    - [21.4.11 413 Request Entity Too Large](#sec-21.4.11)
    - [21.4.12 414 Request-URI Too Long](#sec-21.4.12)
    - [21.4.13 415 Unsupported Media Type](#sec-21.4.13)
    - [21.4.14 416 Unsupported URI Scheme](#sec-21.4.14)
    - [21.4.15 420 Bad Extension](#sec-21.4.15)
    - [21.4.16 421 Extension Required](#sec-21.4.16)
    - [21.4.17 423 Interval Too Brief](#sec-21.4.17)
    - [21.4.18 480 Temporarily Unavailable](#sec-21.4.18)
    - [21.4.19 481 Call/Transaction Does Not Exist](#sec-21.4.19)
    - [21.4.20 482 Loop Detected](#sec-21.4.20)
    - [21.4.21 483 Too Many Hops](#sec-21.4.21)
    - [21.4.22 484 Address Incomplete](#sec-21.4.22)
    - [21.4.23 485 Ambiguous](#sec-21.4.23)
    - [21.4.24 486 Busy Here](#sec-21.4.24)
    - [21.4.25 487 Request Terminated](#sec-21.4.25)
    - [21.4.26 488 Not Acceptable Here](#sec-21.4.26)
    - [21.4.27 491 Request Pending](#sec-21.4.27)
    - [21.4.28 493 Undecipherable](#sec-21.4.28)
  - [21.5 服务器失败 5xx](#sec-21.5)
    - [21.5.1 500 Server Internal Error](#sec-21.5.1)
    - [21.5.2 501 Not Implemented](#sec-21.5.2)
    - [21.5.3 502 Bad Gateway](#sec-21.5.3)
    - [21.5.4 503 Service Unavailable](#sec-21.5.4)
    - [21.5.5 504 Server Time-out](#sec-21.5.5)
    - [21.5.6 505 Version Not Supported](#sec-21.5.6)
    - [21.5.7 513 Message Too Large](#sec-21.5.7)
  - [21.6 全局失败 6xx](#sec-21.6)
    - [21.6.1 600 Busy Everywhere](#sec-21.6.1)
    - [21.6.2 603 Decline](#sec-21.6.2)
    - [21.6.3 604 Does Not Exist Anywhere](#sec-21.6.3)
    - [21.6.4 606 Not Acceptable](#sec-21.6.4)
- [22 HTTP 认证的使用](#sec-22)
  - [22.1 框架](#sec-22.1)
  - [22.2 用户到用户认证](#sec-22.2)
  - [22.3 代理到用户认证](#sec-22.3)
  - [22.4 Digest 认证方案](#sec-22.4)
- [23 S/MIME](#sec-23)
  - [23.1 S/MIME 证书](#sec-23.1)
  - [23.2 S/MIME 密钥交换](#sec-23.2)
  - [23.3 保护 MIME 体](#sec-23.3)
  - [23.4 使用 S/MIME 的 SIP 头部隐私与完整性：SIP 隧道化](#sec-23.4)
    - [23.4.1 SIP 头部的完整性与机密性属性](#sec-23.4.1)
      - [23.4.1.1 完整性](#sec-23.4.1.1)
      - [23.4.1.2 机密性](#sec-23.4.1.2)
    - [23.4.2 隧道化完整性与认证](#sec-23.4.2)
    - [23.4.3 隧道化加密](#sec-23.4.3)
- [24 示例](#sec-24)
  - [24.1 注册](#sec-24.1)
  - [24.2 会话建立](#sec-24.2)
- [25 SIP 协议的扩充 BNF](#sec-25)
  - [25.1 基本规则](#sec-25.1)
  - [26.1 攻击与威胁模型](#sec-26.1)
    - [26.1.1 注册劫持](#sec-26.1.1)
    - [26.1.2 冒充服务器](#sec-26.1.2)
    - [26.1.3 篡改消息体](#sec-26.1.3)
    - [26.1.4 拆除会话](#sec-26.1.4)
    - [26.1.5 拒绝服务与放大](#sec-26.1.5)
  - [26.2 安全机制](#sec-26.2)
    - [26.2.1 传输层与网络层安全](#sec-26.2.1)
    - [26.2.2 SIPS URI 方案](#sec-26.2.2)
    - [26.2.3 HTTP 认证](#sec-26.2.3)
    - [26.2.4 S/MIME](#sec-26.2.4)
  - [26.3 实现安全机制](#sec-26.3)
    - [26.3.1 对 SIP 实现者的要求](#sec-26.3.1)
    - [26.3.2 安全解决方案](#sec-26.3.2)
      - [26.3.2.1 注册](#sec-26.3.2.1)
      - [26.3.2.2 域间请求](#sec-26.3.2.2)
      - [26.3.2.3 对等请求](#sec-26.3.2.3)
      - [26.3.2.4 DoS 防护](#sec-26.3.2.4)
  - [26.4 局限性](#sec-26.4)
    - [26.4.1 HTTP Digest](#sec-26.4.1)
    - [26.4.2 S/MIME](#sec-26.4.2)
    - [26.4.3 TLS](#sec-26.4.3)
    - [26.4.4 SIPS URI](#sec-26.4.4)
  - [26.5 隐私](#sec-26.5)
- [27 IANA 考量](#sec-27)
  - [27.1 选项标签](#sec-27.1)
  - [27.2 警告码（Warn-Codes）](#sec-27.2)
  - [27.3 头字段名](#sec-27.3)
  - [27.4 方法和响应码](#sec-27.4)
  - [27.5 "message/sip" MIME 类型](#sec-27.5)
  - [27.6 新的 Content-Disposition 参数注册](#sec-27.6)
- [28 相对 RFC 2543 的变化](#sec-28)
  - [28.1 主要功能变化](#sec-28.1)
  - [28.2 次要功能变化](#sec-28.2)
- [29 规范性引用](#sec-29)
- [30 参考性引用](#sec-30)
- [定时器取值表](#sec-a-table-of-timer-values)
- [致谢](#sec-acknowledgments)
- [作者地址](#sec-authors-addresses)
- [完整版权声明](#sec-full-copyright-statement)
- [致谢（Acknowledgement）](#sec-acknowledgement)

- [本备忘录的状态](#sec-status-of-this-memo)
- [版权声明](#sec-copyright-notice)
- [摘要](#sec-abstract)
- [目录](#sec-table-of-contents)
- [1 引言](#sec-1)
- [2 SIP 功能概述](#sec-2)
- [3 术语](#sec-3)
- [4 操作概述](#sec-4)
- [5 协议结构](#sec-5)
- [6 定义](#sec-6)
- [7 SIP 消息](#sec-7)
  - [7.1 请求](#sec-7.1)
  - [7.2 响应](#sec-7.2)
  - [7.3 头字段](#sec-7.3)
    - [7.3.1 头字段格式](#sec-7.3.1)
    - [7.3.2 头字段分类](#sec-7.3.2)
    - [7.3.3 紧缩形式](#sec-7.3.3)
  - [7.4 消息体](#sec-7.4)
    - [7.4.1 消息体类型](#sec-7.4.1)
    - [7.4.2 消息体长度](#sec-7.4.2)
  - [7.5 SIP 消息的定界](#sec-7.5)
- [8 通用用户代理行为](#sec-8)
  - [8.1 UAC 行为](#sec-8.1)
    - [8.1.1 生成请求](#sec-8.1.1)
      - [8.1.1.1 Request-URI](#sec-8.1.1.1)
      - [8.1.1.2 To](#sec-8.1.1.2)
      - [8.1.1.3 From](#sec-8.1.1.3)
      - [8.1.1.4 Call-ID](#sec-8.1.1.4)
      - [8.1.1.5 CSeq](#sec-8.1.1.5)
      - [8.1.1.6 Max-Forwards](#sec-8.1.1.6)
      - [8.1.1.7 Via](#sec-8.1.1.7)
      - [8.1.1.8 Contact](#sec-8.1.1.8)
      - [8.1.1.9 Supported 与 Require](#sec-8.1.1.9)
      - [8.1.1.10 其他消息成分](#sec-8.1.1.10)
    - [8.1.2 发送请求](#sec-8.1.2)
    - [8.1.3 处理响应](#sec-8.1.3)
      - [8.1.3.1 事务层错误](#sec-8.1.3.1)
      - [8.1.3.2 无法识别的响应](#sec-8.1.3.2)
      - [8.1.3.3 Via](#sec-8.1.3.3)
      - [8.1.3.4 处理 3xx 响应](#sec-8.1.3.4)
      - [8.1.3.5 处理 4xx 响应](#sec-8.1.3.5)
  - [8.2 UAS 行为](#sec-8.2)
    - [8.2.1 方法检查](#sec-8.2.1)
    - [8.2.2 头字段检查](#sec-8.2.2)
      - [8.2.2.1 To 与 Request-URI](#sec-8.2.2.1)
      - [8.2.2.2 合并请求](#sec-8.2.2.2)
      - [8.2.2.3 Require](#sec-8.2.2.3)
    - [8.2.3 内容处理](#sec-8.2.3)
    - [8.2.4 应用扩展](#sec-8.2.4)
    - [8.2.5 处理请求](#sec-8.2.5)
    - [8.2.6 生成响应](#sec-8.2.6)
      - [8.2.6.1 发送临时响应](#sec-8.2.6.1)
      - [8.2.6.2 头字段与 tag](#sec-8.2.6.2)
    - [8.2.7 无状态 UAS 行为](#sec-8.2.7)
  - [8.3 重定向服务器](#sec-8.3)
- [9 取消请求](#sec-9)
  - [9.1 客户端行为](#sec-9.1)
  - [9.2 服务器行为](#sec-9.2)
- [10 注册](#sec-10)
  - [10.1 概述](#sec-10.1)
  - [10.2 构造 REGISTER 请求](#sec-10.2)
    - [10.2.1 添加绑定](#sec-10.2.1)
      - [10.2.1.1 设置联系地址的过期时间间隔](#sec-10.2.1.1)
      - [10.2.1.2 联系地址之间的优先级](#sec-10.2.1.2)
    - [10.2.2 移除绑定](#sec-10.2.2)
    - [10.2.3 获取绑定](#sec-10.2.3)
    - [10.2.4 刷新绑定](#sec-10.2.4)
    - [10.2.5 设置内部时钟](#sec-10.2.5)
    - [10.2.6 发现注册服务器](#sec-10.2.6)
    - [10.2.7 发送请求](#sec-10.2.7)
    - [10.2.8 错误响应](#sec-10.2.8)
  - [10.3 处理 REGISTER 请求](#sec-10.3)
- [11 查询能力](#sec-11)
  - [11.1 构造 OPTIONS 请求](#sec-11.1)
  - [11.2 处理 OPTIONS 请求](#sec-11.2)
- [12 对话](#sec-12)
  - [12.1 对话的建立](#sec-12.1)
    - [12.1.1 UAS 行为](#sec-12.1.1)
    - [12.1.2 UAC 行为](#sec-12.1.2)
  - [12.2 对话内的请求](#sec-12.2)
    - [12.2.1 UAC 行为](#sec-12.2.1)
      - [12.2.1.1 生成请求](#sec-12.2.1.1)
      - [12.2.1.2 处理响应](#sec-12.2.1.2)
    - [12.2.2 UAS 行为](#sec-12.2.2)
  - [12.3 对话的终止](#sec-12.3)
- [13 会话的发起](#sec-13)
  - [13.1 概述](#sec-13.1)
  - [13.2 UAC 处理](#sec-13.2)
    - [13.2.1 创建初始 INVITE](#sec-13.2.1)
    - [13.2.2 处理 INVITE 响应](#sec-13.2.2)
      - [13.2.2.1 1xx 响应](#sec-13.2.2.1)
      - [13.2.2.2 3xx 响应](#sec-13.2.2.2)
      - [13.2.2.3 4xx、5xx 和 6xx 响应](#sec-13.2.2.3)
      - [13.2.2.4 2xx 响应](#sec-13.2.2.4)
  - [13.3 UAS 处理](#sec-13.3)
    - [13.3.1 对 INVITE 的处理](#sec-13.3.1)
      - [13.3.1.1 进展](#sec-13.3.1.1)
      - [13.3.1.2 INVITE 被重定向](#sec-13.3.1.2)
      - [13.3.1.3 INVITE 被拒绝](#sec-13.3.1.3)
      - [13.3.1.4 INVITE 被接受](#sec-13.3.1.4)
- [14 修改现有会话](#sec-14)
  - [14.1 UAC 行为](#sec-14.1)
  - [14.2 UAS 行为](#sec-14.2)
- [15 终止会话](#sec-15)
  - [15.1 使用 BYE 请求终止会话](#sec-15.1)
    - [15.1.1 UAC 行为](#sec-15.1.1)
    - [15.1.2 UAS 行为](#sec-15.1.2)
- [16 代理行为](#sec-16)
  - [16.1 概述](#sec-16.1)
  - [16.2 有状态代理](#sec-16.2)
  - [16.3 请求校验](#sec-16.3)
  - [16.4 路由信息预处理](#sec-16.4)
  - [16.5 确定请求目标](#sec-16.5)
  - [16.6 请求转发](#sec-16.6)
  - [16.7 响应处理](#sec-16.7)
  - [16.8 处理定时器 C](#sec-16.8)
  - [16.9 处理传输错误](#sec-16.9)
  - [16.10 CANCEL 处理](#sec-16.10)
  - [16.11 无状态代理](#sec-16.11)
  - [16.12 代理路由处理小结](#sec-16.12)
    - [16.12.1 示例](#sec-16.12.1)
      - [16.12.1.1 基本 SIP 梯形](#sec-16.12.1.1)
      - [16.12.1.2 穿越严格路由代理](#sec-16.12.1.2)
      - [16.12.1.3 重写 Record-Route 头字段值](#sec-16.12.1.3)
- [17 事务](#sec-17)
  - [17.1 客户端事务](#sec-17.1)
    - [17.1.1 INVITE 客户端事务](#sec-17.1.1)
      - [17.1.1.1 INVITE 事务概述](#sec-17.1.1.1)
      - [17.1.1.2 形式化描述](#sec-17.1.1.2)
      - [17.1.1.3 ACK 请求的构造](#sec-17.1.1.3)
    - [17.1.2 非 INVITE 客户端事务](#sec-17.1.2)
      - [17.1.2.1 非 INVITE 事务概述](#sec-17.1.2.1)
      - [17.1.2.2 形式化描述](#sec-17.1.2.2)
    - [17.1.3 将响应匹配到客户端事务](#sec-17.1.3)
    - [17.1.4 处理传输错误](#sec-17.1.4)
  - [17.2 服务器事务](#sec-17.2)
    - [17.2.1 INVITE 服务器事务](#sec-17.2.1)
    - [17.2.2 非 INVITE 服务器事务](#sec-17.2.2)
    - [17.2.3 将请求匹配到服务器事务](#sec-17.2.3)
    - [17.2.4 处理传输错误](#sec-17.2.4)
- [18 传输](#sec-18)
  - [18.1 客户端](#sec-18.1)
    - [18.1.1 发送请求](#sec-18.1.1)
    - [18.1.2 接收响应](#sec-18.1.2)
  - [18.2 服务器](#sec-18.2)
    - [18.2.1 接收请求](#sec-18.2.1)
    - [18.2.2 发送响应](#sec-18.2.2)
  - [18.3 框架（Framing）](#sec-18.3)
  - [18.4 错误处理](#sec-18.4)
- [19 通用消息组件](#sec-19)
  - [19.1 SIP 和 SIPS 统一资源指示符](#sec-19.1)
    - [19.1.1 SIP 和 SIPS URI 组件](#sec-19.1.1)
    - [19.1.2 字符转义要求](#sec-19.1.2)
    - [19.1.3 SIP 和 SIPS URI 示例](#sec-19.1.3)
    - [19.1.4 URI 比较](#sec-19.1.4)
    - [19.1.5 从 URI 构造请求](#sec-19.1.5)
    - [19.1.6 SIP URI 与 tel URL 的关系](#sec-19.1.6)
  - [19.2 选项标签（Option Tags）](#sec-19.2)
  - [19.3 标签（Tags）](#sec-19.3)
- [20 头字段](#sec-20)
  - [20.1 Accept](#sec-20.1)
  - [20.2 Accept-Encoding](#sec-20.2)
  - [20.3 Accept-Language](#sec-20.3)
  - [20.4 Alert-Info](#sec-20.4)
  - [20.5 Allow](#sec-20.5)
  - [20.6 Authentication-Info](#sec-20.6)
  - [20.7 Authorization](#sec-20.7)
  - [20.8 Call-ID](#sec-20.8)
  - [20.9 Call-Info](#sec-20.9)
  - [20.10 Contact](#sec-20.10)
  - [20.11 Content-Disposition](#sec-20.11)
  - [20.12 Content-Encoding](#sec-20.12)
  - [20.13 Content-Language](#sec-20.13)
  - [20.14 Content-Length](#sec-20.14)
  - [20.15 Content-Type](#sec-20.15)
  - [20.16 CSeq](#sec-20.16)
  - [20.17 Date](#sec-20.17)
  - [20.18 Error-Info](#sec-20.18)
  - [20.19 Expires](#sec-20.19)
  - [20.20 From](#sec-20.20)
  - [20.21 In-Reply-To](#sec-20.21)
  - [20.22 Max-Forwards](#sec-20.22)
  - [20.23 Min-Expires](#sec-20.23)
  - [20.24 MIME-Version](#sec-20.24)
  - [20.25 Organization](#sec-20.25)
  - [20.26 Priority](#sec-20.26)
  - [20.27 Proxy-Authenticate](#sec-20.27)
  - [20.28 Proxy-Authorization](#sec-20.28)
  - [20.29 Proxy-Require](#sec-20.29)
  - [20.30 Record-Route](#sec-20.30)
  - [20.31 Reply-To](#sec-20.31)
  - [20.32 Require](#sec-20.32)
  - [20.33 Retry-After](#sec-20.33)
  - [20.34 Route](#sec-20.34)
  - [20.35 Server](#sec-20.35)
  - [20.36 Subject](#sec-20.36)
  - [20.37 Supported](#sec-20.37)
  - [20.38 Timestamp](#sec-20.38)
  - [20.39 To](#sec-20.39)
  - [20.40 Unsupported](#sec-20.40)
  - [20.41 User-Agent](#sec-20.41)
  - [20.42 Via](#sec-20.42)
  - [20.43 Warning](#sec-20.43)
  - [20.44 WWW-Authenticate](#sec-20.44)
- [21 响应码](#sec-21)
  - [21.1 临时响应 1xx](#sec-21.1)
    - [21.1.1 100 Trying](#sec-21.1.1)
    - [21.1.2 180 Ringing](#sec-21.1.2)
    - [21.1.3 181 Call Is Being Forwarded](#sec-21.1.3)
    - [21.1.4 182 Queued](#sec-21.1.4)
    - [21.1.5 183 Session Progress](#sec-21.1.5)
  - [21.2 成功 2xx](#sec-21.2)
    - [21.2.1 200 OK](#sec-21.2.1)
  - [21.3 重定向 3xx](#sec-21.3)
    - [21.3.1 300 Multiple Choices](#sec-21.3.1)
    - [21.3.2 301 Moved Permanently](#sec-21.3.2)
    - [21.3.3 302 Moved Temporarily](#sec-21.3.3)
    - [21.3.4 305 Use Proxy](#sec-21.3.4)
    - [21.3.5 380 Alternative Service](#sec-21.3.5)
  - [21.4 请求失败 4xx](#sec-21.4)
    - [21.4.1 400 Bad Request](#sec-21.4.1)
    - [21.4.2 401 Unauthorized](#sec-21.4.2)
    - [21.4.3 402 Payment Required](#sec-21.4.3)
    - [21.4.4 403 Forbidden](#sec-21.4.4)
    - [21.4.5 404 Not Found](#sec-21.4.5)
    - [21.4.6 405 Method Not Allowed](#sec-21.4.6)
    - [21.4.7 406 Not Acceptable](#sec-21.4.7)
    - [21.4.8 407 Proxy Authentication Required](#sec-21.4.8)
    - [21.4.9 408 Request Timeout](#sec-21.4.9)
    - [21.4.10 410 Gone](#sec-21.4.10)
    - [21.4.11 413 Request Entity Too Large](#sec-21.4.11)
    - [21.4.12 414 Request-URI Too Long](#sec-21.4.12)
    - [21.4.13 415 Unsupported Media Type](#sec-21.4.13)
    - [21.4.14 416 Unsupported URI Scheme](#sec-21.4.14)
    - [21.4.15 420 Bad Extension](#sec-21.4.15)
    - [21.4.16 421 Extension Required](#sec-21.4.16)
    - [21.4.17 423 Interval Too Brief](#sec-21.4.17)
    - [21.4.18 480 Temporarily Unavailable](#sec-21.4.18)
    - [21.4.19 481 Call/Transaction Does Not Exist](#sec-21.4.19)
    - [21.4.20 482 Loop Detected](#sec-21.4.20)
    - [21.4.21 483 Too Many Hops](#sec-21.4.21)
    - [21.4.22 484 Address Incomplete](#sec-21.4.22)
    - [21.4.23 485 Ambiguous](#sec-21.4.23)
    - [21.4.24 486 Busy Here](#sec-21.4.24)
    - [21.4.25 487 Request Terminated](#sec-21.4.25)
    - [21.4.26 488 Not Acceptable Here](#sec-21.4.26)
    - [21.4.27 491 Request Pending](#sec-21.4.27)
    - [21.4.28 493 Undecipherable](#sec-21.4.28)
  - [21.5 服务器失败 5xx](#sec-21.5)
    - [21.5.1 500 Server Internal Error](#sec-21.5.1)
    - [21.5.2 501 Not Implemented](#sec-21.5.2)
    - [21.5.3 502 Bad Gateway](#sec-21.5.3)
    - [21.5.4 503 Service Unavailable](#sec-21.5.4)
    - [21.5.5 504 Server Time-out](#sec-21.5.5)
    - [21.5.6 505 Version Not Supported](#sec-21.5.6)
    - [21.5.7 513 Message Too Large](#sec-21.5.7)
  - [21.6 全局失败 6xx](#sec-21.6)
    - [21.6.1 600 Busy Everywhere](#sec-21.6.1)
    - [21.6.2 603 Decline](#sec-21.6.2)
    - [21.6.3 604 Does Not Exist Anywhere](#sec-21.6.3)
    - [21.6.4 606 Not Acceptable](#sec-21.6.4)
- [22 HTTP 认证的使用](#sec-22)
  - [22.1 框架](#sec-22.1)
  - [22.2 用户到用户认证](#sec-22.2)
  - [22.3 代理到用户认证](#sec-22.3)
  - [22.4 Digest 认证方案](#sec-22.4)
- [23 S/MIME](#sec-23)
  - [23.1 S/MIME 证书](#sec-23.1)
  - [23.2 S/MIME 密钥交换](#sec-23.2)
  - [23.3 保护 MIME 体](#sec-23.3)
  - [23.4 使用 S/MIME 的 SIP 头部隐私与完整性：SIP 隧道化](#sec-23.4)
    - [23.4.1 SIP 头部的完整性与机密性属性](#sec-23.4.1)
      - [23.4.1.1 完整性](#sec-23.4.1.1)
      - [23.4.1.2 机密性](#sec-23.4.1.2)
    - [23.4.2 隧道化完整性与认证](#sec-23.4.2)
    - [23.4.3 隧道化加密](#sec-23.4.3)
- [24 示例](#sec-24)
  - [24.1 注册](#sec-24.1)
  - [24.2 会话建立](#sec-24.2)
- [25 SIP 协议的扩充 BNF](#sec-25)
  - [25.1 基本规则](#sec-25.1)
  - [26.1 攻击与威胁模型](#sec-26.1)
    - [26.1.1 注册劫持](#sec-26.1.1)
    - [26.1.2 冒充服务器](#sec-26.1.2)
    - [26.1.3 篡改消息体](#sec-26.1.3)
    - [26.1.4 拆除会话](#sec-26.1.4)
    - [26.1.5 拒绝服务与放大](#sec-26.1.5)
  - [26.2 安全机制](#sec-26.2)
    - [26.2.1 传输层与网络层安全](#sec-26.2.1)
    - [26.2.2 SIPS URI 方案](#sec-26.2.2)
    - [26.2.3 HTTP 认证](#sec-26.2.3)
    - [26.2.4 S/MIME](#sec-26.2.4)
  - [26.3 实现安全机制](#sec-26.3)
    - [26.3.1 对 SIP 实现者的要求](#sec-26.3.1)
    - [26.3.2 安全解决方案](#sec-26.3.2)
      - [26.3.2.1 注册](#sec-26.3.2.1)
      - [26.3.2.2 域间请求](#sec-26.3.2.2)
      - [26.3.2.3 对等请求](#sec-26.3.2.3)
      - [26.3.2.4 DoS 防护](#sec-26.3.2.4)
  - [26.4 局限性](#sec-26.4)
    - [26.4.1 HTTP Digest](#sec-26.4.1)
    - [26.4.2 S/MIME](#sec-26.4.2)
    - [26.4.3 TLS](#sec-26.4.3)
    - [26.4.4 SIPS URI](#sec-26.4.4)
  - [26.5 隐私](#sec-26.5)
- [27 IANA 考量](#sec-27)
  - [27.1 选项标签](#sec-27.1)
  - [27.2 警告码（Warn-Codes）](#sec-27.2)
  - [27.3 头字段名](#sec-27.3)
  - [27.4 方法和响应码](#sec-27.4)
  - [27.5 "message/sip" MIME 类型](#sec-27.5)
  - [27.6 新的 Content-Disposition 参数注册](#sec-27.6)
- [28 相对 RFC 2543 的变化](#sec-28)
  - [28.1 主要功能变化](#sec-28.1)
  - [28.2 次要功能变化](#sec-28.2)
- [29 规范性引用](#sec-29)
- [30 参考性引用](#sec-30)
- [定时器取值表](#sec-a-table-of-timer-values)
- [致谢](#sec-acknowledgments)
- [作者地址](#sec-authors-addresses)
- [完整版权声明](#sec-full-copyright-statement)
- [致谢（Acknowledgement）](#sec-acknowledgement)

- [本备忘录的状态](#sec-status-of-this-memo)
- [版权声明](#sec-copyright-notice)
- [摘要](#sec-abstract)
- [目录](#sec-table-of-contents)
- [1 引言](#sec-1)
- [2 SIP 功能概述](#sec-2)
- [3 术语](#sec-3)
- [4 操作概述](#sec-4)
- [5 协议结构](#sec-5)
- [6 定义](#sec-6)
- [7 SIP 消息](#sec-7)
  - [7.1 请求](#sec-7.1)
  - [7.2 响应](#sec-7.2)
  - [7.3 头字段](#sec-7.3)
    - [7.3.1 头字段格式](#sec-7.3.1)
    - [7.3.2 头字段分类](#sec-7.3.2)
    - [7.3.3 紧缩形式](#sec-7.3.3)
  - [7.4 消息体](#sec-7.4)
    - [7.4.1 消息体类型](#sec-7.4.1)
    - [7.4.2 消息体长度](#sec-7.4.2)
  - [7.5 SIP 消息的定界](#sec-7.5)
- [8 通用用户代理行为](#sec-8)
  - [8.1 UAC 行为](#sec-8.1)
    - [8.1.1 生成请求](#sec-8.1.1)
      - [8.1.1.1 Request-URI](#sec-8.1.1.1)
      - [8.1.1.2 To](#sec-8.1.1.2)
      - [8.1.1.3 From](#sec-8.1.1.3)
      - [8.1.1.4 Call-ID](#sec-8.1.1.4)
      - [8.1.1.5 CSeq](#sec-8.1.1.5)
      - [8.1.1.6 Max-Forwards](#sec-8.1.1.6)
      - [8.1.1.7 Via](#sec-8.1.1.7)
      - [8.1.1.8 Contact](#sec-8.1.1.8)
      - [8.1.1.9 Supported 与 Require](#sec-8.1.1.9)
      - [8.1.1.10 其他消息成分](#sec-8.1.1.10)
    - [8.1.2 发送请求](#sec-8.1.2)
    - [8.1.3 处理响应](#sec-8.1.3)
      - [8.1.3.1 事务层错误](#sec-8.1.3.1)
      - [8.1.3.2 无法识别的响应](#sec-8.1.3.2)
      - [8.1.3.3 Via](#sec-8.1.3.3)
      - [8.1.3.4 处理 3xx 响应](#sec-8.1.3.4)
      - [8.1.3.5 处理 4xx 响应](#sec-8.1.3.5)
  - [8.2 UAS 行为](#sec-8.2)
    - [8.2.1 方法检查](#sec-8.2.1)
    - [8.2.2 头字段检查](#sec-8.2.2)
      - [8.2.2.1 To 与 Request-URI](#sec-8.2.2.1)
      - [8.2.2.2 合并请求](#sec-8.2.2.2)
      - [8.2.2.3 Require](#sec-8.2.2.3)
    - [8.2.3 内容处理](#sec-8.2.3)
    - [8.2.4 应用扩展](#sec-8.2.4)
    - [8.2.5 处理请求](#sec-8.2.5)
    - [8.2.6 生成响应](#sec-8.2.6)
      - [8.2.6.1 发送临时响应](#sec-8.2.6.1)
      - [8.2.6.2 头字段与 tag](#sec-8.2.6.2)
    - [8.2.7 无状态 UAS 行为](#sec-8.2.7)
  - [8.3 重定向服务器](#sec-8.3)
- [9 取消请求](#sec-9)
  - [9.1 客户端行为](#sec-9.1)
  - [9.2 服务器行为](#sec-9.2)
- [10 注册](#sec-10)
  - [10.1 概述](#sec-10.1)
  - [10.2 构造 REGISTER 请求](#sec-10.2)
    - [10.2.1 添加绑定](#sec-10.2.1)
      - [10.2.1.1 设置联系地址的过期时间间隔](#sec-10.2.1.1)
      - [10.2.1.2 联系地址之间的优先级](#sec-10.2.1.2)
    - [10.2.2 移除绑定](#sec-10.2.2)
    - [10.2.3 获取绑定](#sec-10.2.3)
    - [10.2.4 刷新绑定](#sec-10.2.4)
    - [10.2.5 设置内部时钟](#sec-10.2.5)
    - [10.2.6 发现注册服务器](#sec-10.2.6)
    - [10.2.7 发送请求](#sec-10.2.7)
    - [10.2.8 错误响应](#sec-10.2.8)
  - [10.3 处理 REGISTER 请求](#sec-10.3)
- [11 查询能力](#sec-11)
  - [11.1 构造 OPTIONS 请求](#sec-11.1)
  - [11.2 处理 OPTIONS 请求](#sec-11.2)
- [12 对话](#sec-12)
  - [12.1 对话的建立](#sec-12.1)
    - [12.1.1 UAS 行为](#sec-12.1.1)
    - [12.1.2 UAC 行为](#sec-12.1.2)
  - [12.2 对话内的请求](#sec-12.2)
    - [12.2.1 UAC 行为](#sec-12.2.1)
      - [12.2.1.1 生成请求](#sec-12.2.1.1)
      - [12.2.1.2 处理响应](#sec-12.2.1.2)
    - [12.2.2 UAS 行为](#sec-12.2.2)
  - [12.3 对话的终止](#sec-12.3)
- [13 会话的发起](#sec-13)
  - [13.1 概述](#sec-13.1)
  - [13.2 UAC 处理](#sec-13.2)
    - [13.2.1 创建初始 INVITE](#sec-13.2.1)
    - [13.2.2 处理 INVITE 响应](#sec-13.2.2)
      - [13.2.2.1 1xx 响应](#sec-13.2.2.1)
      - [13.2.2.2 3xx 响应](#sec-13.2.2.2)
      - [13.2.2.3 4xx、5xx 和 6xx 响应](#sec-13.2.2.3)
      - [13.2.2.4 2xx 响应](#sec-13.2.2.4)
  - [13.3 UAS 处理](#sec-13.3)
    - [13.3.1 对 INVITE 的处理](#sec-13.3.1)
      - [13.3.1.1 进展](#sec-13.3.1.1)
      - [13.3.1.2 INVITE 被重定向](#sec-13.3.1.2)
      - [13.3.1.3 INVITE 被拒绝](#sec-13.3.1.3)
      - [13.3.1.4 INVITE 被接受](#sec-13.3.1.4)
- [14 修改现有会话](#sec-14)
  - [14.1 UAC 行为](#sec-14.1)
  - [14.2 UAS 行为](#sec-14.2)
- [15 终止会话](#sec-15)
  - [15.1 使用 BYE 请求终止会话](#sec-15.1)
    - [15.1.1 UAC 行为](#sec-15.1.1)
    - [15.1.2 UAS 行为](#sec-15.1.2)
- [16 代理行为](#sec-16)
  - [16.1 概述](#sec-16.1)
  - [16.2 有状态代理](#sec-16.2)
  - [16.3 请求校验](#sec-16.3)
  - [16.4 路由信息预处理](#sec-16.4)
  - [16.5 确定请求目标](#sec-16.5)
  - [16.6 请求转发](#sec-16.6)
  - [16.7 响应处理](#sec-16.7)
  - [16.8 处理定时器 C](#sec-16.8)
  - [16.9 处理传输错误](#sec-16.9)
  - [16.10 CANCEL 处理](#sec-16.10)
  - [16.11 无状态代理](#sec-16.11)
  - [16.12 代理路由处理小结](#sec-16.12)
    - [16.12.1 示例](#sec-16.12.1)
      - [16.12.1.1 基本 SIP 梯形](#sec-16.12.1.1)
      - [16.12.1.2 穿越严格路由代理](#sec-16.12.1.2)
      - [16.12.1.3 重写 Record-Route 头字段值](#sec-16.12.1.3)
- [17 事务](#sec-17)
  - [17.1 客户端事务](#sec-17.1)
    - [17.1.1 INVITE 客户端事务](#sec-17.1.1)
      - [17.1.1.1 INVITE 事务概述](#sec-17.1.1.1)
      - [17.1.1.2 形式化描述](#sec-17.1.1.2)
      - [17.1.1.3 ACK 请求的构造](#sec-17.1.1.3)
    - [17.1.2 非 INVITE 客户端事务](#sec-17.1.2)
      - [17.1.2.1 非 INVITE 事务概述](#sec-17.1.2.1)
      - [17.1.2.2 形式化描述](#sec-17.1.2.2)
    - [17.1.3 将响应匹配到客户端事务](#sec-17.1.3)
    - [17.1.4 处理传输错误](#sec-17.1.4)
  - [17.2 服务器事务](#sec-17.2)
    - [17.2.1 INVITE 服务器事务](#sec-17.2.1)
    - [17.2.2 非 INVITE 服务器事务](#sec-17.2.2)
    - [17.2.3 将请求匹配到服务器事务](#sec-17.2.3)
    - [17.2.4 处理传输错误](#sec-17.2.4)
- [18 传输](#sec-18)
  - [18.1 客户端](#sec-18.1)
    - [18.1.1 发送请求](#sec-18.1.1)
    - [18.1.2 接收响应](#sec-18.1.2)
  - [18.2 服务器](#sec-18.2)
    - [18.2.1 接收请求](#sec-18.2.1)
    - [18.2.2 发送响应](#sec-18.2.2)
  - [18.3 框架（Framing）](#sec-18.3)
  - [18.4 错误处理](#sec-18.4)
- [19 通用消息组件](#sec-19)
  - [19.1 SIP 和 SIPS 统一资源指示符](#sec-19.1)
    - [19.1.1 SIP 和 SIPS URI 组件](#sec-19.1.1)
    - [19.1.2 字符转义要求](#sec-19.1.2)
    - [19.1.3 SIP 和 SIPS URI 示例](#sec-19.1.3)
    - [19.1.4 URI 比较](#sec-19.1.4)
    - [19.1.5 从 URI 构造请求](#sec-19.1.5)
    - [19.1.6 SIP URI 与 tel URL 的关系](#sec-19.1.6)
  - [19.2 选项标签（Option Tags）](#sec-19.2)
  - [19.3 标签（Tags）](#sec-19.3)
- [20 头字段](#sec-20)
  - [20.1 Accept](#sec-20.1)
  - [20.2 Accept-Encoding](#sec-20.2)
  - [20.3 Accept-Language](#sec-20.3)
  - [20.4 Alert-Info](#sec-20.4)
  - [20.5 Allow](#sec-20.5)
  - [20.6 Authentication-Info](#sec-20.6)
  - [20.7 Authorization](#sec-20.7)
  - [20.8 Call-ID](#sec-20.8)
  - [20.9 Call-Info](#sec-20.9)
  - [20.10 Contact](#sec-20.10)
  - [20.11 Content-Disposition](#sec-20.11)
  - [20.12 Content-Encoding](#sec-20.12)
  - [20.13 Content-Language](#sec-20.13)
  - [20.14 Content-Length](#sec-20.14)
  - [20.15 Content-Type](#sec-20.15)
  - [20.16 CSeq](#sec-20.16)
  - [20.17 Date](#sec-20.17)
  - [20.18 Error-Info](#sec-20.18)
  - [20.19 Expires](#sec-20.19)
  - [20.20 From](#sec-20.20)
  - [20.21 In-Reply-To](#sec-20.21)
  - [20.22 Max-Forwards](#sec-20.22)
  - [20.23 Min-Expires](#sec-20.23)
  - [20.24 MIME-Version](#sec-20.24)
  - [20.25 Organization](#sec-20.25)
  - [20.26 Priority](#sec-20.26)
  - [20.27 Proxy-Authenticate](#sec-20.27)
  - [20.28 Proxy-Authorization](#sec-20.28)
  - [20.29 Proxy-Require](#sec-20.29)
  - [20.30 Record-Route](#sec-20.30)
  - [20.31 Reply-To](#sec-20.31)
  - [20.32 Require](#sec-20.32)
  - [20.33 Retry-After](#sec-20.33)
  - [20.34 Route](#sec-20.34)
  - [20.35 Server](#sec-20.35)
  - [20.36 Subject](#sec-20.36)
  - [20.37 Supported](#sec-20.37)
  - [20.38 Timestamp](#sec-20.38)
  - [20.39 To](#sec-20.39)
  - [20.40 Unsupported](#sec-20.40)
  - [20.41 User-Agent](#sec-20.41)
  - [20.42 Via](#sec-20.42)
  - [20.43 Warning](#sec-20.43)
  - [20.44 WWW-Authenticate](#sec-20.44)
- [21 响应码](#sec-21)
  - [21.1 临时响应 1xx](#sec-21.1)
    - [21.1.1 100 Trying](#sec-21.1.1)
    - [21.1.2 180 Ringing](#sec-21.1.2)
    - [21.1.3 181 Call Is Being Forwarded](#sec-21.1.3)
    - [21.1.4 182 Queued](#sec-21.1.4)
    - [21.1.5 183 Session Progress](#sec-21.1.5)
  - [21.2 成功 2xx](#sec-21.2)
    - [21.2.1 200 OK](#sec-21.2.1)
  - [21.3 重定向 3xx](#sec-21.3)
    - [21.3.1 300 Multiple Choices](#sec-21.3.1)
    - [21.3.2 301 Moved Permanently](#sec-21.3.2)
    - [21.3.3 302 Moved Temporarily](#sec-21.3.3)
    - [21.3.4 305 Use Proxy](#sec-21.3.4)
    - [21.3.5 380 Alternative Service](#sec-21.3.5)
  - [21.4 请求失败 4xx](#sec-21.4)
    - [21.4.1 400 Bad Request](#sec-21.4.1)
    - [21.4.2 401 Unauthorized](#sec-21.4.2)
    - [21.4.3 402 Payment Required](#sec-21.4.3)
    - [21.4.4 403 Forbidden](#sec-21.4.4)
    - [21.4.5 404 Not Found](#sec-21.4.5)
    - [21.4.6 405 Method Not Allowed](#sec-21.4.6)
    - [21.4.7 406 Not Acceptable](#sec-21.4.7)
    - [21.4.8 407 Proxy Authentication Required](#sec-21.4.8)
    - [21.4.9 408 Request Timeout](#sec-21.4.9)
    - [21.4.10 410 Gone](#sec-21.4.10)
    - [21.4.11 413 Request Entity Too Large](#sec-21.4.11)
    - [21.4.12 414 Request-URI Too Long](#sec-21.4.12)
    - [21.4.13 415 Unsupported Media Type](#sec-21.4.13)
    - [21.4.14 416 Unsupported URI Scheme](#sec-21.4.14)
    - [21.4.15 420 Bad Extension](#sec-21.4.15)
    - [21.4.16 421 Extension Required](#sec-21.4.16)
    - [21.4.17 423 Interval Too Brief](#sec-21.4.17)
    - [21.4.18 480 Temporarily Unavailable](#sec-21.4.18)
    - [21.4.19 481 Call/Transaction Does Not Exist](#sec-21.4.19)
    - [21.4.20 482 Loop Detected](#sec-21.4.20)
    - [21.4.21 483 Too Many Hops](#sec-21.4.21)
    - [21.4.22 484 Address Incomplete](#sec-21.4.22)
    - [21.4.23 485 Ambiguous](#sec-21.4.23)
    - [21.4.24 486 Busy Here](#sec-21.4.24)
    - [21.4.25 487 Request Terminated](#sec-21.4.25)
    - [21.4.26 488 Not Acceptable Here](#sec-21.4.26)
    - [21.4.27 491 Request Pending](#sec-21.4.27)
    - [21.4.28 493 Undecipherable](#sec-21.4.28)
  - [21.5 服务器失败 5xx](#sec-21.5)
    - [21.5.1 500 Server Internal Error](#sec-21.5.1)
    - [21.5.2 501 Not Implemented](#sec-21.5.2)
    - [21.5.3 502 Bad Gateway](#sec-21.5.3)
    - [21.5.4 503 Service Unavailable](#sec-21.5.4)
    - [21.5.5 504 Server Time-out](#sec-21.5.5)
    - [21.5.6 505 Version Not Supported](#sec-21.5.6)
    - [21.5.7 513 Message Too Large](#sec-21.5.7)
  - [21.6 全局失败 6xx](#sec-21.6)
    - [21.6.1 600 Busy Everywhere](#sec-21.6.1)
    - [21.6.2 603 Decline](#sec-21.6.2)
    - [21.6.3 604 Does Not Exist Anywhere](#sec-21.6.3)
    - [21.6.4 606 Not Acceptable](#sec-21.6.4)
- [22 HTTP 认证的使用](#sec-22)
  - [22.1 框架](#sec-22.1)
  - [22.2 用户到用户认证](#sec-22.2)
  - [22.3 代理到用户认证](#sec-22.3)
  - [22.4 Digest 认证方案](#sec-22.4)
- [23 S/MIME](#sec-23)
  - [23.1 S/MIME 证书](#sec-23.1)
  - [23.2 S/MIME 密钥交换](#sec-23.2)
  - [23.3 保护 MIME 体](#sec-23.3)
  - [23.4 使用 S/MIME 的 SIP 头部隐私与完整性：SIP 隧道化](#sec-23.4)
    - [23.4.1 SIP 头部的完整性与机密性属性](#sec-23.4.1)
      - [23.4.1.1 完整性](#sec-23.4.1.1)
      - [23.4.1.2 机密性](#sec-23.4.1.2)
    - [23.4.2 隧道化完整性与认证](#sec-23.4.2)
    - [23.4.3 隧道化加密](#sec-23.4.3)
- [24 示例](#sec-24)
  - [24.1 注册](#sec-24.1)
  - [24.2 会话建立](#sec-24.2)
- [25 SIP 协议的扩充 BNF](#sec-25)
  - [25.1 基本规则](#sec-25.1)
  - [26.1 攻击与威胁模型](#sec-26.1)
    - [26.1.1 注册劫持](#sec-26.1.1)
    - [26.1.2 冒充服务器](#sec-26.1.2)
    - [26.1.3 篡改消息体](#sec-26.1.3)
    - [26.1.4 拆除会话](#sec-26.1.4)
    - [26.1.5 拒绝服务与放大](#sec-26.1.5)
  - [26.2 安全机制](#sec-26.2)
    - [26.2.1 传输层与网络层安全](#sec-26.2.1)
    - [26.2.2 SIPS URI 方案](#sec-26.2.2)
    - [26.2.3 HTTP 认证](#sec-26.2.3)
    - [26.2.4 S/MIME](#sec-26.2.4)
  - [26.3 实现安全机制](#sec-26.3)
    - [26.3.1 对 SIP 实现者的要求](#sec-26.3.1)
    - [26.3.2 安全解决方案](#sec-26.3.2)
      - [26.3.2.1 注册](#sec-26.3.2.1)
      - [26.3.2.2 域间请求](#sec-26.3.2.2)
      - [26.3.2.3 对等请求](#sec-26.3.2.3)
      - [26.3.2.4 DoS 防护](#sec-26.3.2.4)
  - [26.4 局限性](#sec-26.4)
    - [26.4.1 HTTP Digest](#sec-26.4.1)
    - [26.4.2 S/MIME](#sec-26.4.2)
    - [26.4.3 TLS](#sec-26.4.3)
    - [26.4.4 SIPS URI](#sec-26.4.4)
  - [26.5 隐私](#sec-26.5)
- [27 IANA 考量](#sec-27)
  - [27.1 选项标签](#sec-27.1)
  - [27.2 警告码（Warn-Codes）](#sec-27.2)
  - [27.3 头字段名](#sec-27.3)
  - [27.4 方法和响应码](#sec-27.4)
  - [27.5 "message/sip" MIME 类型](#sec-27.5)
  - [27.6 新的 Content-Disposition 参数注册](#sec-27.6)
- [28 相对 RFC 2543 的变化](#sec-28)
  - [28.1 主要功能变化](#sec-28.1)
  - [28.2 次要功能变化](#sec-28.2)
- [29 规范性引用](#sec-29)
- [30 参考性引用](#sec-30)
- [定时器取值表](#sec-a-table-of-timer-values)
- [致谢](#sec-acknowledgments)
- [作者地址](#sec-authors-addresses)
- [完整版权声明](#sec-full-copyright-statement)
- [致谢（Acknowledgement）](#sec-acknowledgement)

<a id="sec-1"></a>

## 1 引言

Internet 上有许多应用需要创建和管理会话，这里的会话是指一组参与者之间以数据交换形式进行的交互。这类应用的实现因参与者的行为方式而变得复杂：用户可能在多个端点之间移动，可能有多个可寻址的名字，还可能通过多种不同的媒体进行通信，有时甚至是同时使用多种媒体。业界已经编写了大量协议来承载各种形式的实时多媒体会话数据，例如语音、视频或文本消息。会话初始协议（SIP）与这些协议协同工作，它使 Internet 端点（称为用户代理）能够相互发现，并就它们希望共享的会话特征达成一致。为了定位潜在的会话参与者以及完成其他功能，SIP 支持建立由网络主机（称为代理服务器）构成的基础设施，用户代理可以向这些主机发送注册、会话邀请以及其他请求。SIP 是一种灵活、通用的工具，用于创建、修改和终止会话；它独立于底层的传输协议，也不依赖于所建立会话的类型。

<a id="sec-2"></a>

## 2 SIP 功能概述

SIP 是一种应用层控制协议，能够建立、修改和终止多媒体会话（会议），例如 Internet 电话呼叫。SIP 还可以邀请参与者加入已经存在的会话，例如多播会议。媒体可以添加到现有会话中，也可以从现有会话中移除。SIP 透明地支持名字映射与重定向服务，从而支持个人移动性 [27]——无论用户处于网络的什么位置，都可以保持一个对外可见的标识。

SIP 支持建立与终止多媒体通信的五个方面：

用户定位（User location）：确定用于通信的终端系统；

用户可用性（User availability）：确定被叫方是否愿意参与通信；

用户能力（User capabilities）：确定所使用的媒体及媒体参数；

会话建立（Session setup）：“振铃”，在主叫方与被叫方之间建立会话参数；

会话管理（Session management）：包括会话的转移与终止、修改会话参数以及调用服务。

SIP 并不是一个垂直集成的通信系统。SIP 更像是一个组件，可以与其他 IETF 协议一起使用，构建完整的多媒体体系结构。这些体系结构通常会包含诸如实时传输协议（RTP，RFC 1889 [28]）用于传输实时数据并提供 QoS 反馈、实时流协议（RTSP，RFC 2326 [29]）用于控制流媒体的交付、媒体网关控制协议（MEGACO，RFC 3015 [30]）用于控制通往公共交换电话网（PSTN）的网关，以及会话描述协议（SDP，RFC 2327 [1]）用于描述多媒体会话。因此，SIP 应与其他协议配合使用，以便向用户提供完整的服务。不过，SIP 的基本功能与运行并不依赖于上述任何一个协议。

SIP 不提供服务。相反，SIP 提供一些原语（primitive），可用于实现不同的服务。例如，SIP 能够定位用户并把一个不透明的对象投递到他的当前位置。如果把这个原语用于投递用 SDP 编写的会话描述，端点就可以就可用的会话参数达成一致。如果同一个原语既用于投递会话描述，又用于投递主叫方的照片，那么就可以轻松实现“主叫号码显示”服务。如上例所示，单个原语通常可用于提供多种不同的服务。

SIP 不提供会议控制服务（如发言权控制或投票），也不规定会议应如何管理。SIP 可用于发起一个使用其他会议控制协议的会话。由于 SIP 消息及其所建立的会话可以穿越完全不同的网络，SIP 无法也不提供任何形式的网络资源预留能力。

所提供的服务本身的性质使安全性尤为重要。为此，SIP 提供了一套安全服务，包括拒绝服务防护、认证（用户到用户以及代理到用户）、完整性保护，以及加密与隐私服务。

SIP 可同时用于 IPv4 和 IPv6。

<a id="sec-3"></a>

## 3 术语

本文档中的关键词 "MUST"、"MUST NOT"、"REQUIRED"、"SHALL"、"SHALL NOT"、"SHOULD"、"SHOULD NOT"、"RECOMMENDED"、"NOT RECOMMENDED"、"MAY" 与 "OPTIONAL" 应按 BCP 14、RFC 2119 [2] 所述加以解释，用以指明符合本规范的 SIP 实现所必须满足的要求等级。

<a id="sec-4"></a>

## 4 操作概述

本节通过简单的示例介绍 SIP 的基本操作。本节属于教程性质，不包含任何规范性陈述。

第一个示例展示 SIP 的基本功能：定位端点、表达通信意愿、协商会话参数以建立会话，以及会话建立后的拆除。

图 1 展示了两个用户 Alice 与 Bob 之间 SIP 消息交换的典型示例。（每条消息都用字母 "F" 加数字标注，供正文引用。）在本例中，Alice 使用她 PC 上的 SIP 应用程序（称为软电话）通过 Internet 呼叫 Bob 的 SIP 电话。图中还显示了两个 SIP 代理服务器，它们代表 Alice 和 Bob 协助完成会话建立。这种典型布置常被称为“SIP 梯形”（SIP trapezoid），如图 1 中点线所构成的几何形状所示。

Alice 使用 Bob 的 SIP 标识来“呼叫”Bob，这是一种称为 SIP URI 的统一资源标识符（URI）。SIP URI 在第 19.1 节定义。它的形式与电子邮件地址相似，通常包含用户名和主机名。在本例中是 sip:bob@biloxi.com，其中 biloxi.com 是 Bob 的 SIP 服务提供方所在的域。Alice 的 SIP URI 是 sip:alice@atlanta.com。Alice 可能是键入了 Bob 的 URI，也可能是点击了某个超链接或地址簿中的条目。SIP 还提供一种安全 URI，称为 SIPS URI，例如 sips:bob@biloxi.com。发往 SIPS URI 的呼叫保证使用安全的加密传输（即 TLS）把主叫方的所有 SIP 消息传送到被叫方所在的域；从那里再以依赖被叫方所在域策略的安全机制把请求安全地发送给被叫方。

SIP 基于类似 HTTP 的请求/响应事务模型。每个事务由一个请求（调用服务器上的某个特定方法或功能）和至少一个响应构成。在本例中，事务始于 Alice 的软电话向 Bob 的 SIP URI 发送 INVITE 请求。INVITE 是 SIP 方法的一个例子，它规定请求方（Alice）希望服务器（Bob）采取的动作。INVITE 请求包含若干头字段。头字段是带有名字的属性，提供关于消息的附加信息。INVITE 中出现的头字段包括呼叫的唯一标识、目的地址、Alice 的地址，以及关于 Alice 希望与 Bob 建立的会话类型的信息。该 INVITE（图 1 中的消息 F1）可能如下所示：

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
```

图 1：带 SIP 梯形的 SIP 会话建立示例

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

（Alice 的 SDP 未给出）

该文本编码消息的第一行是方法名（INVITE），随后各行是一组头字段。本示例只包含最低限度的必需集合。下面简要说明这些头字段：

Via 包含 Alice 期望接收该请求响应的地址（pc33.atlanta.com）。它还包含一个标识该事务的 branch 参数。

To 包含显示名（Bob）以及该请求最初所指向的 SIP 或 SIPS URI（sip:bob@biloxi.com）。显示名在 RFC 2822 [3] 中描述。

From 同样包含显示名（Alice）以及表明请求发起方的 SIP 或 SIPS URI（sip:alice@atlanta.com）。该头字段还有一个 tag 参数，其中含有一段随机字符串（1928301774），由软电话添加到 URI 中，用于识别目的。

Call-ID 包含本次呼叫的全局唯一标识，由一段随机字符串与软电话的主机名或 IP 地址组合而成。To 的 tag、From 的 tag 以及 Call-ID 的组合完整地定义 Alice 与 Bob 之间的对等 SIP 关系，称为对话（dialog）。

CSeq（Command Sequence，命令序列）包含一个整数和一个方法名。对话内每新增一个请求，CSeq 序号就递增一次，它是一种传统的序列号。

Contact 包含一个 SIP 或 SIPS URI，它表示可直接联系到 Alice 的路由，通常由位于全限定域名（FQDN）下的用户名构成。虽然首选 FQDN，但许多终端系统并没有注册域名，因此也允许使用 IP 地址。Via 头字段告诉其他元素把响应发往何处，而 Contact 头字段告诉其他元素把后续请求发往何处。

Max-Forwards 用于限制请求在到达其目的地途中可以经过的跳数。它由一个整数构成，每经过一跳减一。

Content-Type 包含对消息体的描述（示例中未给出消息体）。

Content-Length 包含对消息体字节数的计数（八位组计数）。

SIP 头字段的完整集合在第 20 节中定义。

会话的细节，例如媒体类型、编解码器或采样率，并不用 SIP 描述。SIP 消息的消息体中携带的是用某种其他协议格式编码的会话描述。会话描述协议（SDP，RFC 2327 [1]）就是其中一种格式。这条 SDP 消息（示例中未给出）由 SIP 消息携带，其方式类似于电子邮件携带文档附件，或 HTTP 消息携带网页。

由于软电话并不知道 Bob 的位置，也不知道 biloxi.com 域中的 SIP 服务器，软电话把 INVITE 发送给为 Alice 所在的域 atlanta.com 服务的 SIP 服务器。atlanta.com SIP 服务器的地址可以预先配置在 Alice 的软电话中，也可以通过 DHCP 等方式发现。

atlanta.com SIP 服务器是一类称为代理服务器的 SIP 服务器。代理服务器接收 SIP 请求，并代表请求方将其转发出去。在本例中，该代理服务器收到 INVITE 请求，并向 Alice 的软电话回送一个 100 (Trying) 响应。100 (Trying) 响应表示 INVITE 已被接收，且该代理正在代表 Alice 把 INVITE 路由到目的地。SIP 的响应使用三位数字代码加描述性短语。该响应中的 To、From、Call-ID、CSeq 以及 Via 中的 branch 参数与 INVITE 相同，这样 Alice 的软电话就能把这个响应与已发出的 INVITE 关联起来。atlanta.com 代理服务器定位 biloxi.com 的代理服务器，其方式是（可能）执行一种特定类型的 DNS（域名服务）查询，找出为 biloxi.com 域服务的 SIP 服务器，具体过程见 [4]。由此它获得 biloxi.com 代理服务器的 IP 地址，并把 INVITE 请求转发（即代理）到那里。在转发请求之前，atlanta.com 代理服务器会追加一个 Via 头字段值，其中包含它自己的地址（INVITE 的第一个 Via 中已经有 Alice 的地址）。biloxi.com 代理服务器收到 INVITE 后，向 atlanta.com 代理服务器回送 100 (Trying) 响应，表示已收到 INVITE 且正在处理该请求。该代理服务器查询一个通常称为位置服务的数据库，其中保存着 Bob 当前的 IP 地址。（下一节将说明这个数据库如何被填充。）biloxi.com 代理服务器再向 INVITE 中添加一个带自身地址的 Via 头字段值，并将其代理给 Bob 的 SIP 电话。

Bob 的 SIP 电话收到 INVITE 后，提醒 Bob 有来自 Alice 的来电，以便 Bob 决定是否接听，也就是说，Bob 的电话振铃。Bob 的 SIP 电话用 180 (Ringing) 响应来表明这一点，该响应沿两个代理按反方向路由回去。每个代理都用 Via 头字段来确定把响应发往何处，并把最上面的自身地址移除。因此，尽管最初路由 INVITE 需要 DNS 和位置服务查询，180 (Ringing) 响应却可以在不做查询、也不需要代理维护状态的情况下返回给主叫方。这还带来一个有利的性质：凡是看到 INVITE 的代理，也会看到对该 INVITE 的所有响应。

当 Alice 的软电话收到 180 (Ringing) 响应后，它把这一信息告知 Alice，方式可以是播放回铃音，也可以是在 Alice 的屏幕上显示一条消息。

在本例中，Bob 决定接听来电。当他拿起听筒时，他的 SIP 电话发送 200 (OK) 响应，表示呼叫已被应答。该 200 (OK) 含有一个消息体，其中是 Bob 愿意与 Alice 建立的会话类型的 SDP 媒体描述。于是，SDP 消息进行了一次两阶段的交换：Alice 发送一条给 Bob，Bob 又回送一条给 Alice。这种两阶段交换提供了基本的协商能力，它基于 SDP 交换的简单 offer/answer（提供/应答）模型。如果 Bob 不想接听，或正在另一个呼叫中，就会发送一个错误响应而不是 200 (OK)，其结果是不会建立任何媒体会话。SIP 响应码的完整列表见第 21 节。Bob 发出的 200 (OK)（图 1 中的消息 F9）可能如下所示：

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

（Bob 的 SDP 未给出）

响应的第一行包含响应码（200）和原因短语（OK）。其余各行是头字段。Via、To、From、Call-ID 和 CSeq 头字段都是从 INVITE 请求中复制的。（共有三个 Via 头字段值——一个由 Alice 的 SIP 电话添加，一个由 atlanta.com 代理添加，一个由 biloxi.com 代理添加。）Bob 的 SIP 电话为 To 头字段添加了一个 tag 参数。两个端点都会把这个 tag 纳入对话，并在该呼叫后续所有的请求和响应中携带它。Contact 头字段包含一个 URI，Bob 可通过它在其 SIP 电话上被直接联系。Content-Type 与 Content-Length 指向包含 Bob 的 SDP 媒体信息的消息体（未给出）。

除了本例所示的 DNS 查询与位置服务查询之外，代理服务器还可以作出灵活的“路由决策”，决定把请求发往何处。例如，如果 Bob 的 SIP 电话返回 486 (Busy Here) 响应，biloxi.com 代理服务器就可以把 INVITE 代理到 Bob 的语音信箱服务器。代理服务器还可以同时把 INVITE 发往多个位置。这种并行搜索称为分叉（forking）。

在本例中，200 (OK) 沿两个代理路由回 Alice 的软电话，软电话随即停止回铃音，并提示呼叫已被应答。最后，Alice 的软电话向 Bob 的 SIP 电话发送确认消息 ACK，以确认收到最终响应（200 (OK)）。在此例中，ACK 由 Alice 的软电话直接发给 Bob 的 SIP 电话，绕过了两个代理。之所以可以如此，是因为端点已通过 INVITE/200 (OK) 交换从 Contact 头字段中获知了对方的地址，而在最初发送 INVITE 时这些信息是未知的。两个代理所做的查询不再需要，因此代理退出了呼叫流程。至此，用于建立 SIP 会话的 INVITE/200/ACK 三次握手完成。会话建立的完整细节见第 13 节。

此时 Alice 与 Bob 的媒体会话已经开始，他们按照在 SDP 交换中商定的格式发送媒体分组。一般来说，端到端的媒体分组所走的路径与 SIP 信令消息不同。

在会话过程中，Alice 或 Bob 都可能决定修改媒体会话的特征。这是通过发送携带新媒体描述的 re-INVITE 完成的。该 re-INVITE 引用已有的对话，使对方知道这是要修改现有会话，而不是建立新会话。对方发送 200 (OK) 表示接受该修改。请求方用 ACK 应答该 200 (OK)。如果对方不接受这一修改，就发送诸如 488 (Not Acceptable Here) 的错误响应，该响应同样会收到 ACK。不过，re-INVITE 失败并不会导致现有呼叫失败——会话仍按先前协商好的特征继续进行。会话修改的完整细节见第 14 节。

通话结束时，由 Bob 先挂断，并生成一条 BYE 消息。该 BYE 直接路由到 Alice 的软电话，同样绕过了代理。Alice 用 200 (OK) 响应确认收到 BYE，会话与 BYE 事务就此终止。这里不发送 ACK——ACK 只用于对 INVITE 请求的响应。对 INVITE 作这种特殊处理的原因后文会讨论，它与 SIP 的可靠性机制、振铃电话可能需要较长时间才被接听，以及分叉等因素有关。出于这一原因，SIP 中的请求处理通常划分为 INVITE 与非 INVITE 两类，后者指除 INVITE 之外的所有方法。会话终止的完整细节见第 15 节。

第 24.2 节详细描述了图 1 中所示的各条消息。

在某些情况下，让 SIP 信令路径中的代理在会话期间看到端点之间的全部消息往来是有用的。例如，如果 biloxi.com 代理服务器希望在最初的 INVITE 之后仍留在 SIP 消息路径中，它就会在 INVITE 中添加一个必需的、称为 Record-Route 的路由头字段，其中包含一个可解析到该代理的主机名或 IP 地址的 URI。Bob 的 SIP 电话与 Alice 的软电话（由于 Record-Route 头字段在 200 (OK) 中被回传）都会收到这一信息，并在整个对话期间保存它。这样，biloxi.com 代理服务器就会收到并代理 ACK、BYE 以及对 BYE 的 200 (OK)。每个代理都可以独立决定是否接收后续消息，而这些消息会经过所有选择接收它们的代理。这一能力常用于提供呼叫中（mid-call）特性的代理。

注册是 SIP 中的另一项常见操作。注册是 biloxi.com 服务器了解 Bob 当前位置的一种途径。在初始化时以及随后按周期，Bob 的 SIP 电话向 biloxi.com 域中称为 SIP 注册服务器（registrar）的服务器发送 REGISTER 消息。REGISTER 消息把 Bob 的 SIP 或 SIPS URI（sip:bob@biloxi.com）与他当前登录的机器（以 Contact 头字段中的 SIP 或 SIPS URI 表示）关联起来。注册服务器把这种关联（也称为绑定，binding）写入一个称为位置服务的数据库，biloxi.com 域中的代理就可以使用它。通常，一个域的注册服务器与该域的代理位于同一处。有一个重要概念需要记住：各类 SIP 服务器之间的区分是逻辑上的，而不是物理上的。

Bob 并不局限于从单一设备注册。例如，他家里的 SIP 电话和办公室里的 SIP 电话都可以发送注册。这些信息一起存放在位置服务中，使代理能够执行多种搜索来定位 Bob。同样，多个用户也可以同时注册在同一台设备上。

位置服务只是一个抽象概念。它通常包含这样的信息：代理输入一个 URI，即可得到零个或多个 URI，告知代理把请求发往何处。注册是产生这类信息的一种方式，但不是唯一的方式。管理员可以自行配置任意的映射函数。

最后需要指出：在 SIP 中，注册用于路由入向 SIP 请求，对出向请求的授权不起作用。SIP 中的授权与认证要么针对每个请求逐个用质询/应答机制处理，要么采用第 26 节所讨论的更低层机制来处理。

本注册示例涉及的 SIP 消息完整细节见第 24.1 节。

SIP 中的其他操作，例如用 OPTIONS 查询 SIP 服务器或客户端的能力，或用 CANCEL 取消一个尚未完成的请求，将在后续章节介绍。

<a id="sec-5"></a>

## 5 协议结构

SIP 被设计为分层的协议，这意味着它的行为可以用一组相当独立的处理阶段来描述，各阶段之间仅松散耦合。以分层方式描述协议行为是为了便于叙述，使各元素共有的功能可以在同一节中描述。这并不以任何方式约束实现。当我们说某个元素“包含”某一层时，意思是指它遵循该层所定义的那组规则。

协议规定的元素并非每一个都包含每一层。此外，SIP 规定的元素是逻辑元素，而非物理实体。一个物理实现可以选择充当不同的逻辑元素，甚至可以按事务逐一改变角色。

SIP 的最底层是语法与编码。其编码用增强的巴科斯-瑙尔范式（ABNF）语法规定。完整的 BNF 在第 25 节给出；SIP 消息结构的概述见第 7 节。

第二层是传输层。它规定客户端如何通过网络发送请求和接收响应，服务器如何接收请求和发送响应。所有 SIP 元素都包含传输层。传输层在第 18 节描述。

第三层是事务层。事务是 SIP 的基本组成单元。一个事务由客户端事务（通过传输层）发往服务器事务的一个请求，以及服务器事务回送给客户端的对该请求的所有响应构成。事务层负责应用层重传、响应与请求的匹配以及应用层超时。用户代理客户端（UAC）所完成的任何任务都是通过一系列事务来实现的。事务的讨论见第 17 节。用户代理包含事务层，有状态代理也包含事务层；无状态代理不包含事务层。事务层有一个客户端组件（称为客户端事务）和一个服务器组件（称为服务器事务），二者各自由一个为处理特定请求而构造的有限状态机来表示。

位于事务层之上的一层称为事务用户（TU）。除无状态代理外，每个 SIP 实体都是事务用户。当 TU 想要发送请求时，它创建一个客户端事务实例，并把请求连同目的 IP 地址、端口和所用的传输方式一起交给该实例。创建客户端事务的 TU 也可以取消它。当客户端取消一个事务时，它请求服务器停止进一步处理、恢复到该事务发起之前的状态，并针对该事务生成特定的错误响应。这是通过 CANCEL 请求完成的：CANCEL 构成它自己的事务，但引用它要取消的那个事务（第 9 节）。

SIP 元素，即用户代理客户端与服务器、无状态与有状态代理以及注册服务器，各自包含一个使其彼此区别的核心。除无状态代理之外，这些核心都是事务用户。UAC 与 UAS 核心的行为因方法而异，但所有方法都有一些共同的规则（第 8 节）。对于 UAC，这些规则支配请求的构造；对于 UAS，这些规则支配请求的处理与响应的生成。由于注册在 SIP 中起着重要作用，处理 REGISTER 的 UAS 被赋予一个专门的名称——注册服务器。第 10 节描述 REGISTER 方法下 UAC 与 UAS 核心的行为。第 11 节描述 OPTIONS 方法下 UAC 与 UAS 核心的行为，OPTIONS 用于确定 UA 的能力。

另有一些请求是在对话内发送的。对话是两个用户代理之间保持一段时间的对等 SIP 关系。对话便于消息的定序以及在用户代理之间正确地路由请求。INVITE 方法是本规范中定义的建立对话的唯一方式。当 UAC 发送处于某个对话上下文中的请求时，它既要遵循第 8 节所述的通用 UAC 规则，也要遵循对话中请求（mid-dialog requests）的规则。第 12 节讨论对话，给出建立与维护对话的过程，以及如何在对话内构造请求。

SIP 中最重要的方法是 INVITE 方法，用于在参与者之间建立会话。会话是一组参与者以及他们之间用于通信的媒体流的集合。第 13 节讨论如何发起会话，其结果是一个或多个 SIP 对话。第 14 节讨论如何通过在对话内使用 INVITE 请求来修改该会话的特征。最后，第 15 节讨论如何终止会话。

第 8、10、11、12、13、14 和 15 节的过程完全针对 UA 核心（第 9 节描述的取消机制同时适用于 UA 核心与代理核心）。第 16 节讨论代理元素，它便于在用户代理之间路由消息。

<a id="sec-6"></a>

## 6 定义

下列术语对 SIP 具有特殊意义。

地址记录（Address-of-Record）：地址记录（AOR）是一个 SIP 或 SIPS URI，它指向一个带有位置服务的域，该位置服务能把此 URI 映射到用户可能所在的另一个 URI。通常，位置服务通过注册被填充。AOR 常被视为用户的“公开地址”。

背靠背用户代理（Back-to-Back User Agent）：背靠背用户代理（B2BUA）是一个逻辑实体，它接收请求并作为用户代理服务器（UAS）处理该请求。为了确定应如何应答该请求，它又作为用户代理客户端（UAC）生成请求。与代理服务器不同，它维护对话状态，并且必须参与其已建立对话上发送的所有请求。由于它是 UAC 与 UAS 的串联，其行为无需另行显式定义。

呼叫（Call）：一个非正式术语，指对等体之间的某种通信，通常是为多媒体对话而建立的。

呼叫段（Call Leg）：对话的另一个名称 [31]；本规范中已不再使用。

呼叫有状态（Call Stateful）：如果代理从发起呼叫的 INVITE 到终止呼叫的 BYE 请求期间一直保留某个对话的状态，则该代理是呼叫有状态的。呼叫有状态的代理必定是事务有状态的，但反之不一定成立。

客户端（Client）：客户端是发送 SIP 请求并接收 SIP 响应的任何网络元素。客户端与人类用户可能有直接交互，也可能没有。用户代理客户端和代理都是客户端。

会议（Conference）：包含多个参与者的多媒体会话（见下文）。

核心（Core）：核心指某一特定类型 SIP 实体所特有的功能，即分别针对有状态或无状态代理、用户代理或注册服务器而言的功能。除无状态代理的核心之外，所有核心都是事务用户。

对话（Dialog）：对话是两个 UA 之间保持一段时间的对等 SIP 关系。对话由 SIP 消息建立，例如对 INVITE 请求的 2xx 响应。对话由呼叫标识（Call-ID）、本地 tag 和远端 tag 标识。在 RFC 2543 中，对话曾被称为呼叫段（call leg）。

下游（Downstream）：事务内消息转发的方向，指请求从用户代理客户端流向用户代理服务器的方向。

最终响应（Final Response）：终止 SIP 事务的响应，与之相对，临时响应不终止事务。所有 2xx、3xx、4xx、5xx 和 6xx 响应都是最终响应。

头（Header）：头是 SIP 消息的组成部分，携带关于该消息的信息。它由一系列头字段组成。

头字段（Header Field）：头字段是 SIP 消息头的组成部分。一个头字段可以表现为一行或多行头字段行。头字段行由头字段名和零个或多个头字段值构成。同一头字段行上的多个头字段值以逗号分隔。有些头字段只能有一个头字段值，因而总是只出现一行头字段行。

头字段值（Header Field Value）：头字段值是一个单一的值；一个头字段由零个或多个头字段值组成。

归属域（Home Domain）：为某个 SIP 用户提供服务的域。通常，它就是注册的地址记录（address-of-record）中 URI 里出现的域。

信息响应（Informational Response）：与临时响应相同。

发起方、主叫方、主叫（Initiator, Calling Party, Caller）：以 INVITE 请求发起会话（及对话）的一方。主叫从其发送建立对话的初始 INVITE 起，到该对话终止为止，始终保持这一角色。

邀请（Invitation）：一个 INVITE 请求。

被邀请方、被叫用户、被叫（Invitee, Invited User, Called Party, Callee）：为建立新会话而接收 INVITE 请求的一方。被叫从其收到 INVITE 起，到该 INVITE 所建立的对话终止为止，始终保持这一角色。

位置服务（Location Service）：重定向服务器或代理服务器用它来获取被叫可能位置的信息。它包含一张绑定列表，把地址记录（address-of-record）键映射到零个或多个联系地址。绑定可以通过多种方式创建和移除；本规范定义了一个更新绑定的 REGISTER 方法。

环路（Loop）：一个请求到达某代理、被转发出去，随后又回到同一代理。当它第二次到达时，其 Request-URI 与第一次相同，其他影响代理操作的头字段也未改变，因此代理会对该请求作出与第一次相同的处理决策。被环路转发的请求是错误的，协议描述了检测与处理这类请求的过程。

松散路由（Loose Routing）：若代理遵循本规范所定义的 Route 头字段处理过程，则称它为松散路由。这些过程把请求的目的地（体现在 Request-URI 中）与沿途必须经过的代理集合（体现在 Route 头字段中）区分开来。符合这些机制的代理也称为松散路由器（loose router）。

消息（Message）：SIP 元素之间作为协议的一部分发送的数据。SIP 消息要么是请求，要么是响应。

方法（Method）：方法是请求意在服务器上调用的一项主要功能。方法携带在请求消息自身之中。方法的例子有 INVITE 和 BYE。

出站代理（Outbound Proxy）：从客户端接收请求的代理，即使它并不是 Request-URI 所解析出的服务器。通常，UA 由人工配置一个出站代理，也可以通过自动配置协议获知一个。

并行搜索（Parallel Search）：在并行搜索中，代理收到入向请求后，向可能的用户位置发出若干请求。与顺序搜索中先发出一个请求、等待最终响应后再发出下一个请求不同，并行搜索发出请求时不等待先前请求的结果。

临时响应（Provisional Response）：服务器用来表示进展的响应，但不终止 SIP 事务。1xx 响应是临时响应，其他响应都被视为最终响应。

代理、代理服务器（Proxy, Proxy Server）：一种中间实体，它既是服务器又是客户端，代表其他客户端发出请求。代理服务器主要承担路由职责，即确保请求被发往“更接近”目标用户的另一个实体。代理还有助于实施策略（例如，确认某个用户有权限发起呼叫）。代理在转发请求消息之前，会解释并（在必要时）改写请求消息的特定部分。

递归（Recursion）：客户端对 3xx 响应进行递归，指的是它针对该响应中 Contact 头字段里的一个或多个 URI 生成新的请求。

重定向服务器（Redirect Server）：重定向服务器是一种用户代理服务器，它对其收到的请求生成 3xx 响应，指引客户端去联系另一组 URI。

注册服务器（Registrar）：注册服务器是接受 REGISTER 请求的服务器，它把在这些请求中收到的信息放入其所在域的位置服务中。

常规事务（Regular Transaction）：常规事务是方法为 INVITE、ACK 或 CANCEL 之外任何方法的事务。

请求（Request）：从客户端发往服务器、用于调用某项特定操作的 SIP 消息。

响应（Response）：从服务器发往客户端、用于表明客户端发往服务器的某个请求所处状态的 SIP 消息。

回铃（Ringback）：回铃是由主叫方的应用产生的信号音，表示被叫方正在被提醒（振铃）。

路由集（Route Set）：路由集是一个有序的 SIP 或 SIPS URI 集合，表示发送某个特定请求时必须经过的一组代理。路由集可以通过 Record-Route 之类的头获知，也可以通过配置得到。

服务器（Server）：服务器是接收请求以便为其提供服务、并回送对这些请求的响应的网络元素。服务器的例子有代理、用户代理服务器、重定向服务器和注册服务器。

顺序搜索（Sequential Search）：在顺序搜索中，代理服务器依次尝试每个联系地址，只有在前一个地址产生了最终响应之后才尝试下一个。2xx 或 6xx 类的最终响应总会终止顺序搜索。

会话（Session）：来自 SDP 规范的定义：“多媒体会话是一组多媒体发送方与接收方，以及从发送方流向接收方的数据流。多媒体会议就是一个多媒体会话的例子。”（RFC 2327 [1]）（按 SDP 定义的会话可以包含一个或多个 RTP 会话。）按此定义，一个被叫可以被不同的呼叫多次邀请加入同一会话。如果使用 SDP，则一个会话由 origin 字段中的 SDP 用户名、会话 id、网络类型、地址类型和地址元素拼接而成。

SIP 事务（SIP Transaction）：SIP 事务发生在客户端与服务器之间，由从客户端发往服务器的第一个请求开始，直到服务器发往客户端的最终（非 1xx）响应为止的所有消息构成。如果请求是 INVITE 且最终响应是非 2xx，则该事务还包括对该响应发送的 ACK。对 INVITE 请求的 2xx 响应所发送的 ACK 是一个独立的事务。

螺旋（Spiral）：螺旋是指一个 SIP 请求被路由到某代理、被继续转发、随后又再次到达该代理，但这一次请求的某些方面已发生变化，使代理作出的处理决策不同于对原请求的处理。通常，这意味着该请求的 Request-URI 与其上一次到达时不同。与环路不同，螺旋不是错误状况。造成螺旋的典型原因是呼叫前转。一个用户呼叫 joe@example.com，example.com 的代理把请求转发给 Joe 的 PC，而 Joe 的 PC 又把它转发给 bob@example.com。该请求于是被代理回 example.com 的代理。然而这并不是环路：由于请求针对的是另一位用户，它被视为螺旋，是有效的情况。

有状态代理（Stateful Proxy）：在请求处理过程中维护本规范所定义的客户端事务状态机与服务器事务状态机的逻辑实体，也称为事务有状态代理（transaction stateful proxy）。有状态代理的行为在第 16 节进一步定义。（事务）有状态代理与呼叫有状态代理并不相同。

无状态代理（Stateless Proxy）：在处理请求时不维护本规范所定义的客户端或服务器事务状态机的逻辑实体。无状态代理把它收到的每个请求向下游转发，把它收到的每个响应向上游转发。

严格路由（Strict Routing）：若代理遵循 RFC 2543 以及本 RFC 早期草稿版本中的 Route 处理规则，则称它为严格路由。该规则导致代理在存在 Route 头字段时销毁 Request-URI 的内容。本规范不采用严格路由行为，而采用松散路由行为。执行严格路由的代理也称为严格路由器（strict router）。

目标刷新请求（Target Refresh Request）：在对话内发送的目标刷新请求，定义为能够修改该对话远端目标（remote target）的请求。

事务用户（Transaction User，TU）：位于事务层之上的协议处理层。事务用户包括 UAC 核心、UAS 核心和代理核心。

上游（Upstream）：事务内消息转发的方向，指响应从用户代理服务器回流到用户代理客户端的方向。

URL 编码（URL-encoded）：按 RFC 2396 第 2.4 节 [5] 编码的字符串。

用户代理客户端（User Agent Client，UAC）：用户代理客户端是一个逻辑实体，它创建新的请求，然后利用客户端事务状态机制把它发送出去。UAC 的角色只在该事务持续期间存在。换言之，如果某段软件发起了一个请求，它在该事务期间充当 UAC；如果它随后收到一个请求，它就充当用户代理服务器来处理该事务。

UAC 核心（UAC Core）：UAC 所需的一组处理功能，位于事务层与传输层之上。

用户代理服务器（User Agent Server，UAS）：用户代理服务器是一个逻辑实体，它对 SIP 请求生成响应。该响应接受、拒绝或重定向该请求。这一角色只在该事务持续期间存在。换言之，如果某段软件对一个请求作出响应，它在该事务期间充当 UAS；如果它随后生成一个请求，它就充当用户代理客户端来处理该事务。

UAS 核心（UAS Core）：UAS 所需的一组处理功能，位于事务层与传输层之上。

用户代理（User Agent，UA）：既能充当用户代理客户端、又能充当用户代理服务器的逻辑实体。

UAC 与 UAS 的角色，以及代理服务器与重定向服务器的角色，都是按事务逐一确定的。例如，发起呼叫的用户代理在发送初始 INVITE 请求时充当 UAC，在收到被叫的 BYE 请求时充当 UAS。同样，同一段软件可以针对一个请求充当代理服务器，而针对下一个请求充当重定向服务器。

上面定义的代理服务器、位置服务器和注册服务器都是逻辑实体；实现 MAY 把它们合并为一个应用程序。

<a id="sec-7"></a>

## 7 SIP 消息

SIP 是基于文本的协议，使用 UTF-8 字符集（RFC 2279 [7]）。

SIP 消息要么是客户端发往服务器的请求，要么是服务器发往客户端的响应。

请求（第 7.1 节）与响应（第 7.2 节）消息都使用 RFC 2822 [3] 的基本格式，尽管二者在字符集和语法细节上有所不同（例如，SIP 允许 RFC 2822 中不合法的头字段）。两类消息都由起始行、一个或多个头字段、表示头字段结束的空行，以及可选的消息体构成。

```abnf
generic-message  =  start-line
                    *message-header
                    CRLF
                    [ message-body ]
start-line       =  Request-Line / Status-Line
```

起始行、每一行消息头以及空行，都必须以回车换行序列（CRLF）结束。注意，即使没有消息体，空行也必须存在。

除上述字符集差异外，SIP 的消息语法和头字段语法大部分与 HTTP/1.1 相同。这里不再重复叙述语法与语义，而是用 [HX.Y] 指代现行 HTTP/1.1 规范（RFC 2616 [8]）的第 X.Y 节。

但 SIP 并不是 HTTP 的扩展。

<a id="sec-7.1"></a>

### 7.1 请求

SIP 请求的特征在于其起始行是 Request-Line（请求行）。Request-Line 包含方法名、Request-URI 和协议版本，三者之间各以一个空格（SP）字符分隔。

Request-Line 以 CRLF 结束。除行尾的 CRLF 序列外，不允许出现 CR 或 LF。各元素中都不允许出现线性空白（LWS）。

```abnf
Request-Line  =  Method SP Request-URI SP SIP-Version CRLF
```

方法（Method）：本规范定义了六种方法：注册联系信息的 REGISTER，用于建立会话的 INVITE、ACK 和 CANCEL，用于终止会话的 BYE，以及用于查询服务器能力的 OPTIONS。记录在标准跟踪 RFC 中的 SIP 扩展可以定义其他方法。

Request-URI：Request-URI 是第 19.1 节所述的 SIP 或 SIPS URI，或者是通用 URI（RFC 2396 [5]）。它表明该请求所指向的用户或服务。Request-URI MUST NOT 包含未转义的空格或控制字符，也 MUST NOT 用 "&lt;&gt;" 括起来。

```text
SIP elements MAY support Request-URIs with schemes other than
"sip" and "sips", for example the "tel" URI scheme of RFC
2806 [9].  SIP elements MAY translate non-SIP URIs using any
mechanism at their disposal, resulting in SIP URI, SIPS URI,
or some other scheme.
```

SIP-Version：请求消息和响应消息都包含所使用的 SIP 版本，并在版本排序、一致性要求和版本号升级方面遵循 [H3.1]（其中 HTTP 替换为 SIP，HTTP/1.1 替换为 SIP/2.0）。为符合本规范，发送 SIP 消息的应用 MUST 包含取值为 "SIP/2.0" 的 SIP-Version。SIP-Version 字符串不区分大小写，但实现 MUST 发送大写形式。

```text
Unlike HTTP/1.1, SIP treats the version number as a literal
string.  In practice, this should make no difference.
```

<a id="sec-7.2"></a>

### 7.2 响应

SIP 响应的特征在于其起始行是 Status-Line（状态行）。Status-Line 由协议版本、数字状态码及其相关的文本短语组成，各元素之间各以一个 SP 字符分隔。

除末尾的 CRLF 序列外，不允许出现 CR 或 LF。

```abnf
Status-Line  =  SIP-Version SP Status-Code SP Reason-Phrase CRLF
```

Status-Code 是一个三位整数结果码，表明试图理解和满足某个请求的结果。Reason-Phrase 用于给出对 Status-Code 的简短文本描述。Status-Code 供自动机使用，而 Reason-Phrase 面向人类用户。客户端不必检查或显示 Reason-Phrase。

尽管本规范对原因短语给出了建议的措辞，实现 MAY 选用其他文本，例如使用请求的 Accept-Language 头字段中所指明的语言。

Status-Code 的第一位数字定义响应的类别，后两位数字不承担任何分类作用。因此，状态码在 100 到 199 之间的响应称为 "1xx 响应"，状态码在 200 到 299 之间的响应称为 "2xx 响应"，依此类推。SIP/2.0 对第一位数字允许六个取值：

1xx：临时（Provisional）——请求已收到，正在继续处理该请求；

2xx：成功（Success）——操作已被成功接收、理解并接受；

3xx：重定向（Redirection）——为完成该请求还需采取进一步的操作；

4xx：客户端错误（Client Error）——请求含有语法错误，或无法在该服务器上完成；

5xx：服务器错误（Server Error）——服务器未能完成一个表面上有效的请求；

6xx：全局失败（Global Failure）——该请求无法在任何服务器上完成。

第 21 节定义这些类别，并描述各个具体响应码。

<a id="sec-7.3"></a>

### 7.3 头字段

SIP 头字段在语法与语义上都与 HTTP 头字段相似。特别是，SIP 头字段遵循 [H4.2] 对 message-header 的语法定义，以及头字段跨多行延续的规则。不过，后者在 HTTP 中是用隐式空白与折叠（folding）来规定的；本规范遵循 RFC 2234 [10]，只把显式空白与折叠作为语法的组成部分。

[H4.2] 还规定：同一字段名、其值为逗号分隔列表的多个头字段，可以合并为一个头字段。这也适用于 SIP，但由于语法不同，具体规则有所差别。具体而言，任何语法形式如下的 SIP 头字段

```abnf
header  =  "header-name" HCOLON header-value *(COMMA header-value)
```

都允许把同名的头字段合并为一个逗号分隔的列表。Contact 头字段允许使用逗号分隔列表，除非头字段取值为 "\*"。

<a id="sec-7.3.1"></a>

#### 7.3.1 头字段格式

头字段遵循与 RFC 2822 [3] 第 2.2 节所给出通用头格式相同的格式。每个头字段由字段名、冒号（":"）和字段值组成。

field-name: field-value

第 25 节所规定的 message-header 形式语法允许冒号两侧出现任意数量的空白；不过，实现应避免在字段名与冒号之间插入空格，并在冒号与字段值之间使用一个空格（SP）。

```text
Subject:            lunch
Subject      :      lunch
Subject            :lunch
Subject: lunch
```

因此，上述形式都是合法且等价的，但最后一种是推荐的形式。

在每一续行前至少加一个 SP 或水平制表符（HT），头字段就可以跨多行延续。换行以及下一行行首的空白被当作一个 SP 字符。因此，下列形式是等价的：

```text
Subject: I know you're there, pick up the phone and talk to me!
Subject: I know you're there,
         pick up the phone
         and talk to me!
```

字段名不同的头字段之间的相对次序无关紧要。不过，建议（RECOMMENDED）把代理处理所需要的头字段（例如 Via、Route、Record-Route、Proxy-Require、Max-Forwards 和 Proxy-Authorization）放在消息靠前的位置，以便快速解析。字段名相同的头字段行之间的相对次序则很重要。仅当该头字段的整个字段值被定义为逗号分隔列表时（即遵循第 7.3 节定义的语法），消息中才 MAY 出现多个具有相同字段名的头字段行。必须能够把这些头字段行合并为一个 "field-name: field-value" 对而不改变消息的语义，方法是将后续每个字段值依次追加到第一个字段值之后，彼此以逗号分隔。此规则的例外是 WWW-Authenticate、Authorization、Proxy-Authenticate 和 Proxy-Authorization 头字段：这些名字的多个头字段行 MAY 出现在消息中，但由于其语法不遵循第 7.3 节所列的一般形式，它们 MUST NOT 被合并为单一行头字段行。

实现 MUST 能够处理同名头字段行的任意组合，无论是每行单值形式还是逗号分隔值形式。

下列各组头字段行是合法且等价的：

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

下列各块都是合法的，但彼此并不等价：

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

头字段值（field-value）的格式按头字段名逐个定义。它要么是一段不透明的 TEXT-UTF8 八位组序列，要么是空白、token、分隔符和带引号字符串的组合。许多现有头字段遵循如下一般形式：一个值，后面跟随以分号分隔的若干个 parameter-name=parameter-value 参数对：

field-name: field-value \*(;parameter-name=parameter-value)

尽管一个头字段值上可以附加任意数量的参数对，但任何给定的 parameter-name MUST NOT 出现多于一次。

比较头字段时，字段名始终不区分大小写。除非某个头字段的定义中另有说明，字段值、参数名和参数值都不区分大小写。token 始终不区分大小写。除非另有规定，以带引号字符串表示的取值区分大小写。例如，

Contact: `<sip:alice@atlanta.com>`;expires=3600

等价于

CONTACT: `<sip:alice@atlanta.com>`;ExPiReS=3600

而

Content-Disposition: session;handling=optional

等价于

content-disposition: Session;HANDLING=OPTIONAL

下面两个头字段则并不等价：

```text
Warning: 370 devnull "Choose a bigger pipe"
Warning: 370 devnull "CHOOSE A BIGGER PIPE"
```

<a id="sec-7.3.2"></a>

#### 7.3.2 头字段分类

有些头字段只在请求中有意义，有些只在响应中有意义，分别称为请求头字段和响应头字段。如果某个头字段出现在与其类别不匹配的消息中（例如响应中出现了请求头字段），它 MUST 被忽略。第 20 节定义了每个头字段的类别。

<a id="sec-7.3.3"></a>

#### 7.3.3 紧缩形式

SIP 提供了一种用缩写形式表示常用头字段名的机制。当消息否则会变得过大、无法由其可用的传输承载时（例如使用 UDP 时超出最大传输单元（MTU）），这种机制可能有用。这些紧缩形式在第 20 节中定义。在不改变消息语义的前提下，任何时候都可以用紧缩形式替换较长形式的头字段名。同一消息中，头字段名的长形式和短形式 MAY 同时出现。实现 MUST 同时接受每个头字段名的长形式和短形式。

<a id="sec-7.4"></a>

### 7.4 消息体

除非另有说明，请求（包括本规范扩展中定义的新请求）MAY 携带消息体。消息体的解释取决于请求方法。

对于响应消息，请求方法和响应状态码共同决定消息体的类型与解释方式。所有响应都 MAY 包含消息体。

<a id="sec-7.4.1"></a>

#### 7.4.1 消息体类型

消息体的 Internet 媒体类型 MUST 由 Content-Type 头字段给出。如果消息体经过了任何编码（如压缩），则 MUST 由 Content-Encoding 头字段指明；否则 Content-Encoding MUST 被省略。在适用时，消息体的字符集作为 Content-Type 头字段值的一部分给出。

RFC 2046 [11] 定义的 "multipart" MIME 类型 MAY 在消息体中使用。如果远端实现通过不再包含 multipart 的 Accept 头字段提出要求，则发送含有 multipart 消息体的请求的实现 MUST 以非 multipart 的消息体发送会话描述。

SIP 消息 MAY 包含二进制消息体或体部（body part）。当发送方未提供显式的 charset 参数时，"text" 类型的媒体子类型默认的 charset 取值为 "UTF-8"。

<a id="sec-7.4.2"></a>

#### 7.4.2 消息体长度

消息体的字节长度由 Content-Length 头字段给出。第 20.14 节详细说明该头字段必须包含的内容。

HTTP/1.1 的 "chunked" 传输编码 MUST NOT 用于 SIP。（注：chunked 编码会修改消息体，以便把消息体作为一系列分块逐个传输，每个分块都带有自己的长度指示。）

<a id="upd-RFC5621-3-2-4-2-8"></a>

> **【更新块 RFC5621-3.2/4.2/8】**
>
> - **依据**：RFC 5621
> - **对象**：RFC 3261 §7.4 消息体 (Bodies)
> - **类型**：补充(消息体处理细化)
> - **说明**：RFC 5621 规范 SIP 消息体编码、multipart 支持与 Content-Disposition 处理。
>
> ---
>
> **[要点]**
> - 消息体编码：二进制 body 使用 8-bit binary Content-Transfer-Encoding；不得依赖 base64/quoted-printable (RFC 5621 §3.2)。
> - multipart 支持为强制要求：SIP UA MUST 能解析 multipart MIME 体 (含嵌套body part)，MUST 支持 multipart/mixed 与 multipart/alternative；multipart/related 等其它子类型为 OPTIONAL (§4.2)。未知 multipart 子类型默认按 multipart/mixed 处理。
> - Content-Disposition 的 "handling" 参数取 optional/required，默认required；UAS 遇到未知 content type 或未知 disposition type 且handling=required 的 body part 时 MUST 返回 415 (§8.1、§8.4)。
> - 默认 disposition 类型：application/sdp 为 "session"，其余为 "render"；对 multipart/mixed 建议使用 "render" (§8.2)；multipart/alternative的各层应使用相同 disposition 类型，接收方选最后一个能理解的 body part (§6)。
> - 不支持 multipart/related 的 UA 按 multipart/mixed 处理各 body part (§7.3)。
> - RFC 5621 §9.4 注册了 disposition 类型 "by-reference" (body 通过 URI 引用)。

<a id="sec-7.5"></a>

### 7.5 SIP 消息的定界

与 HTTP 不同，SIP 实现可以使用 UDP 或其他不可靠数据报协议。每个这样的数据报携带一个请求或响应。关于使用不可靠传输时的限制，见第 18 节。

在面向流的传输上处理 SIP 消息的实现 MUST 忽略出现在起始行之前的任何 CRLF [H4.1]。

Content-Length 头字段值用于在流中定位每条 SIP 消息的结束位置。当通过面向流的传输发送 SIP 消息时，它总是存在。

<a id="sec-8"></a>

## 8 通用用户代理行为

用户代理代表一个终端系统。它包含生成请求的用户代理客户端（UAC）和应答请求的用户代理服务器（UAS）。UAC 能够根据某种外部刺激（用户按下按钮，或 PSTN 线路上的信号）生成请求并处理响应。UAS 能够接收请求，并根据用户输入、外部刺激、程序执行结果或其他机制生成响应。

UAC 发送请求时，请求经过若干代理服务器，由它们朝 UAS 方向转发；UAS 生成响应时，响应朝 UAC 方向转发。

UAC 与 UAS 的过程在很大程度上取决于两个因素：其一，请求或响应是在对话内还是对话外；其二，请求所用的方法。对话在第 12 节详细讨论；它表示用户代理之间的对等关系，由诸如 INVITE 这样的特定 SIP 方法建立。

本节讨论 UAC 与 UAS 在处理对话外请求时与方法无关的规则。当然，这也包括那些本身用于建立对话的请求。

对话外请求与响应的安全过程在第 26 节描述。具体来说，存在使 UAS 与 UAC 相互认证的机制；此外还通过用 S/MIME 加密消息体来支持一组有限的隐私特性。

<a id="sec-8.1"></a>

### 8.1 UAC 行为

本节涵盖对话外的 UAC 行为。

<a id="sec-8.1.1"></a>

#### 8.1.1 生成请求

UAC 构造的合法 SIP 请求 MUST 至少包含以下头字段：To、From、CSeq、Call-ID、Max-Forwards 和 Via；这些头字段在所有 SIP 请求中都是必需的。这六个头字段是 SIP 消息的基本构件，因为它们共同提供了大部分关键的消息路由服务，包括消息的寻址、响应的路由、限制消息的传播、消息的排序以及事务的唯一标识。除这些头字段之外，还必须有必需的请求行，其中包含方法、Request-URI 和 SIP 版本。

在对话外发送的请求的例子包括：用于建立会话的 INVITE（第 13 节），以及用于查询能力的 OPTIONS（第 11 节）。

<a id="sec-8.1.1.1"></a>

##### 8.1.1.1 Request-URI

消息的初始 Request-URI 应该（SHOULD）设置为 To 字段中 URI 的取值。一个显著的例外是 REGISTER 方法；REGISTER 的 Request-URI 设置行为在第 10 节给出。出于隐私原因或为了方便，把这些字段设置为相同的值也可能并不合适（特别是当发起方 UA 预计 Request-URI 会在传输途中被改变时）。

在某些特殊情况下，预先存在的路由集会影响到消息的 Request-URI。预先存在的路由集是一个有序的 URI 集合，标识一串服务器，UAC 会把对话外的出向请求发给这些服务器。通常，它们由用户或服务提供方以手动方式或其他非 SIP 机制在 UA 上配置。当服务提供方希望为 UA 配置出站代理时，建议（RECOMMENDED）通过为其提供一个只含一个 URI（即该出站代理的 URI）的预先存在的路由集的方式来完成。

当存在预先存在的路由集时，MUST 遵循第 12.2.1.1 节中详细描述的填充 Request-URI 与 Route 头字段的过程（即使并不存在对话），其中把所期望的 Request-URI 用作远端目标 URI。

<a id="sec-8.1.1.2"></a>

##### 8.1.1.2 To

To 头字段首先且最重要的是指明请求所期望的“逻辑”接收者，也就是作为该请求目标的用户或资源的地址记录（address-of-record）。这未必是该请求的最终接收者。To 头字段 MAY 包含 SIP 或 SIPS URI，在适当时也可以使用其他 URI 方案（例如 tel URL，RFC 2806 [9]）。所有 SIP 实现 MUST 支持 SIP URI 方案；任何支持 TLS 的实现 MUST 支持 SIPS URI 方案。To 头字段允许携带显示名（display name）。

UAC 可以通过多种途径了解如何为特定请求填写 To 头字段。通常，用户会通过人机界面给出 To 头字段，例如手动输入 URI 或从某种地址簿中选择。用户往往不会输入完整 URI，而是输入一串数字或字母（例如 "bob"）。如何解释这一输入由 UA 自行决定。用该字符串构成 SIP URI 的用户部分，意味着 UA 希望该名字在 SIP URI 中 @ 号右侧（RHS）的域内被解析（例如 sip:bob@example.com）。用该字符串构成 SIPS URI 的用户部分，则意味着 UA 希望安全通信，并且该名字将在 @ 号右侧的域内被解析。右侧通常就是请求方的归属域，这样归属域就可以处理该出向请求。这对于需要由归属域解释用户部分的特性（例如“缩位拨号”）很有用。当 UA 不希望指定由哪个域来解释用户输入的某个电话号码时，可以使用 tel URL；此时，请求所经过的每一个域都会获得解释该号码的机会。举例来说，机场里的一位用户可能登录并通过机场的出站代理发送请求。如果他输入 "411"（这是美国本地查号台服务的电话号码），那么该号码需要由机场的出站代理来解释和处理，而不是由用户的归属域解释。在这种情况下，tel:411 才是正确的选择。

对话外的请求 MUST NOT 包含 To tag；请求中 To 字段里的 tag 标识该对话的对端。由于尚未建立对话，因此不存在 tag。

关于 To 头字段的更多信息，见第 20.39 节。下面是一个合法 To 头字段的例子：

To: Carol `<sip:carol@chicago.com>`

<a id="sec-8.1.1.3"></a>

##### 8.1.1.3 From

From 头字段表明请求发起方的逻辑身份，可能是该用户的地址记录。与 To 头字段类似，它包含一个 URI，并可选择带有显示名。SIP 元素用它来确定应对请求施加哪些处理规则（例如自动拒接来电）。因此，From URI 中不要包含 IP 地址或 UA 所运行主机的 FQDN，这一点非常重要，因为它们都不是逻辑名字。

From 头字段允许携带显示名。如果客户端身份需要保持隐藏，UAC 应该（SHOULD）使用显示名 "Anonymous"，并配以一个语法正确但没有实际含义的 URI（例如 sip:thisis@anonymous.invalid）。

通常，某个 UA 生成的请求中 From 头字段的取值由用户或用户所在本地域的管理员预先配置。如果某个 UA 由多个用户共用，它可能带有可切换的配置文件（profile），其中包含对应该配置文件用户身份的 URI。请求的接收方可以对请求发起方进行认证，以确认其确实如 From 头字段所声明的那样（关于认证的更多内容见第 22 节）。

From 字段 MUST 包含一个由 UAC 选择的新 "tag" 参数。关于 tag 选择的细节见第 19.3 节。

关于 From 头字段的更多信息，见第 20.20 节。示例：

```text
From: "Bob" <sips:bob@biloxi.com> ;tag=a48s
From: sip:+12125551212@phone2net.com;tag=887s
From: Anonymous <sip:c8oqz84zk7z@privacy.org>;tag=hyh8
```

<a id="sec-8.1.1.4"></a>

##### 8.1.1.4 Call-ID

Call-ID 头字段充当唯一标识符，用来把一系列消息归为一组。对于某一对话中任一 UA 发送的所有请求和响应，它 MUST 相同。对于某个 UA 发出的每次注册，它 SHOULD 相同。

在 UAC 于任何对话之外创建的新请求中，Call-ID 头字段 MUST 由 UAC 在空间和时间上选择为全局唯一的标识符，除非特定方法的行为另有规定。所有 SIP UA 都必须有办法保证其所生成的 Call-ID 头字段不会被任何其他 UA 意外生成。注意，当请求在某些需要修改请求的失败响应之后被重试时（例如因认证而收到质询），这些重试的请求不视为新请求，因此不需要新的 Call-ID 头字段；见第 8.1.3.5 节。

建议（RECOMMENDED）在生成 Call-ID 时使用密码学随机的标识符（RFC 1750 [12]）。实现 MAY 使用 "localid@host" 这种形式。Call-ID 区分大小写，比较时逐字节进行。

使用密码学随机标识符对会话劫持提供了一定保护，并降低了 Call-ID 意外冲突的可能性。

为请求选择 Call-ID 头字段值不需要预先配置，也不需要人机界面。

关于 Call-ID 头字段的更多信息，见第 20.8 节。

示例：

Call-ID: f81d4fae-7dec-11d0-a765-00a0c91e6bf6@foo.bar.com

<a id="sec-8.1.1.5"></a>

##### 8.1.1.5 CSeq

CSeq 头字段用于标识事务并为其排序。它由一个序号和一个方法组成。方法 MUST 与请求的方法一致。对于对话外的非 REGISTER 请求，序号值可以任意。序号值 MUST 可以表示为一个 32 位无符号整数，且 MUST 小于 2\*\*31。只要遵循上述准则，客户端可以使用自己想要的任何机制来选择 CSeq 头字段值。

第 12.2.1.1 节讨论对话内请求的 CSeq 构造。

示例：

CSeq: 4711 INVITE

<a id="sec-8.1.1.6"></a>

##### 8.1.1.6 Max-Forwards

Max-Forwards 头字段用于限制请求在到达目的地途中可以经过的跳数。它由一个整数构成，每经过一跳减一。如果在请求到达目的地之前 Max-Forwards 的值已降为 0，请求将被以 483（Too Many Hops，跳数过多）错误响应拒绝。

UAC MUST 在它发起的每个请求中插入一个 Max-Forwards 头字段，其取值 SHOULD 为 70。这个数字取得足够大，可以保证在没有环路时请求在任何 SIP 网络中都不会被丢弃；同时又不至于大到在出现环路时过度消耗代理资源。较小的取值应慎用，且只应在 UA 已知网络拓扑的场合使用。

<a id="sec-8.1.1.7"></a>

##### 8.1.1.7 Via

Via 头字段指明该事务所使用的传输方式，并标识响应应被发送到的位置。只有在到达下一跳所要使用的传输方式选定之后（这可能涉及 [4] 中的过程），才添加 Via 头字段值。

UAC 创建请求时，MUST 在该请求中插入一个 Via。头字段中的协议名和协议版本 MUST 分别为 SIP 和 2.0。Via 头字段值 MUST 包含一个 branch 参数，该参数用于标识由该请求所创建的事务，客户端与服务器都会使用它。

对于该 UA 发送的所有请求，branch 参数值 MUST 在空间和时间上唯一。此规则的例外是对非 2xx 响应的 CANCEL 和 ACK。如下文所述，CANCEL 请求的 branch 参数值与其所取消的请求相同。如第 17.1.1.3 节所述，对非 2xx 响应的 ACK 同样具有与其所确认的 INVITE 相同的 branch ID。

branch ID 参数的唯一性使其可用作事务 ID，这一性质并不属于 RFC 2543。

符合本规范的网元所插入的 branch ID MUST 始终以字符 "z9hG4bK" 开头。这 7 个字符用作一个魔法 cookie（7 个字符被认为足以确保较早的 RFC 2543 实现不会选出这样的取值），使收到请求的服务器能够判定该 branch ID 是按本规范所述方式构造的（即全局唯一）。除此要求之外，branch token 的具体格式由实现自行定义。

Via 的 maddr、ttl 和 sent-by 组成部分会在请求由传输层处理时设置（第 18 节）。

代理对 Via 的处理在第 16.6 节第 8 项和第 16.7 节第 3 项中描述。

<a id="sec-8.1.1.8"></a>

##### 8.1.1.8 Contact

Contact 头字段提供一个 SIP 或 SIPS URI，用于在后续请求中联系该 UA 的这一特定实例。在任何可能导致建立对话的请求中，Contact 头字段 MUST 存在且恰好包含一个 SIP 或 SIPS URI。就本规范所定义的方法而言，这仅包括 INVITE 请求。对于这些请求，Contact 的作用范围是全局的。也就是说，Contact 头字段值包含 UA 希望接收请求所用的 URI，且即使该 URI 用于任何对话之外的后续请求，它也必须有效。

如果 Request-URI 或最上面的 Route 头字段值包含 SIPS URI，则 Contact 头字段 MUST 也包含 SIPS URI。

关于 Contact 头字段的更多信息，见第 20.10 节。

<a id="sec-8.1.1.9"></a>

##### 8.1.1.9 Supported 与 Require

如果 UAC 支持某些可由服务器作用于响应的 SIP 扩展，则 UAC SHOULD 在请求中包含 Supported 头字段，列出这些扩展对应的选项标签（option tag，第 19.2 节）。

所列出的选项标签 MUST 只引用标准跟踪 RFC 中定义的扩展。这是为了防止服务器强制客户端实现非标准的、由厂商定义的特性才能获得服务。由实验性 RFC 和信息性 RFC 定义的扩展被明确排除在请求的 Supported 头字段之外，因为它们同样常被用来记录厂商定义的扩展。

如果 UAC 希望强制 UAS 理解某个由 UAC 施加到请求上、以便处理该请求的扩展，它 MUST 在请求中插入 Require 头字段，列出该扩展的选项标签。如果 UAC 希望把某个扩展施加到请求上，并强制经途的所有代理都理解该扩展，它 MUST 在请求中插入 Proxy-Require 头字段，列出该扩展的选项标签。

与 Supported 头字段一样，Require 和 Proxy-Require 头字段中的选项标签 MUST 只引用标准跟踪 RFC 中定义的扩展。

<a id="sec-8.1.1.10"></a>

##### 8.1.1.10 其他消息成分

新请求创建完毕、上述头字段也正确构造之后，还要添加任何其他可选头字段，以及任何特定于该方法的头字段。

SIP 请求 MAY 包含一份 MIME 编码的消息体。无论请求包含何种类型的消息体，都必须构造某些头字段来描述消息体的内容。关于这些头字段的更多信息，见第 20.11 节至第 20.15 节。

<a id="sec-8.1.2"></a>

#### 8.1.2 发送请求

接着计算请求的目的地。除非本地策略另有规定，目的地 MUST 按如下方式应用 [4] 所描述的 DNS 过程来确定。如果路由集中的第一个元素指示严格路由器（从而按第 12.2.1.1 节所述方式构造请求），则 MUST 对这些过程的输入使用该请求的 Request-URI；否则，这些过程作用于请求中第一个 Route 头字段值（若存在），若不存在 Route 头字段，则作用于请求的 Request-URI。这些过程产生一组有序的地址、端口和传输方式，供逐一尝试。无论以哪个 URI 作为 [4] 的过程的输入，只要 Request-URI 指定的是 SIPS 资源，UAC MUST 把输入 URI 视为 SIPS URI 来遵循 [4] 的过程。

本地策略 MAY 指定一组备选目的地供尝试。如果 Request-URI 包含 SIPS URI，则任何备选目的地 MUST 使用 TLS 联系。除此之外，若请求不含 Route 头字段，对备选目的地没有其他限制。这提供了一种简单的方式，可以替代预先存在的路由集来指定出站代理。不过，这种配置出站代理的方式并不被推荐（NOT RECOMMENDED）；应改用只含一个 URI 的预先存在的路由集。如果请求包含 Route 头字段，则该请求 SHOULD 被发送到由最上面的 Route 值推导出的位置，但也 MAY 被发送到 UA 确信会遵守本文档（而不是 RFC 2543）中 Route 与 Request-URI 策略的任何服务器。特别是，配置了出站代理的 UAC SHOULD 尝试把请求发送到第一个 Route 头字段值所指示的位置，而不是采用把所有消息都发给出站代理的策略。

这样可以保证：不添加 Record-Route 头字段值的出站代理会退出后续请求的路径。它还使无法解析第一个 Route URI 的端点可以把这项任务委托给出站代理。

UAC SHOULD 遵循 [4] 中为有状态元素定义的过程，逐一尝试每个地址，直到联系上某个服务器。每次尝试都构成一个新事务，因此各自携带一个不同的最顶层 Via 头字段值（带新的 branch 参数）。此外，Via 头字段中的传输方式取值按为目标服务器确定的传输方式设置。

<a id="sec-8.1.3"></a>

#### 8.1.3 处理响应

响应先由传输层处理，然后上交事务层。事务层执行自己的处理，再把响应上交 TU。TU 中绝大部分响应处理是特定于方法的，但也有一些与方法无关的通用行为。

<a id="sec-8.1.3.1"></a>

##### 8.1.3.1 事务层错误

在某些情况下，事务层返回的并不是 SIP 消息，而是事务层错误。当事务层报告超时错误时，MUST 视同收到了 408 (Request Timeout) 状态码。如果传输层报告了致命的传输错误（通常由于 UDP 中的致命 ICMP 错误或 TCP 中的连接失败），该情况 MUST 视同 503 (Service Unavailable) 状态码处理。

<a id="sec-8.1.3.2"></a>

##### 8.1.3.2 无法识别的响应

UAC MUST 把任何它无法识别的最终响应视为等同于该类别中的 x00 响应码，并且 MUST 能够处理所有类别的 x00 响应码。例如，如果 UAC 收到一个无法识别的响应码 431，它可以安全地假定自己的请求存在问题，并按收到 400 (Bad Request) 响应码来处理。对于任何不是 100 且未被其识别的临时响应，UAC MUST 视同 183 (Session Progress) 处理。UAC MUST 能够处理 100 和 183 响应。

<a id="sec-8.1.3.3"></a>

##### 8.1.3.3 Via

如果响应中存在多于一个 Via 头字段值，UAC SHOULD 丢弃该消息。

在请求发起方之前出现额外的 Via 头字段值，说明消息被错误路由，或者可能已损坏。

<a id="sec-8.1.3.4"></a>

##### 8.1.3.4 处理 3xx 响应

收到重定向响应（例如 301 状态码）后，客户端 SHOULD 使用 Contact 头字段中的 URI，基于被重定向的请求构造一个或多个新请求。这一过程类似于代理对 3xx 类响应进行递归，详见第 16.5 节和第 16.6 节。客户端从一个初始目标集开始，其中恰好包含一个 URI，即原请求的 Request-URI。如果客户端希望基于对该请求的 3xx 类响应构造新请求，它就把待尝试的 URI 放入目标集。在本规范的限制范围内，客户端可以自行选择把哪些 Contact URI 放入目标集。与代理递归一样，处理 3xx 类响应的客户端 MUST NOT 把任何给定的 URI 多次加入目标集。如果原请求的 Request-URI 是 SIPS URI，客户端 MAY 选择递归到非 SIPS URI，但 SHOULD 把重定向到不安全 URI 的情况告知用户。

任何新请求自身也可能收到 3xx 响应，其中把原 URI 作为联系地址。两个位置可以被配置为互相重定向。把任何给定 URI 只放入目标集一次，可以防止无限的重定向环路。

随着目标集的增长，客户端 MAY 以任意次序向其中的 URI 生成新请求。一种常见机制是按 Contact 头字段值中的 "q" 参数对集合排序。对其中 URI 的请求可以串行或并行生成。一种做法是按 q 值递减的顺序串行处理各组，并并行处理每个 q 值组内的 URI；另一种是只按 q 值递减顺序串行处理，在 q 值相同的联系地址之间任意选择。

如果联系列表中的某个地址导致失败（失败的定义见下一段），元素就转向列表中的下一个地址，直到列表用尽。如果列表已用尽，则该请求失败。

失败 SHOULD 通过失败响应码（大于 399 的响应码）来检测；对于网络错误，客户端事务会把任何传输层故障报告给事务用户。注意，某些响应码（详见第 8.1.3.5 节）表明请求可以重试；被重新尝试的请求不应视为失败。

当收到对某个联系地址的失败时，客户端 SHOULD 尝试下一个联系地址。这将涉及创建一个新的客户端事务来投递新的请求。

为了基于 3xx 响应中的某个联系地址创建请求，UAC MUST 把目标集中的整个 URI 复制到 Request-URI 中，但 "method-param" 和 "header" 这两个 URI 参数除外（这两个参数的定义见第 19.1.1 节）。它使用 "header" 参数为新请求创建头字段值，并按照第 19.1.5 节的准则覆盖与被重定向请求相关联的头字段值。

注意，在某些情况下，通过联系地址传达的头字段可以改为追加到原被重定向请求中已有的请求头字段之后。一般规则是：如果该头字段可以接受逗号分隔的值列表，则新的头字段值 MAY 追加到原被重定向请求中已有的取值之后；如果该头字段不接受多个值，则原被重定向请求中的取值 MAY 被联系地址中所传达的头字段值覆盖。例如，如果返回的联系地址具有如下取值：

sip:user@host?Subject=foo&Call-Info=`<http://www.foo.com>`

那么原被重定向请求中的任何 Subject 头字段都会被覆盖，而该 HTTP URL 只是追加到已有的 Call-Info 头字段值之后。

建议（RECOMMENDED）UAC 复用原被重定向请求中所使用的 To、From 和 Call-ID，但 UAC 也可以选择为新请求更新 Call-ID 头字段值，等等。

最后，新请求构造完成后，它使用一个新的客户端事务发送，因此在最顶层 Via 字段中 MUST 具有新的 branch ID，如第 8.1.1.7 节所述。

在其他所有方面，收到重定向响应后发送的请求 SHOULD 复用原请求的头字段与消息体。

在某些情况下，Contact 头字段值可以在 UAC 处临时或永久缓存，这取决于所收到的状态码以及是否存在过期时间间隔；见第 21.3.2 节和第 21.3.3 节。

<a id="sec-8.1.3.5"></a>

##### 8.1.3.5 处理 4xx 响应

某些 4xx 响应码要求特定的 UA 处理，且与方法无关。

如果收到 401 (Unauthorized) 或 407 (Proxy Authentication Required) 响应，UAC SHOULD 遵循第 22.2 节和第 22.3 节的授权过程，携带凭据重试该请求。

如果收到 413 (Request Entity Too Large) 响应（第 21.4.11 节），说明请求所携带的消息体超出了 UAS 愿意接受的长度。如果可能，UAC SHOULD 重试该请求，或者省略消息体，或者改用更短的消息体。

如果收到 415 (Unsupported Media Type) 响应（第 21.4.13 节），说明请求所包含的媒体类型不被 UAS 支持。UAC SHOULD 重试发送该请求，此次只使用响应中 Accept 头字段所列的类型、响应中 Accept-Encoding 头字段所列的编码，以及响应中 Accept-Language 所列的语言。

如果收到 416 (Unsupported URI Scheme) 响应（第 21.4.14 节），说明 Request-URI 使用了服务器不支持的 URI 方案。客户端 SHOULD 重试该请求，此次改用 SIP URI。

<a id="upd-RFC5630-8-1-3-5"></a>

> **【更新块 RFC5630-8.1.3.5】**
>
> - **依据**：RFC 5630 附录 A
> - **对象**：RFC 3261 §8.1.3.5 第5段末句
> - **类型**：替换 (§8.1.3.5 第5段最后一句)
> - **说明**：收到 416 时，若原 Request-URI 为 SIPS，则不得自动重试。
>
> ---
>
> **[原文末句]**
>
> ```text
> The client SHOULD retry the request, this time, using a SIP URI.
> ```
>
> **[更新为]**
>
> ```text
> The client SHOULD retry the request, this time, using a SIP URI
> unless the original Request-URI used a SIPS scheme, in which case
> the client MUST NOT retry the request automatically.
> ```

如果收到 420 (Bad Extension) 响应（第 21.4.15 节），说明请求中的 Require 或 Proxy-Require 头字段列出了某个代理或 UAS 不支持的特性所对应的 option-tag。UAC SHOULD 重试该请求，此次省略响应中 Unsupported 头字段所列的任何扩展。

在上述所有情况下，重试请求的方式是创建经过相应修改的新请求。这个新请求构成一个新事务，SHOULD 具有与原请求相同的 Call-ID、To 和 From，但 CSeq 应包含一个比原来大 1 的新序号。

对于其他 4xx 响应（包括尚未定义的响应），能否重试取决于所用的方法与具体场景。

<a id="sec-8.2"></a>

### 8.2 UAS 行为

UAS 处理对话外的请求时，遵循一组与方法无关的处理规则。第 12 节给出了 UAS 如何判断请求是在对话内还是对话外的指引。

注意，请求处理是原子的。如果请求被接受，所有与其相关的状态变化 MUST 都被执行；如果请求被拒绝，所有状态变化都 MUST NOT 被执行。

UAS SHOULD 按本节下述步骤的顺序处理请求（即先认证，然后检查方法、头字段，依此类推直至本节末尾）。

<a id="sec-8.2.1"></a>

#### 8.2.1 方法检查

请求通过认证（或跳过了认证）之后，UAS MUST 检查请求的方法。如果 UAS 能够识别但不支持某个请求的方法，它 MUST 生成 405 (Method Not Allowed) 响应。生成响应的过程在第 8.2.6 节描述。UAS 还 MUST 在 405 (Method Not Allowed) 响应中添加 Allow 头字段。Allow 头字段 MUST 列出生成该消息的 UAS 所支持的方法集合。Allow 头字段在第 20.5 节介绍。

如果该方法是服务器所支持的，则继续处理。

<a id="sec-8.2.2"></a>

#### 8.2.2 头字段检查

如果 UAS 不理解请求中的某个头字段（即该头字段在本规范或任何它所支持的扩展中都未定义），服务器 MUST 忽略该头字段并继续处理该消息。对于处理请求所不需要的畸形头字段，UAS SHOULD 予以忽略。

<a id="sec-8.2.2.1"></a>

##### 8.2.2.1 To 与 Request-URI

To 头字段指明由 From 字段所标识的用户所指定的请求最初接收者。由于呼叫前转或其他代理操作，该最初接收者可能并不是处理该请求的 UAS，也可能正是它。当 To 头字段不是 UAS 自身的标识时，UAS MAY 施加它想要的任何策略来决定是否接受请求。不过，即使 To 头字段中的 URI 方案不被识别（例如 tel: URI），或者 To 头字段并未指向本 UAS 已知的或当前的用户，也建议（RECOMMENDED）UAS 接受请求。另一方面，如果 UAS 决定拒绝该请求，它 SHOULD 生成一个 403 (Forbidden) 状态码的响应并交给服务器事务以发送出去。

然而，Request-URI 标识的是要处理该请求的 UAS。如果 Request-URI 使用的方案不被该 UAS 支持，它 SHOULD 以 416 (Unsupported URI Scheme) 响应拒绝请求。如果 Request-URI 并未标识出该 UAS 愿意为之接受请求的地址，它 SHOULD 以 404 (Not Found) 响应拒绝请求。通常，使用 REGISTER 方法把其地址记录绑定到某个特定联系地址的 UA，会收到 Request-URI 恰好等于该联系地址的请求。收到的 Request-URI 的其他可能来源包括：该 UA 所发送的、用于建立或刷新对话的请求与响应中的 Contact 头字段。

<a id="sec-8.2.2.2"></a>

##### 8.2.2.2 合并请求

如果请求的 To 头字段中没有 tag，UAS 核心 MUST 将请求与正在进行的事务进行比对。如果 From tag、Call-ID 和 CSeq 与某个正在进行的事务所关联的值完全一致，但该请求与该事务并不匹配（依据第 17.2.3 节的匹配规则），则 UAS 核心 SHOULD 生成 482 (Loop Detected) 响应并交给服务器事务。

同一个请求沿不同路径多次到达该 UAS，最可能的原因是分叉。UAS 处理收到的第一个这类请求，对其余请求则以 482 (Loop Detected) 应答。

<a id="sec-8.2.2.3"></a>

##### 8.2.2.3 Require

假定 UAS 认定自己是处理该请求的恰当元素，它便检查 Require 头字段（若存在）。

UAC 用 Require 头字段告知 UAS：为了正确处理该请求，UAC 期望 UAS 支持哪些 SIP 扩展。其格式在第 20.32 节描述。如果 UAS 不理解 Require 头字段中列出的某个 option-tag，它 MUST 通过生成状态码为 420 (Bad Extension) 的响应来作答。UAS MUST 添加一个 Unsupported 头字段，并在其中列出它不理解的、出现在该请求 Require 头字段中的那些选项。

注意，Require 和 Proxy-Require MUST NOT 用于 SIP CANCEL 请求，也不能用于对非 2xx 响应所发送的 ACK 请求。如果这些请求中出现这些头字段，它们 MUST 被忽略。

对 2xx 响应所发送的 ACK 请求 MUST 只包含初始请求中出现过的 Require 和 Proxy-Require 取值。

示例：

```text
UAC->UAS:   INVITE sip:watson@bell-telephone.com SIP/2.0
            Require: 100rel
```

```text
UAS->UAC:   SIP/2.0 420 Bad Extension
            Unsupported: 100rel
```

这一行为保证：当双方都理解所有选项时，客户端与服务器之间的交互不会带来额外时延；只有在选项不被理解时才会放慢（如上例所示）。对于配合良好的客户端—服务器对，交互会迅速进行，省去了协商机制通常需要的一个往返。此外，它还消除了当客户端要求服务器并不理解的特性时的歧义。有些特性（例如呼叫处理字段）只与终端系统有关。

<a id="sec-8.2.3"></a>

#### 8.2.3 内容处理

假定 UAS 理解客户端所要求的任何扩展，UAS 便检查消息体以及描述消息体的头字段。如果存在某些体部，其类型（由 Content-Type 指明）、语言（由 Content-Language 指明）或编码（由 Content-Encoding 指明）不被理解，且该体部不是可选的（由 Content-Disposition 头字段指明），则 UAS MUST 以 415 (Unsupported Media Type) 响应拒绝该请求。如果请求所包含的体部类型不被 UAS 支持，该响应 MUST 包含一个 Accept 头字段，列出 UAS 所理解的所有类型；如果请求包含 UAS 不理解的编码，响应 MUST 包含 Accept-Encoding 头字段，列出 UAS 所理解的编码；如果请求所包含的语言不被 UAS 理解，响应 MUST 包含 Accept-Language 头字段，指明 UAS 所理解的语言。除这些检查之外，消息体处理还取决于所用的方法与类型。关于内容相关头字段的处理，详见第 7.4 节以及第 20.11 节至第 20.15 节。

<a id="sec-8.2.4"></a>

#### 8.2.4 应用扩展

如果 UAS 希望在生成响应时应用某个扩展，则除非请求的 Supported 头字段表明支持该扩展，否则 MUST NOT 应用。如果希望的扩展不被支持，服务器 SHOULD 只依基础（baseline）SIP 以及客户端所支持的其他扩展来处理。在极少数情况下，如果没有该扩展服务器就无法处理请求，服务器 MAY 发送 421 (Extension Required) 响应。该响应表明：若不支持某个特定扩展，就无法生成正确的响应。所需的扩展 MUST 被列入该响应的 Require 头字段。这种行为并不被推荐（NOT RECOMMENDED），因为它通常会破坏互操作性。

应用于非 421 响应的任何扩展 MUST 列在响应所包含的 Require 头字段中。当然，服务器 MUST NOT 应用未在请求的 Supported 头字段中列出的扩展。因此，响应中的 Require 头字段只会包含标准跟踪 RFC 中定义的选项标签。

<a id="sec-8.2.5"></a>

#### 8.2.5 处理请求

假定前面各小节中的所有检查均已通过，UAS 的处理就变为特定于方法的。第 10 节涵盖 REGISTER 请求，第 11 节涵盖 OPTIONS 请求，第 13 节涵盖 INVITE 请求，第 15 节涵盖 BYE 请求。

<a id="sec-8.2.6"></a>

#### 8.2.6 生成响应

当 UAS 希望为某个请求构造响应时，它遵循以下各小节详述的通用过程。此外，还可能要求针对具体响应码的附加行为，这些行为本节未作详述。

一旦与创建响应相关的所有过程都已完成，UAS 就把该响应交还给当初把请求交给它的那个服务器事务。

<a id="sec-8.2.6.1"></a>

##### 8.2.6.1 发送临时响应

关于生成响应，有一条基本上与方法无关的准则：UAS SHOULD NOT 对非 INVITE 请求发出临时响应，而应尽快对非 INVITE 请求生成最终响应。

生成 100 (Trying) 响应时，请求中出现的任何 Timestamp 头字段 MUST 被复制到该 100 (Trying) 响应中。如果生成响应存在延迟，UAS SHOULD 在响应的 Timestamp 取值中加入一个延迟值。该取值 MUST 包含发送响应的时间与收到请求的时间之差，以秒计。

<a id="sec-8.2.6.2"></a>

##### 8.2.6.2 头字段与 tag

响应的 From 字段 MUST 与请求的 From 头字段相同。响应的 Call-ID 头字段 MUST 与请求的 Call-ID 头字段相同。响应的 CSeq 头字段 MUST 与请求的 CSeq 字段相同。响应中的 Via 头字段值 MUST 与请求中的 Via 头字段值相同，并且 MUST 保持相同的顺序。

如果请求的 To 头字段中带有 tag，则响应中的 To 头字段 MUST 与请求相同。但如果请求的 To 头字段不含 tag，则响应中 To 头字段里的 URI MUST 与请求中 To 头字段里的 URI 相同；此外，UAS MUST 在响应的 To 头字段中添加一个 tag（100 (Trying) 响应除外，响应中 MAY 存在 tag）。这个 tag 用于标识作出应答的 UAS，并可能成为对话 ID 的组成部分。对该请求的所有响应，无论最终响应还是临时响应（同样 100 (Trying) 除外），MUST 使用相同的 tag。生成 tag 的过程在第 19.3 节定义。

<a id="sec-8.2.7"></a>

#### 8.2.7 无状态 UAS 行为

无状态 UAS 是不维护事务状态的 UAS。它照常应答请求，但丢弃通常 UAS 在发出响应后会保留的任何状态。如果无状态 UAS 收到某个请求的重传，它重新生成响应并重新发送，就好像在应答该请求的第一次出现一样。只有当该方法在请求相同时请求处理总能得到相同的响应时，UAS 才可能是无状态的；例如，这就排除了无状态注册服务器。无状态 UAS 不使用事务层；它们直接从传输层接收请求，并直接把响应发送给传输层。

无状态 UAS 这一角色主要用来处理那些对其发出质询响应的未认证请求。如果未认证请求按有状态方式处理，那么恶意的未认证请求洪泛就会产生大量的事务状态，可能拖慢甚至完全停止 UAS 中的呼叫处理，实际上形成一种拒绝服务状态；更多信息见第 26.1.5 节。

无状态 UAS 最重要的行为如下：

- 无状态 UAS MUST NOT 发送临时（1xx）响应。

- 无状态 UAS MUST NOT 重传响应。

- 无状态 UAS MUST 忽略 ACK 请求。

- 无状态 UAS MUST 忽略 CANCEL 请求。

- 必须（MUST）以无状态方式为响应生成 To 头字段的 tag——即以对同一请求始终生成相同 tag 的方式。tag 构造的相关信息见第 19.3 节。

在其他所有方面，无状态 UAS 的行为与有状态 UAS 相同。对每一个新请求，UAS 可以选择以有状态模式或无状态模式运行。

<a id="sec-8.3"></a>

### 8.3 重定向服务器

在某些体系结构中，借助重定向来减轻负责路由请求的代理服务器的处理负载，并提高信令路径的健壮性，可能是有益的。

重定向使服务器能够把请求的路由信息放在响应中推回给客户端，从而使自己退出该事务后续的消息往来，同时仍有助于定位请求的目标。当请求的发起方收到重定向后，它将基于所收到的 URI 发送新的请求。通过把 URI 从网络核心传播到网络边缘，重定向可以带来可观的网络可扩展性。

重定向服务器在逻辑上由服务器事务层和一个能够访问某种位置服务的事务用户构成（关于注册服务器与位置服务的更多内容见第 10 节）。该位置服务实际上是一个数据库，其中保存着单个 URI 与一组（一个或多个）可找到该 URI 目标的备选位置之间的映射。

重定向服务器自身不发出任何 SIP 请求。收到除 CANCEL 以外的请求后，服务器要么拒绝该请求，要么从位置服务中收集备选位置列表并返回一个 3xx 类的最终响应。对于格式正确的 CANCEL 请求，它 SHOULD 返回 2xx 响应。该响应终止该 SIP 事务。重定向服务器为整个 SIP 事务维护事务状态。检测重定向服务器之间的转发环路是客户端的责任。

当重定向服务器对请求返回 3xx 响应时，它把（一个或多个）备选位置列表填入 Contact 头字段。还可以为 Contact 头字段值提供 "expires" 参数，以指明该 Contact 数据的有效期。

Contact 头字段包含给出可尝试的新位置或用户名的 URI，或者只是指定附加的传输参数。301 (Moved Permanently) 或 302 (Moved Temporarily) 响应也可以给出与初始请求所指向的相同位置和用户名，但指定附加的传输参数，例如可尝试的其他服务器或多播地址，或把 SIP 传输由 UDP 改为 TCP（反之亦然）。

不过，重定向服务器 MUST NOT 把请求重定向到与 Request-URI 相同的 URI；相反，只要该 URI 并不指向它自身，服务器 MAY 把请求代理到该目的 URI，或者 MAY 以 404 拒绝它。

如果客户端使用了出站代理，而该代理实际上对请求进行重定向，那么就可能出现无限重定向环路。

注意，Contact 头字段值也可以引用与最初所呼叫的资源不同的资源。例如，连通到 PSTN 网关的 SIP 呼叫可能需要播放一条特别的提示通知，例如“您所拨打的号码已更改”。

响应的 Contact 头字段可以包含任何合适的、表明可联系到被叫方的 URI，并不限于 SIP URI。例如，它可以包含电话、传真或 irc（若已定义）的 URI，或者 mailto:（RFC 2368 [32]）URL。第 26.4.4 节讨论把 SIPS URI 重定向到非 SIPS URI 的影响与限制。

Contact 头字段值的 "expires" 参数指明该 URI 的有效期。该参数取值是一个以秒计的数字。如果未提供该参数，则由 Expires 头字段的取值决定该 URI 的有效期。畸形的取值 SHOULD 按等同于 3600 处理。

这提供了适度水平的、与 RFC 2543 的向后兼容，后者允许在该头字段中使用绝对时间。如果收到绝对时间，它将被视为畸形，然后默认按 3600 处理。

重定向服务器 MUST 忽略不理解的特性（包括无法识别的头字段、Require 中任何未知的选项标签，甚至未知的方法名），并继续对所涉请求进行重定向。

<a id="sec-9"></a>

## 9 取消请求

上一节讨论了 UA 在生成请求以及处理所有方法的请求的响应时的一般行为。本节讨论一种通用方法，称为 CANCEL。

CANCEL 请求，顾名思义，用于取消客户端先前发出的某个请求。具体而言，它请求 UAS 停止处理该请求，并对该请求生成一个错误响应。对于 UAS 已经给出最终响应的请求，CANCEL 没有作用。因此，CANCEL 最有用的场合是那些服务器可能需要较长时间才能响应的请求。出于这一原因，CANCEL 最适合用于 INVITE 请求，因为 INVITE 可能需要较长时间才能生成响应。在这种用法中，收到针对某个 INVITE 的 CANCEL 请求但尚未发出最终响应的 UAS 将“停止振铃”，然后以特定的错误响应（487）应答该 INVITE。

CANCEL 请求既可以由代理构造并发送，也可以由用户代理客户端构造并发送。第 15 节讨论 UAC 在什么条件下会取消一个 INVITE 请求，第 16.10 节讨论代理对 CANCEL 的使用。

有状态代理对 CANCEL 作出应答，而不是简单地转发它从下游元素收到的响应。因此，CANCEL 被称为“逐跳”（hop-by-hop）请求，因为在每一个有状态代理上都要对它作出应答。

<a id="sec-9.1"></a>

### 9.1 客户端行为

CANCEL 请求 SHOULD NOT 用于取消除 INVITE 以外的请求。

由于除 INVITE 以外的请求都会被立即应答，对非 INVITE 请求发送 CANCEL 总是会造成竞态条件。

构造 CANCEL 请求使用以下过程。CANCEL 请求中的 Request-URI、Call-ID、To、CSeq 的数字部分以及 From 头字段 MUST 与被取消请求中的对应字段完全相同，包括各 tag。由客户端构造的 CANCEL MUST 只有一个 Via 头字段值，且与被取消请求中最顶层的 Via 值相同。对这些头字段使用相同的取值，可以使 CANCEL 与被它取消的请求相匹配（第 9.2 节说明这种匹配如何发生）。不过，CSeq 头字段的方法部分 MUST 取值为 CANCEL。这样它才能被当作一个独立的事务来标识和处理（见第 17 节）。

如果被取消的请求包含 Route 头字段，则 CANCEL 请求 MUST 包含该 Route 头字段的各值。

这是必要的，以便无状态代理能够正确地路由 CANCEL 请求。

CANCEL 请求 MUST NOT 包含任何 Require 或 Proxy-Require 头字段。

CANCEL 构造完成后，客户端 SHOULD 检查它是否已为被取消的请求（以下称为“原请求”）收到过任何响应（临时或最终）。

如果尚未收到临时响应，则 MUST NOT 发送 CANCEL 请求；客户端 MUST 等待临时响应到达之后再发送该请求。如果原请求已经产生了最终响应，则 CANCEL SHOULD NOT 被发送，因为它实际上不会产生任何效果——CANCEL 对已经产生最终响应的请求没有作用。当客户端决定发送 CANCEL 时，它为 CANCEL 创建一个客户端事务，并把 CANCEL 请求连同目的地址、端口和传输方式交给它。CANCEL 的目的地址、端口和传输方式 MUST 与发送原请求时所使用的完全相同。

如果允许在尚未收到前一个请求的响应之前就发送 CANCEL，服务器就可能先收到 CANCEL 再收到原请求。

注意，与原请求对应的事务和 CANCEL 事务将各自独立地完成。不过，正在取消某个请求的 UAC 不能指望收到针对原请求的 487 (Request Terminated) 响应，因为符合 RFC 2543 的 UAS 不会生成这样的响应。如果在 64\*T1 秒（T1 在第 17.1.1.1 节定义）内原请求仍无最终响应，客户端 SHOULD 认为原事务已被取消，并 SHOULD 销毁处理该原请求的客户端事务。

<a id="sec-9.2"></a>

### 9.2 服务器行为

CANCEL 方法请求服务器侧的 TU 取消一个尚未完成的事务。TU 确定要取消哪个事务的方式是：取出该 CANCEL 请求，假定其请求方法为 CANCEL 或 ACK 之外的任何方法，然后应用第 17.2.3 节的事务匹配过程。匹配到的事务就是要取消的事务。

服务器处理 CANCEL 请求的方式取决于服务器的类型。无状态代理会转发它；有状态代理可能对它作出应答，并自己生成若干 CANCEL 请求；UAS 会对它作出应答。代理对 CANCEL 的处理见第 16.10 节。

UAS 首先按第 8.2 节所述的一般 UAS 处理对 CANCEL 请求进行处理。不过，由于 CANCEL 请求是逐跳的、不能重新提交，服务器无法对其提出质询以要求它在 Authorization 头字段中携带正确的凭据。另需注意，CANCEL 请求不包含 Require 头字段。

如果 UAS 按上述过程未找到与该 CANCEL 匹配的事务，它 SHOULD 以 481 (Call Leg/Transaction Does Not Exist) 应答该 CANCEL。如果原请求的事务仍然存在，则 UAS 收到 CANCEL 请求时的行为取决于它是否已针对原请求发送了最终响应。如果已经发送，则 CANCEL 请求对原请求的处理没有影响，对任何会话状态没有影响，对已生成的针对原请求的响应也没有影响。如果 UAS 尚未针对原请求发出最终响应，其行为取决于原请求的方法：如果原请求是 INVITE，UAS SHOULD 立即以 487 (Request Terminated) 应答该 INVITE。对本规范所定义的其他任何方法，CANCEL 请求对其事务处理都没有影响。

无论原请求是何种方法，只要 CANCEL 匹配到了某个已存在的事务，UAS 就自己以 200 (OK) 响应应答该 CANCEL 请求。该响应按第 8.2.6 节所述过程构造，其中要注意：对 CANCEL 的响应的 To tag 与原请求的响应的 To tag SHOULD 相同。对 CANCEL 的响应交给服务器事务发送。

<a id="sec-10"></a>

## 10 注册

<a id="sec-10.1"></a>

### 10.1 概述

SIP 提供发现能力。如果用户想与另一个用户发起会话，SIP 必须发现目的用户当前可达的主机。这个发现过程通常由代理服务器、重定向服务器等 SIP 网络元素完成：这些元素负责接收请求，根据对用户位置的了解确定把请求发往何处，然后将其发送到那里。为此，SIP 网络元素会查询一种称为位置服务的抽象服务，它提供某个特定域的地址绑定。这些地址绑定把入向的 SIP 或 SIPS URI（例如 sip:bob@biloxi.com）映射到一个或多个在某种意义上“更接近”目标用户的 URI（例如 sip:bob@engineering.biloxi.com）。最终，代理会查询位置服务，把收到的 URI 映射到目标接收者当前所在的一个或多个用户代理。

注册在位置服务中为某个特定域创建绑定，把地址记录（address-of-record）URI 与一个或多个联系地址关联起来。这样，当该域的代理收到 Request-URI 与该地址记录匹配的请求时，代理就会把请求转发到注册在该地址记录下的各联系地址。一般来说，只有在对某个地址记录的请求会被路由到某个域时，才有意义在该域的位置服务中注册这个地址记录。在多数情况下，这意味着注册所用的域需要与地址记录 URI 中的域一致。

位置服务中内容的建立方式有很多种。一种是通过管理手段建立：在上面的例子中，通过访问公司数据库，可知 Bob 是工程部门的成员。不过，SIP 为 UA 提供了一种显式创建绑定的机制，这种机制称为注册。

注册就是把 REGISTER 请求发送给一种特殊类型的 UAS，称为注册服务器（registrar）。注册服务器充当某个域的位置服务的前端，根据 REGISTER 请求的内容读写其中的映射。随后，负责为该域路由请求的代理服务器通常会查询这个位置服务。

图 2 给出了整个注册过程的示意。注意，注册服务器与代理服务器是逻辑角色，在网络中可由同一台设备扮演；为清晰起见，图中把两者分开表示。另请注意，如果 UA 与注册服务器是两个分离的元素，UA 可以通过代理服务器向注册服务器发送请求。

SIP 不强制规定实现位置服务的特定机制。唯一的要求是：某个域的注册服务器 MUST 能够向位置服务读写数据，而该域的代理或重定向服务器 MUST 能够读取同样的数据。注册服务器 MAY 与同一域的某个 SIP 代理服务器位于同一处。

<a id="sec-10.2"></a>

### 10.2 构造 REGISTER 请求

REGISTER 请求用于添加、移除和查询绑定。REGISTER 请求可以在一个地址记录与一个或多个联系地址之间添加新的绑定。代表某个地址记录的注册可以由经适当授权的第三方执行。客户端也可以移除先前的绑定，或通过查询确定某个地址记录当前存在哪些绑定。

除另有说明外，REGISTER 请求的构造以及发送 REGISTER 请求的客户端的行为，与第 8.1 节和第 17.1 节所述的通用 UAC 行为相同。

REGISTER 请求不建立对话。UAC MAY 依据第 8.1 节所述的预先存在的路由集，在 REGISTER 请求中包含 Route 头字段。Record-Route 头字段在 REGISTER 请求或响应中没有意义，若出现则 MUST 被忽略。特别是，UAC MUST NOT 根据对某个 REGISTER 请求的任何响应中是否存在 Record-Route 头字段来创建新的路由集。

除 Contact 之外，下列头字段 MUST 包含在 REGISTER 请求中；Contact 头字段 MAY 被包含：

Request-URI：Request-URI 给出注册所针对的位置服务所在域的名字（例如 "sip:chicago.com"）。SIP URI 中的 "userinfo" 部分和 "@" 部分 MUST NOT 出现。

To：To 头字段包含要创建、查询或修改的注册所对应的地址记录。To 头字段与 Request-URI 字段通常不同，因为前者包含用户名。该地址记录 MUST 是一个 SIP URI 或 SIPS URI。

From：From 头字段包含负责本次注册者的地址记录。除非该请求是第三方注册，否则其取值与 To 头字段相同。

Call-ID：对发往某个特定注册服务器的注册，来自某个 UAC 的所有注册 SHOULD 使用相同的 Call-ID 头字段值。

```text
If the same client were to use different Call-ID values, a
registrar could not detect whether a delayed REGISTER request
might have arrived out of order.
```

CSeq：CSeq 取值保证 REGISTER 请求的正确排序。对具有相同 Call-ID 的每一个 REGISTER 请求，UA MUST 把 CSeq 取值加一。

Contact：REGISTER 请求 MAY 包含一个 Contact 头字段，其中带有零个或多个取值为地址绑定的值。

在收到注册服务器对前一个注册的最终响应之前，或者前一个 REGISTER 请求超时之前，UA MUST NOT 发送新的注册（即包含新的 Contact 头字段值，而非重传）。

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
```

```text
Figure 2: REGISTER example
```

以下 Contact 头部参数在 REGISTER 请求中具有特殊含义：

action：来自 RFC 2543 的 "action" 参数已被废弃。UAC SHOULD NOT 使用 "action" 参数。

expires："expires" 参数指明 UA 希望该绑定有效多长时间，其取值是一个以秒计的数字。如果未提供该参数，则改用 Expires 头字段的取值。实现 MAY 把大于 2\*\*32-1（4294967295 秒，约 136 年）的取值视为等同于 2\*\*32-1。畸形的取值 SHOULD 按等同于 3600 处理。

<a id="sec-10.2.1"></a>

#### 10.2.1 添加绑定

发往注册服务器的 REGISTER 请求包含联系地址，即对该地址记录的 SIP 请求应被转发到的地址。地址记录包含在 REGISTER 请求的 To 头字段中。

请求的 Contact 头字段值通常由标识具体 SIP 端点的 SIP 或 SIPS URI 组成（例如 "sip:carol@cube2214a.chicago.com"），但它们 MAY 使用任何 URI 方案。例如，SIP UA 可以选择把电话号码（使用 tel URL，RFC 2806 [9]）或电子邮件地址（使用 mailto URL，RFC 2368 [32]）注册为某个地址记录的 Contact。

例如，地址记录为 "sip:carol@chicago.com" 的 Carol 会向 chicago.com 域的 SIP 注册服务器注册。随后，chicago.com 域的代理服务器就会使用她的注册信息，把对 Carol 地址记录的请求路由到她的 SIP 端点。

客户端在某注册服务器上建立绑定后，MAY 根据需要在后续注册中发送新的绑定或对已有绑定的修改。对 REGISTER 请求的 2xx 响应会在 Contact 头字段中给出该注册服务器上为该地址记录注册过的绑定的完整列表。

如果 REGISTER 请求中 To 头字段里的地址记录是 SIPS URI，则请求中的任何 Contact 头字段值 SHOULD 也是 SIPS URI。只有当联系地址所代表的资源的安全性由其他方式保证时，客户端才应在 SIPS 地址记录下注册非 SIPS URI。这可能适用于调用 SIP 以外协议的 URI，或由 TLS 以外协议保护的 SIP 设备。

<a id="upd-RFC5626-4-6"></a>

> **【更新块 RFC5626-4/6】**
>
> - **依据**：RFC 5626
> - **对象**：RFC 3261 §10.2 注册 (Registration)
> - **类型**：补充(注册/流管理扩展)
> - **说明**：RFC 5626 定义 Outbound 机制：实例标识、reg-id、流绑定、保活与 430/439。
>
> ---
>
> **[要点]**
> - 绑定定义更新 (RFC 5626 §6)：Contact 中同时含 +sip.instance 与 reg-id 时，绑定 = AOR + instance-id + reg-id；注册商须保存 Contact URI、全部Contact 参数与 Path 值。
> - UA 在 REGISTER 的 Supported 中携带 "outbound" (选项标签)；Contact 携带+sip.instance 媒体特性标签/参数与 reg-id 参数 (RFC 5626 §4.2)。
> - 首跳不支持 outbound 时：若 REGISTER 含 reg-id 且 Supported 含 outbound，注册商回 439 (First Hop Lacks Outbound Support)；否则忽略 reg-id (§6)。
> - 边缘代理通过 Path 首值中的 "ob" URI 参数识别请求来自支持 outbound 的流。
> - 保活与故障检测 (§4.4)：CRLF (双 CRLF 作为 ping) 与 STUN 两种机制；代理侧保活 (§5.4)；失败时 TEARDOWN 并触发重注册/流恢复 (§4.5)。
> - 头字段 Flow-Timer (§11.1)：由支持 outbound 的服务器/代理在 2xx 响应中给出，指示 UA 发送保活的间隔。
> - 新响应码 430 (Flow Failed) 与 439，新选项标签 "outbound"，新 Contact参数 reg-id、URI 参数 ob —— 见 §21 更新块 [RFC5626-11.5/11.6]。

<a id="upd-RFC5630-10-2-1"></a>

> **【更新块 RFC5630-10.2.1】**
>
> - **依据**：RFC 5630 附录 A
> - **对象**：RFC 3261 §10.2.1 第5段
> - **类型**：替换 (§10.2.1 第5段)
> - **说明**：SIPS AOR 的注册，其所有 Contact 也必须是 SIPS URI (SHOULD → MUST)。
>
> ---
>
> **[更新后段落]**
>
> ```text
> If the Address of Record in the To header field of a REGISTER
> request is a SIPS URI, then the UAC MUST also include only SIPS
> URIs in any Contact header field value in the requests.
> ```
>
> [说明] 原文为 "... then any Contact header field values in the request SHOULD also be SIPS URIs ..." 并附带关于非 SIPS URI 的补充说明；RFC 5630 将其收紧为 MUST，且不再允许该补充说明。

注册不需要更新所有绑定。通常，UA 只更新自己的联系地址。

<a id="sec-10.2.1.1"></a>

##### 10.2.1.1 设置联系地址的过期时间间隔

客户端发送 REGISTER 请求时，MAY 建议一个过期时间间隔，表示客户端希望该注册有效多长时间。（如第 10.3 节所述，注册服务器根据其本地策略选择实际的时间间隔。）

客户端可以通过两种方式为绑定建议过期时间间隔：一是通过 Expires 头字段，二是通过 "expires" Contact 头部参数。当单个 REGISTER 请求中给出多于一个绑定时，后者允许按绑定逐一建议过期时间间隔；而前者为所有不含 "expires" 参数的 Contact 头字段值建议一个统一的过期时间间隔。

如果 REGISTER 中上述两种表达建议过期时间的方式都不存在，则客户端是在表示希望由服务器来选择。

<a id="sec-10.2.1.2"></a>

##### 10.2.1.2 联系地址之间的优先级

如果 REGISTER 请求中发送了多于一个 Contact，则注册的 UA 意图是把这些 Contact 头字段值中的所有 URI 与 To 字段中给出的地址记录关联起来。这个列表可以用 Contact 头字段中的 "q" 参数来划分优先级。"q" 参数表示某个特定 Contact 头字段值相对于该地址记录的其他绑定而言的相对优先级。第 16.6 节描述代理服务器如何使用这一优先级指示。

<a id="sec-10.2.2"></a>

#### 10.2.2 移除绑定

注册是软状态，若不刷新就会过期，但也可以显式移除。客户端可以按第 10.2.1 节所述设法影响注册服务器所选择的过期时间间隔。UA 在 REGISTER 请求中为该联系地址指定过期时间间隔为 "0"，即可请求立即移除该绑定。UA SHOULD 支持这种机制，以便在其过期时间间隔结束之前移除绑定。

REGISTER 专用的 Contact 头字段值 "\*" 适用于所有注册，但除非同时给出取值为 "0" 的 Expires 头字段，否则 MUST NOT 使用。

使用 "\*" 这个 Contact 头字段值，注册的 UA 无需知道各绑定的具体取值，就可以移除与某个地址记录关联的所有绑定。

<a id="sec-10.2.3"></a>

#### 10.2.3 获取绑定

对任何 REGISTER 请求的成功响应都包含现有绑定的完整列表，无论该请求是否包含 Contact 头字段。如果 REGISTER 请求中没有 Contact 头字段，则绑定列表保持不变。

<a id="sec-10.2.4"></a>

#### 10.2.4 刷新绑定

每个 UA 负责刷新它先前建立的绑定。UA SHOULD NOT 刷新由其他 UA 建立的绑定。

注册服务器的 200 (OK) 响应包含一组 Contact 字段，列出当前所有绑定。UA 使用第 19.1.4 节的比较规则逐一比对每个联系地址，判断该联系地址是否由自己创建。若是，则按 expires 参数（若不存在则按 Expires 字段取值）更新该绑定的过期时间间隔。随后，UA 在其过期时间间隔结束之前，为它的每个绑定发出 REGISTER 请求。它 MAY 把若干次更新合并到一个 REGISTER 请求中。

在一次启动周期（boot cycle）内，UA SHOULD 为其所有注册使用相同的 Call-ID。除非被重定向，注册刷新 SHOULD 被发送到与最初注册相同的网络地址。

<a id="sec-10.2.5"></a>

#### 10.2.5 设置内部时钟

如果 REGISTER 请求的响应包含 Date 头字段，客户端 MAY 利用该头字段获知当前时间，用以设置其内部时钟。

<a id="sec-10.2.6"></a>

#### 10.2.6 发现注册服务器

UA 可以用三种方式确定把注册发送到哪个地址：通过配置、使用地址记录，以及多播。UA 可以通过超出本规范范围的方式被配置一个注册服务器地址。如果没有已配置的注册服务器地址，UA SHOULD 把地址记录的主机部分用作 Request-URI，并使用常规的 SIP 服务器位置机制 [4] 把请求发往那里。例如，用户 "sip:carol@chicago.com" 的 UA 把 REGISTER 请求发往 "sip:chicago.com"。

最后，UA 还可以被配置为使用多播。多播注册发往众所周知的“所有 SIP 服务器”多播地址 "sip.mcast.net"（IPv4 下为 224.0.1.75）。目前还没有分配众所周知的 IPv6 多播地址；需要时会另行记录这样的分配。SIP UA MAY 监听该地址，借此获知其他本地用户的位置（见 [33]）；不过，它们不会响应该请求。

在某些环境中多播注册可能并不合适，例如多个企业共享同一个局域网时。

<a id="sec-10.2.7"></a>

#### 10.2.7 发送请求

REGISTER 方法构造完毕、消息的目的地确定之后，UAC 按第 8.1.2 节所述过程把 REGISTER 交给事务层。

如果由于 REGISTER 没有任何响应而由事务层返回超时错误，UAC SHOULD NOT 立即向同一注册服务器重新尝试注册。

立即重试也很可能再次超时。等待一段时间，让导致超时的条件得到纠正，可以减少网络上的不必要负载。本规范不规定具体的时间间隔。

<a id="sec-10.2.8"></a>

#### 10.2.8 错误响应

如果 UA 收到 423 (Interval Too Brief) 响应，它 MAY 在把 REGISTER 请求中所有联系地址的过期时间间隔改为大于或等于该 423 (Interval Too Brief) 响应中 Min-Expires 头字段内的过期时间间隔之后，重试该注册。

<a id="sec-10.3"></a>

### 10.3 处理 REGISTER 请求

注册服务器是一种 UAS，它应答 REGISTER 请求，并维护一张可被其管理域内的代理服务器和重定向服务器访问的绑定列表。注册服务器按第 8.2 节和第 17.2 节处理请求，但它只接受 REGISTER 请求。注册服务器 MUST NOT 生成 6xx 响应。

注册服务器 MAY 酌情重定向 REGISTER 请求。一种常见的用法是：监听多播接口的注册服务器用 302 (Moved Temporarily) 响应把多播 REGISTER 请求重定向到它自己的单播接口。

注册服务器 MUST 忽略 REGISTER 请求中包含的 Record-Route 头字段。注册服务器 MUST NOT 在对 REGISTER 请求的任何响应中包含 Record-Route 头字段。

注册服务器可能收到一个经过了某个代理的请求，而该代理把 REGISTER 当作未知请求处理，并添加了一个 Record-Route 头字段值。

注册服务器必须（例如通过配置）知道自己为哪些域维护绑定。REGISTER 请求 MUST 按注册服务器收到的顺序处理。REGISTER 请求还 MUST 以原子方式处理，即某个 REGISTER 请求要么被完整处理，要么完全不被处理。每条 REGISTER 消息 MUST 独立于任何其他注册或绑定变化来处理。

收到 REGISTER 请求时，注册服务器遵循以下步骤：

1. 注册服务器检查 Request-URI，判断自己是否可以访问该 Request-URI 所标识域的绑定。若不能访问，且该服务器同时充当代理服务器，则服务器 SHOULD 按第 16 节所述代理消息的一般行为把请求转发到所指向的域。

2. 为保证注册服务器支持任何必要的扩展，注册服务器 MUST 按第 8.2.2 节针对 UAS 所述的方式处理 Require 头字段值。

3. 注册服务器 SHOULD 对 UAC 进行认证。SIP 用户代理的认证机制在第 22 节描述。注册行为绝不覆盖 SIP 的通用认证框架。如果没有可用的认证机制，注册服务器 MAY 把 From 地址作为请求发起方所声明的身份。

4. 注册服务器 SHOULD 判断已认证用户是否有权修改该地址记录的注册。例如，注册服务器可以查询一个授权数据库，该数据库把用户名映射到该用户有权修改绑定的地址记录列表。如果已认证用户无权修改绑定，注册服务器 MUST 返回 403 (Forbidden) 并跳过其余步骤。

在支持第三方注册的体系结构中，一个实体可能负责更新与多个地址记录相关的注册。

5. 注册服务器从请求的 To 头字段中提取地址记录。如果该地址记录对 Request-URI 中的域无效，注册服务器 MUST 发送 404 (Not Found) 响应并跳过其余步骤。然后，该 URI MUST 被转换为规范形式：为此 MUST 移除所有 URI 参数（包括 user-param），并且任何被转义的字符 MUST 转换为未转义形式。其结果用作绑定列表的索引。

6. 注册服务器检查请求是否包含 Contact 头字段。若不包含，则跳到最后一个步骤。若 Contact 头字段存在，注册服务器检查是否存在一个取值为特殊值 "\*" 的 Contact 字段值以及一个 Expires 字段。如果请求还含有其他 Contact 字段，或过期时间不为零，则该请求无效，服务器 MUST 返回 400 (Invalid Request) 并跳过其余步骤。若不存在这种情况，注册服务器检查 Call-ID 是否与为每个绑定所存储的值一致：若不一致，它 MUST 移除该绑定；若一致，则仅当请求中的 CSeq 高于该绑定所存储的值时，它 MUST 移除该绑定；否则，该更新 MUST 被中止，请求失败。

7. 注册服务器接着依次处理 Contact 头字段中的每个联系地址。对于每个地址，它按如下方式确定过期时间间隔：

```text
-  If the field value has an "expires" parameter, that value
   MUST be taken as the requested expiration.
```

```text
-  If there is no such parameter, but the request has an
   Expires header field, that value MUST be taken as the
   requested expiration.
```

```text
-  If there is neither, a locally-configured default value MUST
   be taken as the requested expiration.
```

注册服务器 MAY 选择比所请求的过期时间间隔更短的过期时间。当且仅当所请求的过期时间间隔大于零、小于一小时且小于注册服务器所配置的最小值时，注册服务器 MAY 以 423 (Interval Too Brief) 响应拒绝该注册。该响应 MUST 包含一个 Min-Expires 头字段，说明注册服务器愿意接受的最小过期时间间隔。随后它跳过其余步骤。

允许注册服务器设定注册时间间隔，可以保护它免受过于频繁的注册刷新，同时限制它需要维护的状态并降低注册变得陈旧的可能性。注册的过期时间间隔常被用于构造各种服务。一个例子是跟随我（follow-me）服务：用户可能只在很短时间内处于某台终端。因此，注册服务器应接受短暂的注册；只有当时间间隔短到刷新会降低注册服务器性能时，才应拒绝请求。

对每个地址，注册服务器接着使用 URI 比较规则搜索当前绑定列表。如果该绑定不存在，则先将其暂定加入。如果该绑定已存在，注册服务器检查 Call-ID 取值：若已有绑定中的 Call-ID 取值与请求中的不同，则在过期时间为零时 MUST 移除该绑定，否则更新之。若两者相同，注册服务器比较 CSeq 取值：若高于已有绑定的取值，则 MUST 按上述方式更新或移除该绑定；否则，该更新 MUST 被中止，请求失败。

该算法保证来自同一 UA 的乱序请求被忽略。

每条绑定记录都记录请求中的 Call-ID 与 CSeq 取值。

当且仅当所有绑定的更新与添加都成功时，对绑定的更新 MUST 被提交（即对代理或重定向服务器可见）。如果其中任何一项失败（例如由于后端数据库提交失败），请求 MUST 以 500 (Server Error) 响应失败，并且所有暂定的绑定更新 MUST 被移除。

8. 注册服务器返回 200 (OK) 响应。该响应 MUST 包含枚举所有当前绑定的 Contact 头字段值。每个 Contact 取值 MUST 带有 "expires" 参数，以指明注册服务器所选择的过期时间间隔。该响应 SHOULD 包含 Date 头字段。

<a id="sec-11"></a>

## 11 查询能力

SIP 方法 OPTIONS 允许 UA 向另一个 UA 或代理服务器查询其能力。这使客户端能够在不“振铃”对方的情况下了解其支持的方法、内容类型、扩展、编解码器等信息。例如，客户端在把一个它不确定目的 UAS 是否支持的选项列入 INVITE 的 Require 头字段之前，可以先用 OPTIONS 查询目的 UAS，看该选项是否在 Supported 头字段中返回。所有 UA MUST 支持 OPTIONS 方法。

OPTIONS 请求的目标由 Request-URI 标识，它可以是另一个 UA，也可以是某个 SIP 服务器。如果 OPTIONS 发往代理服务器，则 Request-URI 的设置不带用户部分，这与 REGISTER 请求的 Request-URI 设置方式相似。

另外，收到 Max-Forwards 头字段值为 0 的 OPTIONS 请求的服务器，MAY 无论 Request-URI 是什么都对该请求作出应答。

这种行为在 HTTP/1.1 中很常见。它可以作为“traceroute”式的功能使用：通过发送一系列 Max-Forwards 取值递增的 OPTIONS 请求，逐跳检查各个服务器的能力。

与通用 UA 行为一样，如果 OPTIONS 没有任何响应，事务层可能返回超时错误。这可能表明目标不可达，因而不可用。

OPTIONS 请求 MAY 作为已建立对话的一部分发送，用来向对端查询可能在后续对话中用到的能力。

<a id="sec-11.1"></a>

### 11.1 构造 OPTIONS 请求

OPTIONS 请求的构造使用第 8.1.1 节所讨论的 SIP 请求标准规则。

OPTIONS 中 MAY 存在 Contact 头字段。

应该（SHOULD）包含 Accept 头字段，以指明 UAC 希望在响应中接收的消息体类型。通常把它设为用于描述 UA 媒体能力的格式，例如 SDP（application/sdp）。

对 OPTIONS 请求的响应，其作用范围被假定限于原请求中的 Request-URI。不过，只有当 OPTIONS 作为已建立对话的一部分发送时，才能保证后续请求会由生成该 OPTIONS 响应的服务器接收。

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

<a id="sec-11.2"></a>

### 11.2 处理 OPTIONS 请求

对 OPTIONS 的响应按第 8.2.6 节所讨论的 SIP 响应标准规则构造。所选用的响应码 MUST 与把该请求当作 INVITE 时所会选用的相同。也就是说，如果 UAS 已准备好接受呼叫就返回 200 (OK)，如果 UAS 忙就返回 486 (Busy Here)，等等。这使 OPTIONS 请求可用于判断 UAS 的基本状态，从而提示该 UAS 是否会接受 INVITE 请求。

在对话内收到的 OPTIONS 请求所生成的 200 (OK) 响应，与在对话外构造的响应完全相同，并且对对话没有任何影响。

由于代理对 OPTIONS 与 INVITE 请求处理方式不同，这种对 OPTIONS 的用法有其局限。虽然被分叉的 INVITE 可能产生多个 200 (OK) 响应，而被分叉的 OPTIONS 只会产生一个 200 (OK) 响应，因为代理按对非 INVITE 的处理方式来对待它。规范性细节见第 16.7 节。

如果对 OPTIONS 的响应由代理服务器生成，代理返回 200 (OK)，其中列出该服务器自身的能力。该响应不含消息体。

对 OPTIONS 请求的 200 (OK) 响应中 SHOULD 存在 Allow、Accept、Accept-Encoding、Accept-Language 和 Supported 头字段。如果响应由代理生成，则 SHOULD 省略 Allow 头字段，因为代理与方法无关，该头字段的含义并不明确。200 (OK) 响应中 MAY 存在 Contact 头字段，其语义与在 3xx 响应中相同，即可以列出一组可达用户的备用名字与方式。MAY 存在 Warning 头字段。

MAY 发送一个消息体，其类型由 OPTIONS 请求中的 Accept 头字段确定（若不存在 Accept 头字段，则默认为 application/sdp）。如果这些类型中包含可以描述媒体能力的一种，UAS SHOULD 在响应中为此目的包含一个消息体。关于在 application/sdp 情况下构造此类消息体的细节，见 [13]。

由 UAS 生成的 OPTIONS 响应示例（对应于第 11.1 节中的请求）：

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

（SDP 未给出）

<a id="sec-12"></a>

## 12 对话

对用户代理而言，对话是一个关键概念。对话表示两个用户代理之间保持一段时间的对等 SIP 关系。对话便于用户代理之间消息的定序，以及在两者之间正确地路由请求。对话表示解释 SIP 消息的上下文。第 8 节讨论了对话外请求与响应的、与方法无关的 UA 处理。本节讨论如何利用这些请求与响应来建立对话，进而讨论后续请求与响应如何在对话内发送。

每个 UA 都用对话 ID 来标识对话，对话 ID 由 Call-ID 值、本地 tag 和远端 tag 组成。参与对话的各 UA 上的对话 ID 并不相同。具体来说，一个 UA 的本地 tag 与对端 UA 的远端 tag 相同。tag 是不透明的 token，用于生成唯一的对话 ID。

所有响应，以及任何在 To 字段中带有 tag 的请求，也都关联着一个对话 ID。计算消息的对话 ID 的规则取决于 SIP 元素是 UAC 还是 UAS。对于 UAC，对话 ID 的 Call-ID 值设为该消息的 Call-ID，远端 tag 设为消息 To 字段中的 tag，本地 tag 设为消息 From 字段中的 tag（这些规则对请求与响应都适用）。正如人们对 UAS 的预期，对话 ID 的 Call-ID 值设为该消息的 Call-ID，远端 tag 设为消息 From 字段中的 tag，本地 tag 设为消息 To 字段中的 tag。

对话包含在对话内进一步发送消息所需的若干状态，包括：对话 ID、本地序号（用于给 UA 发往其对端的请求排序）、远端序号（用于给对端发往该 UA 的请求排序）、本地 URI、远端 URI、远端目标、一个称为 "secure" 的布尔标志，以及路由集（一个有序的 URI 列表）。路由集是把请求发送给对端需要经过的服务器列表。对话还可以处于“早期”（early）状态——这发生在对话由临时响应创建时；当 2xx 最终响应到达时，对话转为“已确认”（confirmed）状态。对于其他响应，或者该对话上完全没有响应到达，早期对话即终止。

<a id="sec-12.1"></a>

### 12.1 对话的建立

对话是通过对特定方法的请求生成非失败响应而建立的。在本规范内，只有当请求为 INVITE 时，带 To tag 的 2xx 响应以及 101-199 响应才会建立对话。由对请求的非最终响应所建立的对话处于“早期”状态，称为早期对话。扩展 MAY 定义其他建立对话的方式。第 13 节给出了更多特定于 INVITE 方法的细节。这里我们描述不依赖于方法的对话状态建立过程。

<a id="upd-RFC6665-4-4-1"></a>

> **【更新块 RFC6665-4.4.1】**
>
> - **依据**：RFC 6665 (作废 RFC 3265)
> - **对象**：RFC 3261 §12.1 对话框的创建
> - **类型**：补充(修改对话框创建规则)
> - **说明**：RFC 3265 首次定义 SUBSCRIBE/NOTIFY；RFC 6665 取代 3265 并更新本规范。
>
> ---
>
> **[要点]**
> - RFC 3265 定义了 SUBSCRIBE/NOTIFY 方法与事件通知框架；RFC 6665 已使RFC 3265 作废 (Obsoletes)，并更新本规范以反映现行规则。
> - RFC 6665 §4.4.1：SUBSCRIBE 是建立对话框的方法；SUBSCRIBE 与 NOTIFY均为 target-refresh 方法 (RFC 6665 附录 B.12)。首个 NOTIFY 到达时建立对话框 (dialog usage)。
> - 附录 B.20：禁止隐式订阅 (不得通过非 SUBSCRIBE 方式创建订阅)；附录 B.21：废弃“对话框复用”，仅在 RFC 6665 §4.5.2 为后向兼容保留。
> - RFC 6665 §4.2.2：NOTIFY 中 MUST 携带 "expires" 参数 (取代 3265 的SHOULD)；订阅由 Timer N 等在超时后移除 (见 RFC 6665 §4.1.2.4)。
> - SUBSCRIBE/NOTIFY 不能建立会话，其对话用于传递事件状态。
>
> [相关更新] 新增方法、头字段与响应码见 §20 末尾 [RFC6665-8] 及 §21 [RFC6665-8.3] 更新块。

UA MUST 按下述方式为对话 ID 的各个组成部分赋值。

<a id="sec-12.1.1"></a>

#### 12.1.1 UAS 行为

当 UAS 用一个建立对话的响应（例如对 INVITE 的 2xx）应答请求时，UAS MUST 把请求中的所有 Record-Route 头字段值（包括 URI、URI 参数以及任何 Record-Route 头字段参数，无论 UAS 是否认识它们）复制到响应中，并且 MUST 保持这些值的顺序。UAS MUST 在响应中添加一个 Contact 头字段。Contact 头字段包含 UAS 希望在该对话的后续请求中（对于 INVITE，还包括对 2xx 响应的 ACK）被联系到的地址。通常该 URI 的主机部分是主机的 IP 地址或 FQDN。Contact 头字段中给出的 URI MUST 是 SIP 或 SIPS URI。如果发起该对话的请求在其 Request-URI 中，或者其最上面的 Record-Route 头字段值中（若有），或者在没有 Record-Route 头字段时的 Contact 头字段中，包含 SIPS URI，则响应中的 Contact 头字段 MUST 是 SIPS URI。该 URI SHOULD 具有全局作用域（即同一个 URI 可以用于本对话之外的消息）。同样，INVITE 中 Contact 头字段里 URI 的作用域也不限于本对话，因此它甚至可以在本对话之外发往 UAC 的消息中使用。

随后 UAS 构造对话状态。该状态 MUST 在对话持续期间一直维护。

如果请求是经 TLS 到达的，且 Request-URI 中包含 SIPS URI，则 "secure" 标志置为 TRUE。

路由集 MUST 设为请求中 Record-Route 头字段里的 URI 列表，按原顺序取值并保留所有 URI 参数。如果请求中没有 Record-Route 头字段，则路由集 MUST 置为空集。即使该路由集为空，它也会覆盖本对话后续请求原有的预先存在的路由集。远端目标 MUST 设为请求中 Contact 头字段里的 URI。

远端序号 MUST 设为请求 CSeq 头字段中序号的取值。本地序号 MUST 为空。对话 ID 的呼叫标识部分 MUST 设为请求中 Call-ID 的取值。对话 ID 的本地 tag 部分 MUST 设为对该请求的响应中 To 字段里的 tag（响应中总是带有 tag），而对话 ID 的远端 tag 部分 MUST 设为请求中 From 字段里的 tag。UAS MUST 准备好接收 From 字段中没有 tag 的请求，此时该 tag 视为取值 null。

这是为了保持与 RFC 2543 的向后兼容，后者并未强制要求 From tag。

远端 URI MUST 设为 From 字段中的 URI，本地 URI MUST 设为 To 字段中的 URI。

<a id="sec-12.1.2"></a>

#### 12.1.2 UAC 行为

当 UAC 发送可以建立对话的请求（例如 INVITE）时，它 MUST 在请求的 Contact 头字段中提供一个具有全局作用域的 SIP 或 SIPS URI（即同一个 SIP URI 可用于本对话之外的消息）。如果请求的 Request-URI 或最上面的 Route 头字段值包含 SIPS URI，则 Contact 头字段 MUST 包含 SIPS URI。

当 UAC 收到建立对话的响应时，它构造对话状态。该状态 MUST 在对话持续期间一直维护。

如果请求是经 TLS 发送的，且 Request-URI 中包含 SIPS URI，则 "secure" 标志置为 TRUE。

路由集 MUST 设为响应中 Record-Route 头字段里的 URI 列表，按相反顺序取值并保留所有 URI 参数。如果响应中没有 Record-Route 头字段，则路由集 MUST 置为空集。即使该路由集为空，它也会覆盖本对话后续请求原有的预先存在的路由集。远端目标 MUST 设为响应中 Contact 头字段里的 URI。

本地序号 MUST 设为请求 CSeq 头字段中序号的取值。远端序号 MUST 为空（它在远端 UA 于该对话内发送请求时建立）。对话 ID 的呼叫标识部分 MUST 设为请求中 Call-ID 的取值。对话 ID 的本地 tag 部分 MUST 设为请求中 From 字段里的 tag，而对话 ID 的远端 tag 部分 MUST 设为响应中 To 字段里的 tag。UAC MUST 准备好接收 To 字段中没有 tag 的响应，此时该 tag 视为取值 null。

这是为了保持与 RFC 2543 的向后兼容，后者并未强制要求 To tag。

远端 URI MUST 设为 To 字段中的 URI，本地 URI MUST 设为 From 字段中的 URI。

<a id="sec-12.2"></a>

### 12.2 对话内的请求

一旦两个 UA 之间建立了对话，任何一方都可以在该对话内按需发起新的事务。发送请求的 UA 在该事务中承担 UAC 角色，接收请求的 UA 承担 UAS 角色。注意，这些角色可能与建立该对话的那个事务中各 UA 所承担的角色不同。

对话内的请求 MAY 包含 Record-Route 与 Contact 头字段。不过，这些请求不会导致对话的路由集被修改，尽管它们可以修改远端目标 URI。具体来说，不是目标刷新请求的请求不修改对话的远端目标 URI，而目标刷新请求则会修改它。对于用 INVITE 建立的对话，所定义的目标刷新请求只有 re-INVITE（见第 14 节）。其他扩展可以为以其他方式建立的对话定义不同的目标刷新请求。

注意，ACK 不是目标刷新请求。

目标刷新请求只更新对话的远端目标 URI，而不更新由 Record-Route 形成的路由集。更新后者会带来与符合 RFC 2543 的系统的严重向后兼容问题。

<a id="sec-12.2.1"></a>

#### 12.2.1 UAC 行为

<a id="sec-12.2.1.1"></a>

##### 12.2.1.1 生成请求

对话内的请求，是利用作为对话状态存储的许多组成部分构造的。

请求 To 字段中的 URI MUST 设为对话状态中的远端 URI。请求 To 头字段中的 tag MUST 设为对话 ID 的远端 tag。请求的 From URI MUST 设为对话状态中的本地 URI。请求 From 头字段中的 tag MUST 设为对话 ID 的本地 tag。如果远端或本地 tag 的取值为 null，则 MUST 分别从 To 或 From 头字段中省略该 tag 参数。

在后续请求中继续使用原请求 To 与 From 字段中的 URI，是为了与 RFC 2543 向后兼容，后者用 URI 进行对话标识。在本规范中，只有 tag 用于对话标识。预计在以后对本规范的修订中，将会弃用“在对话中请求里强制回射原始 To 与 From URI”的要求。

<a id="upd-RFC4916-4-4"></a>

> **【更新块 RFC4916-4.4】**
>
> - **依据**：RFC 4916
> - **对象**：RFC 3261 §12.2.1.1 生成对话中段请求
> - **类型**：修改(弃用 To/From URI 强制映射)
> - **说明**：RFC 4916 将“未来将弃用”变为现行规则，并引入 from-change 选项标签。
>
> ---
>
> **[要点]**
> - 上述注记所“预期”的弃用已成为规范要求：对话中段请求及其响应中，不再强制把 To/From URI 固定为对话建立时的原始 URI；对话标识仍只使用 tag。
> - 为兼容不能容忍 From URI 变化的旧 UA，定义选项标签 "from-change"；支持者在其 Supported 头字段中携带它 (§3.2、§4.1)。
> - 发送对话中段请求时，From URI 须按 RFC 4474 规则填写 (含匿名处理)；To URI 必须填写该对话“当前的 remote URI”，随 target refresh 更新，而不是固定在对话开始时 (§4.4.1)。
> - 若发送了 From URI 已更改的请求，此后同一对话的所有请求都必须继续使用新的 From URI，除非身份再次改变；UA 必须准备好接收后续请求 To 中出现的新 URI，并在过渡期继续接受旧 URI (§4.4.1)。
> - 收到对端 From URI 与之前不同的对话中段请求时：若回复 2xx，UA MUST 更新对话的 remote URI；若回复其它最终响应，MUST NOT 更新 (§4.4.2)。
> - 连接身份通常通过对话内 UPDATE (或必要时 re-INVITE) 发送 (§4.2、§4.3)。

请求的 Call-ID MUST 设为该对话的 Call-ID。对话内的请求在每个方向上 MUST 包含严格单调递增且连续的 CSeq 序号（逐个加一），当然 ACK 和 CANCEL 除外——它们的序号等同于其所确认或取消的请求。因此，如果本地序号非空，本地序号的取值 MUST 加一，且该取值 MUST 被放入 CSeq 头字段。如果本地序号为空，则 MUST 按第 8.1.1.5 节的准则选择一个初始值。CSeq 头字段值中的方法字段 MUST 与请求的方法一致。

由于长度为 32 位，客户端在单次呼叫中可以每秒产生一个请求，持续约 136 年才会回绕。序号的初始值的选取应使同一次呼叫内的后续请求不会回绕。非零初始值允许客户端使用基于时间的初始序号。例如，客户端可以取 32 位秒时钟的高 31 位作为初始序号。

UAC 使用远端目标和路由集来构造请求的 Request-URI 与 Route 头字段。

如果路由集为空，UAC MUST 把远端目标 URI 放入 Request-URI。UAC MUST NOT 在请求中添加 Route 头字段。

如果路由集非空，且路由集中的第一个 URI 含有 lr 参数（见第 19.1.1 节），则 UAC MUST 把远端目标 URI 放入 Request-URI，并且 MUST 按顺序包含一个 Route 头字段，其中列出路由集各值（包括所有参数）。

如果路由集非空，且其第一个 URI 不含 lr 参数，则 UAC MUST 把路由集中的第一个 URI 放入 Request-URI，并剥离任何不允许出现在 Request-URI 中的参数。UAC MUST 添加一个 Route 头字段，按顺序包含路由集其余各值（包括所有参数）。随后 UAC MUST 把远端目标 URI 作为最后一个取值放入该 Route 头字段。

例如，如果远端目标是 sip:user@remoteua，且路由集包含：

`<sip:proxy1>`,`<sip:proxy2>`,`<sip:proxy3;lr>`,`<sip:proxy4>`

则将按如下 Request-URI 与 Route 头字段构造请求：

METHOD sip:proxy1 Route: `<sip:proxy2>`,`<sip:proxy3;lr>`,`<sip:proxy4>`,`<sip:user@remoteua>`

如果路由集的第一个 URI 不含 lr 参数，则所指示的代理不理解本文档所述的路由机制，将按 RFC 2543 的方式动作：在转发消息时把 Request-URI 替换为它收到的第一个 Route 头字段值。把 Request-URI 放到 Route 头字段末尾，可以让该 Request-URI 中的信息经过严格路由器而得以保留（当请求到达松散路由器时，它会被还原到 Request-URI 中）。

UAC SHOULD 在对话内的任何目标刷新请求中包含 Contact 头字段，除非需要改动它，该 URI SHOULD 与此前该对话内请求中所用的相同。如果 "secure" 标志为真，则该 URI MUST 是 SIPS URI。如第 12.2.2 节所述，目标刷新请求中的 Contact 头字段会更新远端目标 URI。这使 UA 在其地址在对话期间发生变化时能够提供新的联系地址。

不过，不是目标刷新请求的请求不会影响该对话的远端目标 URI。

请求的其余部分按第 8.1.1 节所述构造。

请求构造完成后，按对话外请求所用的相同过程（第 8.1.2 节）计算服务器地址并发送请求。

第 8.1.2 节的过程通常会使请求被发送到最顶层 Route 头字段值所指示的地址（若无 Route 头字段则发送到 Request-URI）。在一定的限制条件下，这些过程允许把请求发送到另一个地址（例如未在路由集中体现的默认出站代理）。

<a id="sec-12.2.1.2"></a>

##### 12.2.1.2 处理响应

UAC 将从事务层收到对该请求的响应。如果客户端事务返回超时，则按 408 (Request Timeout) 响应处理。

UAC 对在对话内发送的请求收到 3xx 响应时的行为，与对在对话外发送的请求收到 3xx 响应时相同。该行为在第 8.1.3.4 节描述。

不过需要注意，当 UAC 尝试备选位置时，它仍使用该对话的路由集来构造请求的 Route 头。

当 UAC 收到对目标刷新请求的 2xx 响应时，MUST 用该响应中 Contact 头字段里的 URI（若存在）替换该对话的远端目标 URI。

<a id="upd-RFC6141-4-7"></a>

> **【更新块 RFC6141-4.7】**
>
> - **依据**：RFC 6141
> - **对象**：RFC 3261 §12.2.1.2 处理响应 (target refresh)
> - **类型**：替换 (target-refresh 响应处理)
> - **说明**：可靠 1xx/2xx 可刷新 remote target；不可靠 1xx 不得刷新；规则见 §4.7/§4.8/§4.9。
>
> ---
>
> [更新后规则] (RFC 6141 §4.7；适用于所有 target-refresh 请求，不仅 re-INVITE)
>
> ```text
> If a UA receives a reliable provisional response or a 2xx response
> to a target-refresh request, the UA MUST replace the dialog's remote
> target URI with the URI from the Contact header field in that
> response, if present.
>
> If a UA receives an unreliable provisional response to a target-
> refresh request, the UA MUST NOT refresh the dialog's remote target.
> ```
>
> **[补充]**
> - §4.4：UA 更新其 dialog's local target 应通过发送 target-refresh 请求；若收到错误响应，则对端未更新其 remote target。
> - §4.8：若协议允许 UA 在需要刷新 local target 时发送 target-refresh 请求，UA MUST 用“请求”而不是“响应”来刷新 local target (避免响应/请求乱序竞态)；仅当此时无法发送 target-refresh 请求 (如不支持 UPDATE 的 re-INVITE UAS)才使用可靠 1xx/2xx 响应。
> - §4.9：本节规则同样适用于初始 INVITE 建立的 early dialog；不可靠 1xx不能刷新 target (即使其 Contact 有更新)。

如果对话内某个请求的响应是 481 (Call/Transaction Does Not Exist) 或 408 (Request Timeout)，UAC SHOULD 终止该对话。如果该请求完全没有收到任何响应（客户端事务会把超时情况告知 TU），UAC 同样 SHOULD 终止该对话。

对于由 INVITE 发起的对话，终止对话就是发送一个 BYE。

<a id="sec-12.2.2"></a>

#### 12.2.2 UAS 行为

在对话内发送的请求与任何其他请求一样，是原子的。如果某个请求被 UAS 接受，与它相关的所有状态变化都会被执行；如果请求被拒绝，则不会执行任何状态变化。

注意，某些请求（例如 INVITE）会影响到若干项状态。

UAS 将从事务层收到请求。如果请求在 To 头字段中带有 tag，UAS 核心计算与该请求对应的对话标识符，并与已有对话进行比较。如果匹配，则这是一个对话中的请求。在这种情况下，UAS 首先施以第 8.2 节所讨论的、对对话外请求的相同处理规则。

如果请求在 To 头字段中带有 tag，但对话标识符与任何已有对话都不匹配，则 UAS 可能崩溃后重启过，或者它收到了发给另一个（可能已失效的）UAS 的请求（UAS 可以构造 To tag，使某个 UAS 能够识别出该 tag 原本属于它为另一 UAS 提供恢复的场合）。另一种可能是入向请求被简单地错误路由了。根据 To tag，UAS MAY 接受或拒绝该请求。对可接受的 To tag 接受请求可以提供健壮性，使对话甚至在崩溃后仍能持续。希望支持这一能力的 UA 必须考虑若干问题，例如即使在重启之后也要选择单调递增的 CSeq 序号、重建路由集，以及接受越界的 RTP 时间戳和序号。

如果 UAS 因不愿重建对话而希望拒绝该请求，它 MUST 以 481 (Call/Transaction Does Not Exist) 状态码应答该请求，并将其交给服务器事务。

在对话内可能收到完全不改变对话状态的请求（例如 OPTIONS 请求）。这类请求的处理方式与在对话外收到时相同。

如果远端序列号（remote sequence number）为空，则 MUST 将其设置为该请求中 CSeq 头字段值里的序列号。如果远端序列号不为空，但请求中的序列号低于远端序列号，则该请求属于乱序，MUST 以 500（Server Internal Error，服务器内部错误）响应予以拒绝。如果远端序列号不为空，且请求中的序列号大于远端序列号，则该请求是有序的。CSeq 序列号有可能比远端序列号高出不止一个。这不属于错误情形，UAS SHOULD 准备好接收并处理 CSeq 值比此前收到的请求高出超过 1 的请求。此时 UAS MUST 将远端序列号设置为该请求中 CSeq 头字段值里的序列号。

如果代理对 UAC 生成的请求发起认证挑战（challenge），则 UAC 必须以携带凭据的方式重新提交该请求。重新提交的请求会带有一个新的 CSeq 编号。UAS 永远不会看到第一个请求，因此会注意到 CSeq 编号空间中存在一个间隙。这种间隙并不代表任何错误情形。

当 UAS 收到目标刷新请求（target refresh request）时，如果该请求中存在 Contact 头字段，则 MUST 用其中的 URI 替换该对话的远端目标 URI。

<a id="upd-RFC6141-4-6"></a>

> **【更新块 RFC6141-4.6】**
>
> - **依据**：RFC 6141
> - **对象**：RFC 3261 §12.2.2 UAS 行为 (target refresh)
> - **类型**：替换 (§12.2.2 中 target-refresh 规则)
> - **说明**：UAS 仅在发出可靠 1xx/2xx 或向新 target 发请求后才更新 remote target。
>
> ---
>
> [更新后规则] (RFC 6141 §4.6)
>
> ```text
> If the UA receives a target-refresh request that has been properly
> authenticated (see Section 26.2 of RFC 3261), the UA SHOULD generate
> a reliable provisional response or a 2xx response to the target-
> refresh request.  If generating such responses is not possible
> (e.g., the UA does not support reliable provisional responses and
> needs user input before generating a final response), the UA SHOULD
> send an in-dialog request to the remote UA using the new remote
> target (if the UA does not need to send a request for other reasons,
> the UAS can send an UPDATE request).  On sending a reliable
> provisional response or a 2xx response to the target-refresh
> request, or a request to the new remote target, the UA MUST replace
> the dialog's remote target URI with the URI from the Contact header
> field in the target-refresh request.
>
> If instead of sending a reliable provisional response or a 2xx
> response to the target-refresh request, or a request to the new
> target, the UA generates an error response to the target-refresh
> request, the UA MUST NOT update its dialog's remote target.
> ```
>
> [说明] 因此 target-refresh 请求不是“原子”的：即使最终返回错误响应，remote target 也可能已被更新 (RFC 6141 §4.3)。

<a id="sec-12.3"></a>

### 12.3 对话的终止

无论使用何种方法，只要一个对话之外的请求产生了非 2xx 的最终响应，那么通过该请求的临时响应所创建的任何早期对话都会被终止。终止已确认对话的机制是与方法相关的。在本规范中，BYE 方法终止一个会话以及与之关联的对话。详见第 15 节。

<a id="sec-13"></a>

## 13 会话的发起

<a id="sec-13.1"></a>

### 13.1 概述

当用户代理客户端希望发起一个会话（例如音频、视频或游戏）时，它会构造一个 INVITE 请求。INVITE 请求请求服务器建立一个会话。该请求可由代理转发，最终到达一个或多个有可能接受该邀请的 UAS。这些 UAS 通常需要询问用户是否接受邀请。经过一段时间后，这些 UAS 可以通过发送 2xx 响应来接受邀请（意味着将建立会话）。如果邀请不被接受，则根据拒绝的原因发送 3xx、4xx、5xx 或 6xx 响应。在发送最终响应之前，UAS 还可以发送临时响应（1xx），就联系被叫用户的进展向 UAC 作出通告。

在可能收到一个或多个临时响应之后，UAC 将收到一个或多个 2xx 响应，或者一个非 2xx 的最终响应。由于收到 INVITE 的最终响应可能耗时很长，INVITE 事务的可靠性机制与其他请求（如 OPTIONS）不同。一旦收到最终响应，UAC 需要对其收到的每一个最终响应发送 ACK。发送该 ACK 的过程取决于响应的类型。对于 300 到 699 之间的最终响应，ACK 的处理在事务层完成，并遵循一组规则（见第 17 节）。对于 2xx 响应，ACK 由 UAC 核心生成。

对 INVITE 的 2xx 响应会建立一个会话，同时它还会在发出该 INVITE 的 UA 与生成该 2xx 响应的 UA 之间创建一个对话。因此，当收到来自不同远端 UA 的多个 2xx 响应时（由于 INVITE 被分叉），每个 2xx 都会建立不同的对话。所有这些对话都属于同一个呼叫。

本节详细说明使用 INVITE 建立会话的过程。支持 INVITE 的 UA MUST 同时支持 ACK、CANCEL 和 BYE。

<a id="sec-13.2"></a>

### 13.2 UAC 处理

<a id="sec-13.2.1"></a>

#### 13.2.1 创建初始 INVITE

由于初始 INVITE 表示一个对话之外的请求，其构造遵循第 8.1.1 节的过程。对于 INVITE 这一特定情形，还需要额外的处理。

INVITE 中 SHOULD 存在一个 Allow 头字段（第 20.5 节）。它表明在该对话持续期间，可以在发送该 INVITE 的 UA 上调用哪些方法。例如，能够接收对话内 INFO 请求[34]的 UA SHOULD 包含一个 Allow 头字段，其中列出 INFO 方法。

INVITE 中 SHOULD 存在一个 Supported 头字段（第 20.37 节）。它枚举了 UAC 所理解的全部扩展。

INVITE 中 MAY 存在一个 Accept 头字段（第 20.1 节）。它表明该 UA 可接受哪些 Content-Type，既包括它所收到的响应中的内容类型，也包括在其后由该 INVITE 所建立的对话内发给它的任何请求中的内容类型。Accept 头字段在表明对各种会话描述格式的支持时尤其有用。

UAC MAY 添加一个 Expires 头字段（第 20.19 节）来限定邀请的有效期。如果到达了 Expires 头字段所指示的时间而仍未收到该 INVITE 的最终应答，则 UAC 核心 SHOULD 按照第 9 节为该 INVITE 生成一个 CANCEL 请求。

UAC 还可以发现添加以下头字段是有用的，其中包括 Subject（第 20.36 节）、Organization（第 20.25 节）和 User-Agent（第 20.41 节）。它们都含有与该 INVITE 相关的信息。

UAC MAY 选择为 INVITE 添加一个消息体（message body）。第 8.1.1.10 节讨论了如何构造描述该消息体所需的头字段——其中包括 Content-Type。

对于包含会话描述的消息体，有特殊的规则——其对应的 Content-Disposition 为 "session"。SIP 使用 offer/answer 模型：一方 UA 发送一个会话描述，称为 offer（提议），其中包含对会话的拟定描述。offer 指明期望的通信方式（音频、视频、游戏）、这些方式的参数（如编解码器类型），以及用于从应答方（answerer）接收媒体的地址。另一方 UA 则以另一个会话描述作为响应，称为 answer（应答），其中指明哪些通信方式被接受、适用于这些方式的参数，以及用于从提议方（offerer）接收媒体的地址。一次 offer/answer 交换是在一个对话的上下文之内进行的，因此如果一个 SIP INVITE 导致多个对话，则每个对话都是一次独立的 offer/answer 交换。offer/answer 模型对何时可以发出 offer 和 answer 作了限制（例如，当一个 offer 尚在进行中时，不能再发出新的 offer）。这导致了对 offer 和 answer 在 SIP 消息中可出现在何处的限制。在本规范中，offer 和 answer 只能出现在 INVITE 请求与响应以及 ACK 中。对 offer 和 answer 的使用还有进一步的限制。对于初始 INVITE 事务，规则如下：

- 初始 offer MUST 位于 INVITE 中，或者（若不位于其中）位于 UAS 返回给 UAC 的第一个可靠的非失败消息中。在本规范中，该消息即最终 2xx 响应。

- 如果初始 offer 位于 INVITE 中，则 answer MUST 位于 UAS 返回给 UAC、且与该 INVITE 相关联的可靠的非失败消息中。在本规范中，该消息仅指对该 INVITE 的最终 2xx 响应。同一个精确的 answer MAY 同时被放入在 answer 之前发送的任何临时响应中。UAC MUST 将其收到的第一个会话描述视为 answer，并且 MUST 忽略对该初始 INVITE 的后续响应中的任何会话描述。

- 如果初始 offer 位于 UAS 返回给 UAC 的第一个可靠的非失败消息中，则 answer MUST 位于对该消息的确认（在本规范中，即对 2xx 响应的 ACK）中。

- 在已发送或已收到对第一个 offer 的 answer 之后，UAC MAY 依据该方法所规定的规则，在请求中生成后续的 offer；但仅限于它已经收到此前所有 offer 的 answer，并且未发送过任何尚未得到 answer 的 offer 的情形。

- 一旦 UAS 已发送或已收到对初始 offer 的 answer，它 MUST NOT 在对其初始 INVITE 的任何响应中生成后续的 offer。这意味着，仅基于本规范的 UAS 在初始事务完成之前绝不能生成后续 offer。

具体而言，上述规则为仅遵从本规范的 UA 规定了两种交换——offer 位于 INVITE 中、answer 位于 2xx 中（也可能同时出现在 1xx 中，且取值相同）；或者 offer 位于 2xx 中、answer 位于 ACK 中。所有支持 INVITE 的用户代理 MUST 支持这两种交换。

所有用户代理 MUST 支持会话描述协议（Session Description Protocol，SDP）（RFC 2327 [1]）作为描述会话语义的手段，并且其用于构造 offer 和 answer 的方式 MUST 遵循 [13] 中定义的过程。

刚才描述的 offer/answer 模型的限制，仅适用于 Content-Disposition 头字段值为 "session" 的消息体。因此，INVITE 和 ACK 有可能都包含消息体（例如，INVITE 携带一张照片（Content-Disposition: render），而 ACK 携带一个会话描述（Content-Disposition: session））。

如果 Content-Disposition 头字段缺失，则 Content-Type 为 application/sdp 的消息体隐含表示 disposition "session"，而其他内容类型隐含表示 "render"。

INVITE 创建完成之后，UAC 遵循为在对话之外发送请求所定义的过程（第 8 节）。这会构造出一个客户端事务，该事务最终将发送该请求并把响应交付给 UAC。

<a id="sec-13.2.2"></a>

#### 13.2.2 处理 INVITE 响应

一旦 INVITE 已被交给 INVITE 客户端事务，UAC 就等待该 INVITE 的响应。如果 INVITE 客户端事务返回的是超时而非响应，则事务用户（TU）按第 8.1.3 节所述，表现得如同收到了一个 408（Request Timeout，请求超时）响应。

<a id="sec-13.2.2.1"></a>

##### 13.2.2.1 1xx 响应

在收到一个或多个最终响应之前，可能到达零个、一个或多个临时响应。对 INVITE 请求的临时响应可以创建“早期对话”（early dialog）。如果某个临时响应在 To 字段中带有 tag，且该响应的对话 ID 与现有对话不匹配，则使用第 12.1.2 节定义的过程构造一个对话。

只有当 UAC 需要在初始 INVITE 事务完成之前向对端发送对话内请求时，才需要该早期对话。只要对话处于早期状态，临时响应中出现的头字段就是适用的（例如，临时响应中的 Allow 头字段含有在对话处于早期状态期间可用的方法）。

<a id="sec-13.2.2.2"></a>

##### 13.2.2.2 3xx 响应

3xx 响应可以包含一个或多个 Contact 头字段值，提供被叫方可能可达的新地址。依据该 3xx 响应的状态码（见第 21.3 节），UAC MAY 选择尝试这些新地址。

<a id="sec-13.2.2.3"></a>

##### 13.2.2.3 4xx、5xx 和 6xx 响应

对该 INVITE 可能收到单个非 2xx 的最终响应。4xx、5xx 和 6xx 响应可以包含一个 Contact 头字段值，指明在何处可以找到有关该错误的补充信息。后续的最终响应（仅在出错情形下才会到达）MUST 被忽略。

一旦收到非 2xx 的最终响应，所有早期对话都视为已终止。

在收到非 2xx 的最终响应之后，UAC 核心认为该 INVITE 事务已完成。该响应的 ACK 的生成由 INVITE 客户端事务负责处理（见第 17 节）。

<a id="sec-13.2.2.4"></a>

##### 13.2.2.4 2xx 响应

由于分叉代理的存在，单个 INVITE 请求可能在 UAC 处到达多个 2xx 响应。每个响应通过 To 头字段中的 tag 参数加以区分，并且每个响应表示一个不同的对话，具有不同的对话标识符。

如果 2xx 响应中的对话标识符与某个现有对话的对话标识符匹配，则 MUST 将该对话转移至 "confirmed"（已确认）状态，并且 MUST 按照第 12.2.1.2 节的过程，基于该 2xx 响应重新计算该对话的路由集（route set）。否则，MUST 使用第 12.1.2 节的过程构造一个处于 "confirmed" 状态的新对话。

注意，唯一被重新计算的状态是路由集。其他状态（例如在对话内发送的最高序列号（远端和本地））不会被重新计算。仅出于向后兼容的考虑才重新计算路由集。RFC 2543 并不要求 1xx 中镜像 Record-Route 头字段，只要求 2xx 中这样做。然而，我们无法更新对话的全部状态，因为在早期对话中可能已经发送了对话内请求，从而例如修改了序列号。

UAC 核心 MUST 为从事务层收到的每一个 2xx 生成一个 ACK 请求。该 ACK 的头字段按在对话内发送的任何请求相同的方式构造（见第 12 节），但 CSeq 以及与认证相关的头字段除外。CSeq 头字段的序列号 MUST 与被确认的 INVITE 相同，但 CSeq 方法 MUST 为 ACK。ACK MUST 含有与 INVITE 相同的凭据。如果该 2xx 含有一个 offer（依据上述规则），则 ACK MUST 在其消息体中携带一个 answer。如果 2xx 响应中的 offer 不可接受，则 UAC 核心 MUST 在 ACK 中生成一个有效的 answer，然后立即发送一个 BYE。

一旦 ACK 已构造完成，就使用 [4] 中的过程来确定目的地址、端口和传输层。不过，该请求是直接交给传输层发送的，而不经过客户端事务。这是因为重传 ACK 的是 UAC 核心，而不是事务层。每当触发该 ACK 的 2xx 最终响应的一次重传到达时，ACK MUST 都被传递给客户端传输层。

UAC 核心认为 INVITE 事务在收到第一个 2xx 响应之后 64\*T1 秒时完成。此时，所有尚未转移为已建立对话的早期对话都被终止。一旦 UAC 核心认为 INVITE 事务已完成，就不再预期会有新的 2xx 响应到达。

如果在确认了对某个 INVITE 的任何 2xx 响应之后，UAC 不想继续使用该对话，那么 UAC MUST 按照第 15 节所述发送一个 BYE 请求来终止该对话。

<a id="sec-13.3"></a>

### 13.3 UAS 处理

<a id="sec-13.3.1"></a>

#### 13.3.1 对 INVITE 的处理

UAS 核心将从事务层接收 INVITE 请求。它首先执行第 8.2 节的请求处理过程，这些过程既适用于对话内的请求，也适用于对话外的请求。

假定这些处理步骤全部完成且未生成响应，则 UAS 核心执行以下附加处理步骤：

1. 如果该请求是含有 Expires 头字段的 INVITE，则 UAS 核心按该头字段值所指示的秒数设置一个定时器。定时器触发时，该邀请视为已过期。如果该邀请在 UAS 生成最终响应之前过期，则 SHOULD 生成一个 487（Request Terminated，请求已终止）响应。

2. 如果该请求是一个对话内请求，则首先应用第 12.2.2 节所述与（请求）方法无关的处理。该处理还可能修改会话；第 14 节提供了详细说明。

3. 如果该请求在 To 头字段中带有 tag，但对话标识符与任何现有对话都不匹配，则 UAS 可能已经崩溃并重启，或者收到了针对另一个（可能已故障的）UAS 的请求。第 12.2.2 节提供了在此类情形下实现稳健行为的指南。

此后的处理假定该 INVITE 位于对话之外，因而其目的是建立一个新会话。

该 INVITE 可能含有会话描述，此时 UAS 收到的是针对该会话的一个 offer。有可能用户已经是该会话的参与者，尽管该 INVITE 位于对话之外。当某个用户被多个其他参与者邀请参加同一个多播会议时，就可能出现这种情况。如果愿意，UAS MAY 使用会话描述中的标识符来检测这种重复。例如，SDP 在 origin (o) 字段中含有会话 id 和版本号。如果该用户已经是该会话的成员，且会话描述中包含的会话参数未发生变化，则 UAS MAY 静默地接受该 INVITE（即发送 2xx 响应而不提示用户）。

如果该 INVITE 不含会话描述，则 UAS 被请求参与一个会话，而 UAC 已要求由 UAS 提供该会话的 offer。它 MUST 在其返回给 UAC 的第一个可靠的非失败消息中提供该 offer。在本规范中，该消息即对该 INVITE 的 2xx 响应。

UAS 可以表明进展、接受、重定向或拒绝该邀请。在所有这些情形下，它都使用第 8.2.6 节所述的过程构造一个响应。

<a id="sec-13.3.1.1"></a>

##### 13.3.1.1 进展

如果 UAS 无法立即应答该邀请，它可以向 UAC 表明某种进展（例如表明电话正在振铃）。这通过介于 101 和 199 之间的临时响应来实现。这些临时响应会建立早期对话，因此除了第 8.2.6 节的过程之外，还要遵循第 12.1.1 节的过程。UAS MAY 按其意愿发送任意多个临时响应。这些响应中每一个 MUST 表明相同的对话 ID。不过，这些响应不会被可靠地交付。

如果 UAS 希望有更长时间来应答该 INVITE，它将需要请求一个“延长”以避免代理取消该事务。当事务中的响应之间存在 3 分钟间隔时，代理可以选择取消该事务。为防止被取消，UAS MUST 每分钟发送一个非 100 的临时响应，以应对临时响应丢失的可能。

当用户被置于保持（hold）状态时，或者当与允许在不应答呼叫的情况下进行通信的 PSTN 系统互通时，INVITE 事务可能持续很长时间。后者在交互式语音应答（Interactive Voice Response，IVR）系统中很常见。

<a id="sec-13.3.1.2"></a>

##### 13.3.1.2 INVITE 被重定向

如果 UAS 决定重定向该呼叫，则发送一个 3xx 响应。300（Multiple Choices，多种选择）、301（Moved Permanently，永久移动）或 302（Moved Temporarily，临时移动）响应 SHOULD 含有一个 Contact 头字段，其中含有一个或多个待尝试的新地址 URI。该响应被交给 INVITE 服务器事务，由其负责该响应的重传。

<a id="sec-13.3.1.3"></a>

##### 13.3.1.3 INVITE 被拒绝

一种常见的情形是：被叫方当前不愿意或无法在该端系统上接听更多呼叫。在此类情形下 SHOULD 返回 486（Busy Here，此处忙）。如果 UAS 知道没有其他端系统能够接受该呼叫，则 SHOULD 改为发送 600（Busy Everywhere，处处忙）响应。然而，UAS 一般不太可能知道这一点，因此该响应通常不会被使用。该响应被交给 INVITE 服务器事务，由其负责该响应的重传。

拒绝 INVITE 中所含 offer 的 UAS SHOULD 返回 488（Not Acceptable Here，此处不可接受）响应。此类响应 SHOULD 包含一个 Warning 头字段值，说明该 offer 被拒绝的原因。

<a id="sec-13.3.1.4"></a>

##### 13.3.1.4 INVITE 被接受

UAS 核心生成一个 2xx 响应。该响应建立一个对话，因此除了第 8.2.6 节的过程之外，还要遵循第 12.1.1 节的过程。

对 INVITE 的 2xx 响应 SHOULD 含有 Allow 头字段和 Supported 头字段，MAY 含有 Accept 头字段。包含这些头字段可使 UAC 无需进行探测，就能确定该 UAS 在本次呼叫期间所支持的特性与扩展。

如果该 INVITE 请求含有一个 offer，而 UAS 尚未发送 answer，则该 2xx MUST 含有一个 answer。如果该 INVITE 不含 offer，那么若 UAS 尚未发送 offer，则该 2xx MUST 含有一个 offer。

响应构造完成后，即被交给 INVITE 服务器事务。但请注意，INVITE 服务器事务在收到该最终响应并将其交给传输层后就会立即被销毁。因此，有必要周期性地直接向传输层传递该响应，直到 ACK 到达。该 2xx 响应以 T1 秒为起始间隔、每次重传将间隔加倍的方式传递给传输层，直到达到 T2 秒（T1 和 T2 在第 17 节中定义）。当收到针对该响应的 ACK 请求时，停止响应重传。这与用于发送该响应的传输协议无关。

<a id="upd-RFC6026-8-1"></a>

> **【更新块 RFC6026-8.1】**
>
> - **依据**：RFC 6026 §8.1
> - **对象**：RFC 3261 §13.3.1.4 第4段
> - **类型**：替换 (§13.3.1.4 第4段)
> - **说明**：2xx 的重传由 TU 而非 INVITE 服务器事务负责；服务器事务改入 Accepted 状态。
>
> ---
>
> **[更新后段落]**
>
> ```text
> Once the response has been constructed, it is passed to the INVITE
> server transaction.  In order to ensure reliable end-to-end
> transport of the response, it is necessary to periodically pass
> the response directly to the transport until the ACK arrives.  The
> 2xx response is passed to the transport with an interval that
> starts at T1 seconds and doubles for each retransmission until it
> reaches T2 seconds (T1 and T2 are defined in Section 17).
> Response retransmissions cease when an ACK request for the
> response is received.  This is independent of whatever transport
> protocols are used to send the response.
> ```
>
> [说明] 原文“INVITE 服务器事务在收到最终响应并交给传输层后即被销毁”的表述被删除；服务器事务现转入 "Accepted" 状态 (见 §17.2.1)。

由于 2xx 是端到端重传的，UAS 与 UAC 之间可能存在 UDP 的跳（hop）。为确保跨这些跳的可靠交付，即使 UAS 处的传输层是可靠的，该响应也要周期性地重传。

如果服务器在 64\*T1 秒内一直重传该 2xx 响应而未收到 ACK，则该对话被确认，但该会话 SHOULD 被终止。这通过第 15 节所述的 BYE 来实现。

<a id="sec-14"></a>

## 14 修改现有会话

一个成功的 INVITE 请求（见第 13 节）既在两个用户代理之间建立一个对话，也使用 offer/answer 模型建立一个会话。第 12 节说明了如何使用目标刷新请求来修改现有对话（例如更改对话的远端目标 URI）。本节描述如何修改实际的会话。这种修改可以涉变更地址或端口、增加媒体流、删除媒体流，等等。这通过在同一对话内发送一个新的 INVITE 请求来实现，该对话即建立该会话的那个对话。在现有对话内发送的 INVITE 请求称为 re-INVITE。

请注意，单个 re-INVITE 可以同时修改对话以及会话的参数。

主叫方和被叫方都可以修改现有会话。

UA 在检测到媒体故障时的行为属于本地策略问题。不过，不建议（NOT RECOMMENDED）自动生成 re-INVITE 或 BYE，以避免在发生拥塞时向网络泛洪大量流量。在任何情况下，如果这些消息是自动发送的，则 SHOULD 在经过一段随机化的时间间隔之后发送。

请注意，上面一段指的是自动生成的 BYE 和 re-INVITE。如果是用户在媒体故障时挂断，则 UA 会像往常一样发送 BYE 请求。

<a id="sec-14.1"></a>

### 14.1 UAC 行为

适用于 INVITE 中会话描述的 offer/answer 模型（第 13.2.1 节）同样适用于 re-INVITE。因此，例如一个想要添加媒体流的 UAC 会创建一个含有该媒体流的新 offer，并将其放在 INVITE 请求中发送给对端。需要重点指出的是，发送的是会话的完整描述，而不仅仅是变化的部分。这支持各网元中的无状态会话处理，并支持故障切换与恢复能力。当然，UAC MAY 发送不带会话描述的 re-INVITE，此时对该 re-INVITE 的第一个可靠的非失败响应会含有该 offer（在本规范中，即 2xx 响应）。

如果会话描述格式具有版本号能力，则提议方（offerer）SHOULD 指明会话描述的版本已发生变化。

re-INVITE 的 To、From、Call-ID、CSeq 和 Request-URI 按照第 12 节所述现有对话内常规请求的相同规则进行设置。

UAC MAY 选择不在 re-INVITE 中添加 Alert-Info 头字段或 Content-Disposition 为 "alert" 的消息体，因为 UAS 通常不会在收到 re-INVITE 时提醒用户。

与可以分叉的 INVITE 不同，re-INVITE 永远不会分叉，因此只会生成单个最终响应。re-INVITE 永不分叉的原因是：Request-URI 标识的是建立该对话时所针对的那个 UA 实例作为目标，而不是标识某个用户的地址记录（address-of-record）。

请注意，当任一方向上还有另一个 INVITE 事务正在进行时，UAC MUST NOT 在对话内发起新的 INVITE 事务。

1. 如果存在正在进行的 INVITE 客户端事务，则 TU MUST 等到该事务到达 completed（已完成）或 terminated（已终止）状态后，再发起新的 INVITE。

2. 如果存在正在进行的 INVITE 服务器事务，则 TU MUST 等到该事务到达 confirmed（已确认）或 terminated（已终止）状态后，再发起新的 INVITE。

不过，当有一个 INVITE 事务正在进行时，UA MAY 发起一个常规事务。当有一个常规事务正在进行时，UA 也 MAY 发起一个 INVITE 事务。

如果 UA 收到对 re-INVITE 的非 2xx 最终响应，则会话参数 MUST 保持不变，就如同未发出过该 re-INVITE 一样。请注意，如第 12.2.1.2 节所述，如果该非 2xx 最终响应是 481（Call/Transaction Does Not Exist，呼叫/事务不存在）或 408（Request Timeout，请求超时），或者对该 re-INVITE 完全没有收到任何响应（即 INVITE 客户端事务返回超时），则 UAC 将终止该对话。

如果 UAC 收到对 re-INVITE 的 491 响应，它 SHOULD 启动一个定时器，其取值 T 按下述方式选择：

1. 如果 UAC 是该对话 ID 的 Call-ID 的所有者（意味着该值由它生成），则 T 取 2.1 秒到 4 秒之间按 10 毫秒为单位随机选定的值。

2. 如果 UAC 不是该对话 ID 的 Call-ID 的所有者，则 T 取 0 到 2 秒之间按 10 毫秒为单位随机选定的值。

当定时器触发时，如果 UAC 仍然希望进行该会话修改，则 SHOULD 再次尝试该 re-INVITE。例如，如果该呼叫已经通过 BYE 挂断，则不会再发起该 re-INVITE。

发送 re-INVITE 的规则，以及为对 re-INVITE 的 2xx 响应生成 ACK 的规则，与初始 INVITE 相同（第 13.2.1 节）。

<a id="sec-14.2"></a>

### 14.2 UAS 行为

第 13.3.1 节描述了区分进入的 re-INVITE 与进入的初始 INVITE、以及处理针对现有对话的 re-INVITE 的过程。

如果 UAS 在针对同一对话上 CSeq 序列号更低的一个 INVITE 发出最终响应之前，收到了第二个 INVITE，则 MUST 对第二个 INVITE 返回 500（Server Internal Error，服务器内部错误）响应，并且 MUST 包含一个 Retry-After 头字段，其值为 0 到 10 秒之间随机选定的秒数。

如果 UAS 在某个对话上收到了一个 INVITE，而它自己在同一对话上发出的 INVITE 仍在进行中，则 MUST 对收到的该 INVITE 返回 491（Request Pending，请求待处理）响应。

如果 UA 收到针对现有对话的 re-INVITE，它 MUST 检查会话描述中的任何版本标识符，或者，如果不存在版本标识符，则检查会话描述的内容，以判断其是否发生变化。如果会话描述已经变化，则 UAS MUST 相应地调整会话参数，可能需要在请求用户确认之后进行。

会话描述的版本机制可用于适应会议中新加入者的能力、添加或删除媒体，或者从单播会议改为多播会议。

如果新的会话描述不可接受，UAS 可以通过对该 re-INVITE 返回 488（Not Acceptable Here，此处不可接受）响应来拒绝它。该响应 SHOULD 包含一个 Warning 头字段。

如果 UAS 生成了 2xx 响应却始终未收到 ACK，它 SHOULD 生成一个 BYE 来终止该对话。

UAS MAY 选择不为 re-INVITE 生成 180（Ringing，振铃）响应，因为 UAC 通常不会把这一信息呈现给用户。出于同样的原因，UAS 也可以选择在对 re-INVITE 的响应中不使用 Alert-Info 头字段或 Content-Disposition 为 "alert" 的消息体。

在 2xx 中提供 offer 的 UAS（因为该 INVITE 不含 offer）SHOULD 按照如同该 UAS 发起一次全新呼叫的方式构造该 offer，但要受制于在 SDP 情形下 [13] 所述“发送用于更新现有会话的 offer”这一约束。具体而言，这意味着它 SHOULD 包含该 UA 愿意支持的尽可能多的媒体格式和媒体类型。UAS MUST 确保该会话描述在媒体格式、传输方式或其他需要由对端支持的参数上与其先前的会话描述相重叠。这是为了避免对端需要拒绝该会话描述。不过，如果该会话描述对 UAC 来说不可接受，则 UAC SHOULD 生成一个带有有效会话描述的 answer，然后发送一个 BYE 来终止该会话。

<a id="upd-RFC6141-3-5"></a>

> **【更新块 RFC6141-3/5】**
>
> - **依据**：RFC 6141
> - **对象**：RFC 3261 §14.2 UAS 行为 (re-INVITE)
> - **类型**：补充 (re-INVITE 与 target-refresh 处理)
> - **说明**：已执行变更的 re-INVITE 应回 2xx；UA 丢失 Contact 时的恢复规则。
>
> ---
>
> **[§3.3 UAS 行为：何时给出成功/错误响应]**
> - 若 re-INVITE 请求的会话变更已被 (部分) 执行，UAS SHOULD 生成 2xx 成功响应，而不是错误响应；仅当请求的变更均未执行时，UAS 才返回错误响应。
> - UAS 不得用错误响应“撤销”已经执行的改变；当部分变更已执行而其余被拒绝时，须通过后续 UPDATE 或 re-INVITE 使双方会话状态重新同步 (§3.4、§3.6、§3.7)。
> - 注：这修改了“错误响应即表示未做任何改变”的原子性假设 (§12.2.2 的Atomicity 说明对 re-INVITE 需结合本节理解)。
>
> **[§3.8 取消 re-INVITE]**
> - 对 re-INVITE 的 CANCEL，若该 INVITE 请求的变更已部分执行，UAS 应返回 2xx而非 487 (Request Terminated)。
>
> [§5.3-5.5 UA 丢失其 Contact (传输地址) 时]
> - UAC 接受 re-INVITE 内的 target refresh 后，在生成对非 2xx 最终响应的 ACK时遇到传输/超时错误 MUST 忽略，并 SHOULD 发送新的 re-INVITE 以同步状态。
> - UAS 接受 target refresh 并发出最终响应后始终未收到 ACK，若已收到 CSeq更高的新 re-INVITE，则 SHOULD NOT 终止对话。
> - UAC 迁移后收不到响应时 SHOULD 发送 CANCEL 取消该 re-INVITE (使客户端事务终止)，并 SHOULD 发送新的 re-INVITE。

<a id="sec-15"></a>

## 15 终止会话

本节描述终止由 SIP 建立的会话的过程。会话的状态与对话的状态关系非常紧密。当使用 INVITE 发起一个会话时，来自不同 UAS 的每个 1xx 或 2xx 响应都会创建一个对话；并且如果该响应完成了 offer/answer 交换，它还会创建一个会话。因此，每个会话都“关联”着一个单一的对话——即导致其创建的那个对话。如果初始 INVITE 产生了非 2xx 的最终响应，则该响应会终止通过针对该请求的响应所创建的所有会话（若有）和所有对话（若有）。凭借完成该事务这一点，非 2xx 最终响应还阻止了因该 INVITE 而创建更多会话。BYE 请求用于终止某个特定会话或尝试中的会话。在此情形下，该特定会话就是与对话另一侧的对端 UA 之间的会话。当在某个对话上收到 BYE 时，任何与该对话关联的会话 SHOULD 被终止。UA MUST NOT 在对话之外发送 BYE。主叫方 UA MAY 为已确认或早期对话发送 BYE；被叫方 UA MAY 为已确认对话发送 BYE，但 MUST NOT 为早期对话发送 BYE。

然而，被叫方 UA 在其 2xx 响应收到 ACK 之前、或者服务器事务超时之前，MUST NOT 为已确认对话发送 BYE。如果没有 SIP 扩展定义了与该对话关联的其他应用层状态，则 BYE 也会终止该对话。

对 INVITE 的非 2xx 最终响应会对对话和会话产生这种影响，这使得使用 CANCEL 具有吸引力。CANCEL 试图迫使对该 INVITE 产生非 2xx 响应（特别是 487）。因此，如果 UAC 希望完全放弃其呼叫尝试，它可以发送一个 CANCEL。如果该 INVITE 产生了针对它的 2xx 最终响应，这意味着在该 CANCEL 仍在进行期间有 UAS 接受了该邀请。UAC MAY 继续使用由任何 2xx 响应建立的会话，或者 MAY 用 BYE 终止它们。

“挂断”这一概念在 SIP 中并未被良好定义。它特定于某种具体（尽管常见）的用户界面。通常，当用户挂断时，表示其希望终止建立会话的尝试，并终止已经创建的任何会话。对于主叫方 UA，如果初始 INVITE 尚未产生最终响应，这意味着发送一个 CANCEL 请求；而在最终响应之后，则意味着对所有已确认对话发送 BYE。对于被叫方 UA，通常意味着发送 BYE；可以推测，当用户拿起电话时已生成了 2xx，因此挂断将导致在收到 ACK 之后发送 BYE。这并不意味着用户不能在收到 ACK 之前挂断，而只是意味着其电话中的软件需要在一小段时间内维持状态以便正确清理。如果某个特定的界面允许用户在呼叫被应答之前拒绝该呼叫，则 403（Forbidden，禁止）是表达这一点的恰当方式。依据上述规则，此时不能发送 BYE。

<a id="sec-15.1"></a>

### 15.1 使用 BYE 请求终止会话

<a id="sec-15.1.1"></a>

#### 15.1.1 UAC 行为

BYE 请求的构造方式与第 12 节所述对话内任何其他请求的构造方式相同。

BYE 一旦构造完成，UAC 核心就创建一个新的非 INVITE 客户端事务，并把该 BYE 请求交给它。UAC 在 BYE 请求被交给客户端事务之后 MUST 即刻认为该会话已终止（从而停止发送或监听媒体）。如果对该 BYE 的响应是 481（Call/Transaction Does Not Exist，呼叫/事务不存在）或 408（Request Timeout，请求超时），或者对该 BYE 完全没有收到任何响应（即客户端事务返回超时），则 UAC MUST 认为该会话和该对话已终止。

<a id="sec-15.1.2"></a>

#### 15.1.2 UAS 行为

UAS 首先按照第 8.2 节所述的一般 UAS 处理过程来处理 BYE 请求。收到 BYE 请求的 UAS 核心会检查它是否匹配某个现有对话。如果该 BYE 不匹配任何现有对话，则 UAS 核心 SHOULD 生成 481（Call/Transaction Does Not Exist，呼叫/事务不存在）响应并将其交给服务器事务。

这一规则意味着由 UAC 发送的不带 tag 的 BYE 将被拒绝。这是与 RFC 2543 相比的变化，后者允许不带 tag 的 BYE。

收到针对现有对话的 BYE 请求的 UAS 核心 MUST 遵循第 12.2.2 节的过程来处理该请求。处理完毕后，UAS SHOULD 终止该会话（从而停止发送和监听媒体）。它可以选择不终止的唯一情形是多播会话——在多播会话中，即使对话中的另一方参与者已终止其对该会话的参与，参与仍然是可能的。无论它是否终止对该会话的参与，UAS 核心 MUST 为对该 BYE 生成 2xx 响应，并且 MUST 将其交给服务器事务以进行传输。

UAS MUST 仍然对该对话收到的任何待处理请求作出响应。建议（RECOMMENDED）对这些待处理请求生成 487（Request Terminated，请求已终止）响应。

<a id="sec-16"></a>

## 16 代理行为

<a id="sec-16.1"></a>

### 16.1 概述

SIP 代理是将 SIP 请求路由到用户代理服务器、并将 SIP 响应路由到用户代理客户端的网元。一个请求在到达 UAS 的途中可能经过若干代理。每个代理都作出路由决策，在将请求转发给下一个网元之前修改该请求。响应将按照请求所经过的同一组代理、以相反的顺序路由返回。

代理是 SIP 网元的一种逻辑角色。当请求到达时，能够扮演代理角色的网元首先判断它是否需要自行对该请求作出响应。例如，该请求可能格式有误，或者该网元可能需要先从客户端获取凭据才能充当代理。该网元 MAY 以任何适当的错误码作出响应。当直接对请求作出响应时，该网元扮演的是 UAS 的角色，MUST 按第 8.2 节所述行事。

对于每个新请求，代理可以按有状态或无状态模式运行。无状态时，代理充当简单的转发网元。它根据对该请求的目标判定与路由决策，把每个请求向下游转发给某个单一网元，并简单地把它收到的每个响应向上游转发。无状态代理在消息被转发之后即丢弃关于该消息的信息。有状态代理则记住关于每个进入请求以及因处理该进入请求而发送的任何请求的信息（具体而言是事务状态），并利用这些信息影响与该请求相关的后续消息的处理。有状态代理 MAY 选择对请求进行“分叉”，将其路由到多个目的地。任何被转发到多个位置的请求 MUST 以有状态方式处理。

在某些情形下，代理 MAY 使用有状态传输（如 TCP）转发请求，而不保持事务状态。例如，只要代理在消息中放置了足够的信息，使其能够把响应沿该请求到达时的同一连接向下转发，它就 MAY 把一个请求从一个 TCP 连接无事务状态地转发到另一个 TCP 连接。在代理的 TU 必须积极参与以确保其中一种传输上的可靠交付的情形下，在不同类型传输之间转发的请求 MUST 以事务有状态方式转发。

有状态代理可以在处理请求期间的任何时候转变为无状态运行，只要它没有做过任何会使其从一开始就无法无状态的事情（例如分叉，或生成 100 响应）。进行此类转变时，所有状态都被直接丢弃。此时该代理 SHOULD NOT 发起 CANCEL 请求。

在以有状态或无状态方式处理请求时，所涉及的很大一部分处理是相同的。接下来的若干小节是从有状态代理的视角来写的。最后一节指出无状态代理行为不同的那些地方。

<a id="sec-16.2"></a>

### 16.2 有状态代理

处于有状态模式时，代理纯粹是一个 SIP 事务处理引擎。这里用第 17 节定义的服务器事务和客户端事务来对其行为建模。有状态代理通过一个更高层的代理处理组件（称为代理核心，见图 3）把服务器事务与一个或多个客户端事务关联起来。进入的请求由服务器事务处理。来自服务器事务的请求被交给代理核心。代理核心确定把该请求路由到何处，选择一个或多个下一跳位置。针对每个下一跳位置的出站请求由其各自关联的客户端事务处理。代理核心收集来自各客户端事务的响应，并用它们向服务器事务发送响应。

有状态代理为收到的每个新请求创建一个新的服务器事务。该请求的任何重传随后都将由该服务器事务按第 17 节处理。代理核心在就该服务器事务发送立即的临时响应（如 100 Trying）方面 MUST 表现为 UAS，如第 8.2.6 节所述。因此，有状态代理 SHOULD NOT 对非 INVITE 请求生成 100（Trying，正在尝试）响应。

这是对代理行为的模型，而不是对软件的模型。实现可以自由采用任何能够复现该模型所定义外部行为的方式。

对于所有新请求（包括方法未知的请求），打算代理该请求的网元 MUST：

1. 校验该请求（第 16.3 节）

2. 预处理路由信息（第 16.4 节）

3. 确定该请求的目标（第 16.5 节）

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

4. 把请求转发给每个目标（第 16.6 节）

5. 处理所有响应（第 16.7 节）

<a id="sec-16.3"></a>

### 16.3 请求校验

在网元能够代理某个请求之前，它 MUST 校验该消息的有效性。有效消息必须通过以下检查：

1. 合理的语法

2. URI 方案（scheme）

3. Max-Forwards

4. （可选）环路检测

5. Proxy-Require

6. Proxy-Authorization

如果这些检查中有任何一项失败，则该网元 MUST 表现为用户代理服务器（见第 8.2 节）并以错误码响应。

请注意，代理不需要检测合并请求（merged request），并且 MUST NOT 把合并请求当作错误情形处理。接收这些请求的端点将按第 8.2.2.2 节所述解决该合并。

1. 合理语法检查

该请求的格式必须足够良好，以便能够用服务器事务处理。参与其余请求校验步骤或请求转发部分的任何组件都必须是格式良好的。其余任何组件，无论格式是否良好，SHOULD 被忽略，并且在消息被转发时保持不变。例如，网元不会因为 Date 头字段格式有误而拒绝一个请求。同样，代理在转发请求之前也不会删除格式有误的 Date 头字段。

本协议的设计目标之一是可扩展。未来的扩展可以随时定义新的方法和头字段。网元 MUST NOT 因为请求含有它不了解的方法或头字段而拒绝代理该请求。

2. URI 方案检查

如果 Request-URI 的 URI 方案不为该代理所理解，则代理 SHOULD 以 416（Unsupported URI Scheme，不支持的 URI 方案）响应拒绝该请求。

3. Max-Forwards 检查

Max-Forwards 头字段（第 20.22 节）用于限制一个 SIP 请求所能经过的网元数量。

如果该请求不含 Max-Forwards 头字段，则此项检查通过。

如果该请求含有一个 Max-Forwards 头字段且其字段值大于零，则此项检查通过。

如果该请求含有一个 Max-Forwards 头字段且其字段值为零（0），则该网元 MUST NOT 转发该请求。如果该请求是 OPTIONS，则该网元 MAY 作为最终接收方并按第 11 节作出响应。否则，该网元 MUST 返回 483（Too many hops，跳数过多）响应。

4. 可选的环路检测检查

网元 MAY 在转发请求之前检查是否存在转发环路。如果该请求含有一个 Via 头字段，其 sent-by 值等于该代理此前放入先前请求中的某个值，则该请求此前已被本网元转发过。该请求要么已经形成环路，要么正在合法地螺旋式（spiraling）穿过该网元。为判定该请求是否成环，网元 MAY 对该消息执行第 16.6 节第 8 步所述的 branch 参数计算，并将其与该 Via 头字段中收到的参数进行比较。如果参数相同，则该请求已成环。如果不同，则该请求是在螺旋，处理继续。如果检测到环路，则该网元 MAY 返回 482（Loop Detected，检测到环路）响应。

<a id="upd-RFC5393-4-2-2"></a>

> **【更新块 RFC5393-4.2.2】**
>
> - **依据**：RFC 5393 §4.2.2
> - **对象**：RFC 3261 §16.3 第4项 (Loop Detection)
> - **类型**：替换 (§16.3 第4项)
> - **说明**：对forking代理强制循环检测；按 Via branch 第二部分区分 loop 与 spiral。
>
> ---
>
> [替换 §16.3 第4项 "Optional Loop Detection check"]
>
> ```text
> 4.  Loop-Detection Check
>
> Proxies required to perform loop detection by RFC 5393 MUST perform
> the following loop-detection test before forwarding a request.  Each
> Via header field value in the request whose sent-by value matches a
> value placed into previous requests by this proxy MUST be inspected
> for the "second part" defined in Section 4.2.1 of RFC 5393.  This
> second part will not be present if the message was not forked when
> that Via header field value was added.  If the second field is
> present, the proxy MUST perform the second-part calculation described
> in Section 4.2.1 of RFC 5393 on this request and compare the result
> to the value from the Via header field.  If these values are equal,
> the request has looped and the proxy MUST reject the request with a
> 482 (Loop Detected) response.  If the values differ, the request is
> spiraling and processing continues to the next step.
> ```
>
> **[RFC 5393 §4.1 强化要求]**
>
> ```text
> When a SIP proxy forks a particular request to more than one
> location, it MUST ensure that request is not looping through this
> proxy.  It is RECOMMENDED that proxies meet this requirement by
> performing the loop-detection steps defined in RFC 5393.
> ```
>
> 仅向单一位置转发的代理 MAY (而非 MUST) 执行循环检测。

5. Proxy-Require 检查

本协议的后续扩展可能引入需要代理特殊处理的特性。端点在使用了这些特性的请求中包含 Proxy-Require 头字段，告知代理在未理解该特性时不得处理该请求。

如果该请求包含一个 Proxy-Require 头字段（第 20.29 节），且其中含有一个或多个本网元不理解的 option-tag，则该网元 MUST 返回 420（Bad Extension，扩展不支持）响应。该响应 MUST 包含一个 Unsupported（第 20.40 节）头字段，列出该网元不理解的那些 option-tag。

6. Proxy-Authorization 检查

如果某网元在转发请求之前需要凭据，则 MUST 按第 22.3 节所述检查该请求。该节还定义了当检查失败时该网元必须做什么。

<a id="sec-16.4"></a>

### 16.4 路由信息预处理

代理 MUST 检查该请求的 Request-URI。如果该请求的 Request-URI 含有某个此代理先前放入 Record-Route 头字段的值（见第 16.6 节第 4 项），则代理 MUST 用 Route 头字段中的最后一个值替换该请求中的 Request-URI，并从 Route 头字段中删除该值。然后代理 MUST 按照如同收到这个被修改过的请求一样继续处理。

这种情况只会在向该代理发送请求的网元（可能是一个端点）是严格路由器（strict router）时发生。在接收时进行这种重写，是为了实现对这类网元的向后兼容。它也使遵循本规范的网元能够保留 Request-URI 穿过严格路由代理（见第 12.2.1.1 节）。

这一要求并不迫使代理为了识别它先前放入 Record-Route 头字段的 URI 而保持状态。相反，代理只需在这些 URI 中放入足够的信息，以便当它们此后出现时能够被识别为它自己提供的值。

如果 Request-URI 含有 maddr 参数，则代理 MUST 检查其值是否属于该代理被配置为负责的地址或域集合。如果 Request-URI 的 maddr 参数值由该代理负责，且该请求是使用 Request-URI 中所指明（显式地或按默认）的端口和传输接收的，则代理 MUST 去掉该 maddr 参数以及任何非默认的端口或传输参数，并按照如同这些值未出现在请求中一样继续处理。

请求到达时其 maddr 可能与代理匹配，但所用端口或传输与该 URI 中所指示的不同。此类请求需要被转发到该代理，并使用所指示的端口和传输。

如果 Route 头字段中的第一个值指示该代理本身，则代理 MUST 从该请求中删除该值。

<a id="sec-16.5"></a>

### 16.5 确定请求目标

接下来，代理计算该请求的目标。目标集合或者由请求内容预先确定，或者取自某个抽象的位置服务（location service）。集合中的每个目标都以一个 URI 表示。

如果该请求的 Request-URI 含有 maddr 参数，则 MUST 将该 Request-URI 作为唯一的目标 URI 放入目标集合，并且代理 MUST 转至第 16.6 节。

如果 Request-URI 的域指示的是一个本网元不负责的域，则 MUST 将该 Request-URI 作为唯一目标放入目标集合，并且该网元 MUST 继续进行请求转发（第 16.6 节）的任务。

在许多情形下，代理可能收到针对其不负责的域的请求。处理出向呼叫的防火墙代理（就像 HTTP 代理处理出向请求那样）就是很可能出现这种情况的一个例子。

如果该请求的目标集合尚未按上述方式预先确定，这意味着该网元对 Request-URI 中的域负责，则该网元 MAY 使用它希望的任何机制来确定将请求发往何处。任何此类机制都可以建模为访问一个抽象的位置服务。这可以包括：从由 SIP 注册服务器（Registrar）创建的位置服务中获取信息、读取数据库、咨询呈现服务器（presence server）、利用其他协议，或者简单地对 Request-URI 做算法替换。当访问由注册服务器构建的位置服务时，在将 Request-URI 用作索引之前，MUST 先按第 10.3 节所述对其进行规范化（canonicalize）。这些机制的输出用于构造目标集合。

如果 Request-URI 没有提供足够的信息供代理确定目标集合，则 SHOULD 返回 485（Ambiguous，不明确）响应。该响应 SHOULD 包含一个 Contact 头字段，其中含有待尝试的新地址 URI。例如，在某个位置服务中登记有多个 John Smith 的代理上，对 sip:John.Smith@company.com 的 INVITE 可能是不明确的。详见第 21.4.23 节。

该请求中或关于该请求的任何信息，以及该网元当前环境的任何信息，MAY 用于构造目标集合。例如，可以依据头字段和消息体的内容或存在与否、请求到达的时刻、请求到达的接口、此前请求的失败情况，甚至该网元当前的利用率水平，来构造不同的集合。

当通过这些服务定位到潜在目标时，其 URI 被加入目标集合。每个目标只能被放入目标集合一次。如果某个目标 URI 已在集合中（依据该 URI 类型对相等的定义），则 MUST NOT 再次添加。

如果原始请求的 Request-URI 未指示某个由该代理负责的资源，则代理 MUST NOT 向目标集合添加其他目标。

只有当代理对某个 URI 负责时，它才能在转发期间更改请求的 Request-URI。如果代理对该 URI 不负责，则如下文所述，它不会对 3xx 或 416 响应进行递归。

如果原始请求的 Request-URI 指示某个由该代理负责的资源，则代理 MAY 在开始请求转发之后继续向集合添加目标。它 MAY 使用该处理期间获得的任何信息来确定新目标。例如，代理可以选择把重定向响应（3xx）中获得的联系地址纳入目标集合。如果代理在构建目标集合时使用了动态信息源（例如，如果它咨询某个 SIP 注册服务器），则 SHOULD 在处理该请求的期间内监视该信息源。随着新位置变得可用，SHOULD 将其加入目标集合。同上，任何给定的 URI MUST NOT 被多次加入集合。

只允许把某个 URI 加入集合一次，这减少了不必要的网络流量；而在纳入来自重定向请求的联系地址的情形下，还能防止无限递归。

例如，一种最简的位置服务是“no-op”（空操作），即目标 URI 与进入请求的 URI 相同。该请求被发送到某个特定的下一跳代理以便进一步处理。在第 16.6 节第 6 项的请求转发过程中，该下一跳的身份（以 SIP 或 SIPS URI 表示）作为最顶层的 Route 头字段值插入到请求中。

如果 Request-URI 指示的资源在本代理上不存在，则代理 MUST 返回 404（Not Found，未找到）响应。

如果在应用上述全部步骤之后目标集合仍为空，则代理 MUST 返回一个错误响应，其 SHOULD 为 480（Temporarily Unavailable，暂时不可用）响应。

<a id="sec-16.6"></a>

### 16.6 请求转发

一旦目标集合非空，代理 MAY 就开始转发该请求。有状态代理 MAY 以任意顺序处理该集合。它 MAY 串行地处理多个目标，允许每个客户端事务在其下一个开始之前完成。它 MAY 并行地对集合中的每个目标启动客户端事务。它也可以任意地把集合分成若干组，串行地处理各组，并并行地处理每组内的目标。

一种常见的排序机制是使用从 Contact 头字段获得的目标的 qvalue 参数（见第 20.10 节）。目标按 qvalue 从高到低处理。qvalue 相同的目标可以并行处理。

有状态代理必须有一种机制，在响应到达时维护目标集合，并把发往各转发请求的响应与原始请求关联起来。为便于本模型描述，这一机制是代理层在转发第一个请求之前创建的“响应上下文”（response context）。

对每个目标，代理按以下步骤转发请求：

1. 制作所收到请求的一份副本

2. 更新 Request-URI

3. 更新 Max-Forwards 头字段

4. 可选地添加一个 Record-Route 头字段值

5. 可选地添加附加头字段

6. 后处理路由信息

7. 确定下一跳地址、端口和传输

8. 添加一个 Via 头字段值

9. 如有必要，添加一个 Content-Length 头字段

10. 转发新请求

11. 设置定时器 C

上述每一步详述如下：

1. 复制请求

代理从所收到请求的一份副本开始。该副本初始时 MUST 包含所收到请求的全部头字段。下文处理中未详述的字段 MUST NOT 被删除。该副本 SHOULD 保持所收到请求中头字段的顺序。代理 MUST NOT 重排具有相同字段名的字段值（见第 7.3.1 节）。代理 MUST NOT 增加、修改或删除消息体。

实际实现不必真的执行复制；首要要求是对每个下一跳的处理都是从同一个请求开始的。

2. Request-URI

副本起始行中的 Request-URI MUST 被替换为针对该目标的 URI。如果该 URI 含有任何在 Request-URI 中不允许的参数，则 MUST 删除这些参数。

这正是代理角色的核心所在。这是代理把请求路由向其目的地的机制。

在某些情形下，收到的 Request-URI 未经修改即被放入目标集合。对该目标而言，上面的替换实际上是一个空操作。

3. Max-Forwards

如果副本含有 Max-Forwards 头字段，则代理 MUST 将其值减一（1）。

如果副本不含 Max-Forwards 头字段，则代理 MUST 添加一个，其字段值 SHOULD 为 70。

某些现有 UA 不会在请求中提供 Max-Forwards 头字段。

4. Record-Route

如果本代理希望留在由该请求创建的对话（假定该请求创建了一个对话）中后续请求的路径上，则它 MUST 在副本中、任何现有 Record-Route 头字段值之前插入一个 Record-Route 头字段值，即使已经存在 Route 头字段也要如此。

建立对话的请求可能含有预置的 Route 头字段。

如果该请求已经是一个对话的一部分，则当代理希望留在该对话中后续请求的路径上时，它 SHOULD 插入一个 Record-Route 头字段值。在第 12 节所述的一般端点操作中，这些 Record-Route 头字段值不会对端点所使用的路由集产生任何影响。

如果代理选择不向已经属于某个对话的请求插入 Record-Route 头字段值，它将不会留在路径上。然而，当某个已发生故障的端点重构该对话时，它就会被从路径中移除。

代理 MAY 向任何请求插入一个 Record-Route 头字段值。如果该请求不发起对话，端点将忽略该值。关于端点如何使用 Record-Route 头字段值来构造 Route 头字段的细节，见第 12 节。

请求路径上的每个代理各自独立地决定是否添加一个 Record-Route 头字段值——请求中存在 Record-Route 头字段并不迫使该代理必须添加值。

放入 Record-Route 头字段值中的 URI MUST 是一个 SIP 或 SIPS URI。该 URI MUST 包含 lr 参数（见第 19.1.1 节）。对于请求被转发到的每个目的地，该 URI MAY 不同。该 URI SHOULD NOT 包含 transport 参数，除非代理知晓（例如在私有网络中）后续请求路径上的下一个下游网元支持该传输。

本代理提供的这个 URI 将被其他某个网元用于作出路由决策。该代理一般无法知道那个网元的能力，因此它必须自我限制于 SIP 实现的必备要素：SIP URI 以及 TCP 或 UDP 传输。

当对放入 Record-Route 头字段的 URI 应用 [4] 中的服务器位置过程时，该 URI MUST 能够解析到插入它的那个网元（或其合适的代表），以便后续请求到达同一个 SIP 网元。如果 Request-URI 含有 SIPS URI，或者在（第 6 条的后处理之后的）最顶层 Route 头字段值含有 SIPS URI，则放入 Record-Route 头字段的 URI MUST 是一个 SIPS URI。此外，如果该请求不是通过 TLS 接收的，则代理 MUST 插入一个 Record-Route 头字段。与此类似，如果某个代理通过 TLS 接收了一个请求，但生成的请求在 Request-URI 或（第 6 条的后处理之后的）最顶层 Route 头字段值中不含 SIPS URI，则该代理 MUST 插入一个非 SIPS URI 的 Record-Route 头字段。

位于安全边界上的代理必须始终留在该边界上，贯穿整个对话。

如果放入 Record-Route 头字段的 URI 在响应中回传时需要被重写，则该 URI MUST 具有足够的区分度，以便届时能被定位。（该请求可能螺旋式地多次经过本代理，从而导致添加多个 Record-Route 头字段值。）第 16.7 节第 8 项推荐了一种使该 URI 具有充分区分度的机制。

代理 MAY 在 Record-Route 头字段值中包含参数。这些参数会在对该请求的某些响应（例如对 INVITE 的 200（OK）响应）中被回显。此类参数可用于把状态保存在消息中而不是代理中。

如果代理需要留在任何类型对话（例如跨越防火墙的对话）的路径上，它 SHOULD 对每个其方法不被理解的请求添加一个 Record-Route 头字段值，因为该方法可能具有对话语义。

代理放入 Record-Route 头字段的 URI 仅在其所在的该事务创建的对话的存续期内有效。例如，有对话状态的代理 MAY 在该对话终止之后拒绝接受在 Request-URI 中带有该值的后续请求。无对话状态的代理当然无法知道对话何时终止，但它们 MAY 在该值中编码足够的信息，以便将其与后续请求的对话标识符进行比较，并 MAY 拒绝与这些信息不匹配的请求。端点 MUST NOT 在其被提供所在的对话之外使用从 Record-Route 头字段获得的 URI。关于端点使用 Record-Route 头字段的更多信息，见第 12 节。

某些服务需要 record-routing，因为代理需要观察对话中的所有消息。然而，它会降低处理速度并损害可扩展性，因此代理只应在某个特定服务需要时才进行 record-route。

Record-Route 过程的设计适用于任何发起对话的 SIP 请求。本规范中唯一的这类请求是 INVITE，但协议扩展 MAY 定义其他请求。

5. 添加附加头字段

此时代理 MAY 向副本添加任何其他适当的头字段。

6. 后处理路由信息

代理可能有一条本地策略，要求请求在交付给目的地之前必须访问一组特定的代理。代理 MUST 确保所有此类代理都是松散路由器（loose router）。一般只有在这些代理位于同一管理域内时才能确定这一点。这组代理由一组 URI 表示（其中每个 URI 都含有 lr 参数）。如果副本中存在 Route 头字段，则该集合 MUST 被压入其任何现有值之前；如果不存在 Route 头字段，则 MUST 添加一个含有该 URI 列表的 Route 头字段。

如果代理有一条本地策略要求该请求访问某一个特定代理，那么除了把某个 Route 值压入 Route 头字段之外，另一种做法是绕过下文第 10 项的转发逻辑，直接向该特定代理的地址、端口和传输发送该请求。如果该请求含有一个 Route 头字段，则 MUST NOT 使用这种做法，除非已知下一跳代理是松散路由器。否则可以采用这种做法，但上述 Route 插入机制因其稳健性、灵活性、通用性和操作一致性而更受青睐。此外，如果 Request-URI 含有 SIPS URI，则 MUST 使用 TLS 与该代理通信。

如果副本含有 Route 头字段，则代理 MUST 检查其第一个值中的 URI。如果该 URI 不含 lr 参数，则代理 MUST 对副本作如下修改：

```text
-  The proxy MUST place the Request-URI into the Route header
   field as the last value.
```

```text
-  The proxy MUST then place the first Route header field value
   into the Request-URI and remove that value from the Route
   header field.
```

把 Request-URI 追加到 Route 头字段是用于让该 Request-URI 中的信息穿过严格路由网元的机制的一部分。把 Route 头字段的第一个值“弹出”到 Request-URI 中，就按严格路由网元期望接收的格式格式化了消息（其自身 URI 位于 Request-URI 中，下一个要访问的位置位于 Route 头字段的第一个值中）。

7. 确定下一跳地址、端口和传输

代理可能有一条本地策略，要把请求发送到某个特定的 IP 地址、端口和传输，而不论 Route 和 Request-URI 的取值如何。如果代理不能确定该 IP 地址、端口和传输对应的服务器是松散路由器，则 MUST NOT 使用此类策略。不过，这种通过某个特定下一跳发送请求的机制不被推荐（NOT RECOMMENDED）；正如上文所述，为此目的应当改用 Route 头字段。

在缺少此类覆盖性机制时，代理如下所述应用 [4] 中列出的过程来确定将请求发往何处。如果代理已按上文第 6 步所述把请求重新格式化以发送给严格路由网元，则代理 MUST 把这些过程应用于该请求的 Request-URI。否则，如果存在 Route 头字段，代理 MUST 把这些过程应用于 Route 头字段中的第一个值，否则应用于 Request-URI。这些过程将产生一个有序的（地址、端口、传输）元组集合。无论把哪个 URI 用作 [4] 过程的输入，只要 Request-URI 指明了 SIPS 资源，代理 MUST 按输入 URI 为 SIPS URI 来遵循 [4] 的过程。

如 [4] 所述，代理 MUST 尝试把消息交付给该集合中的第一个元组，并按顺序遍历该集合，直到交付尝试成功为止。

对每个尝试的元组，代理 MUST 按适合于该元组的格式来格式化消息，并使用新的客户端事务按第 8 步至第 10 步所述发送该请求。

由于每次尝试都使用一个新的客户端事务，它代表一个新的 branch（分支）。因此，第 8 步中插入的 Via 头字段所提供的 branch 参数对每次尝试 MUST 都不同。

如果客户端事务报告发送请求失败，或者其状态机报告超时，则代理继续尝试该有序集合中的下一个地址。如果该有序集合已用完，则该请求无法被转发给该目标集合中的这个网元。代理无需在响应上下文中放入任何内容，但在其他方面表现得如同该目标集合中的这个网元返回了 408（Request Timeout，请求超时）最终响应一样。

8. 添加一个 Via 头字段值

代理 MUST 在副本中、现有 Via 头字段值之前插入一个 Via 头字段值。该值的构造遵循第 8.1.1.7 节的相同指南。这意味着代理将计算它自己的 branch 参数，该参数对该 branch 而言是全局唯一的，并含有必需的魔法 cookie。注意，这意味着对一个螺旋式或成环地经过某代理的请求的不同实例而言，branch 参数将是不同的。

选择检测环路的代理在其用于构造 branch 参数的值上还有一项额外约束。选择检测环路的代理 SHOULD 创建一个可由实现分成两部分的 branch 参数。第一部分 MUST 满足上文所述第 8.1.1.7 节的约束。第二部分用于执行环路检测，并区分环路与螺旋。

环路检测的做法是验证：当一个请求返回给某个代理时，那些对请求处理有影响的字段没有发生变化。放入 branch 参数这一部分的值 SHOULD 反映所有这些字段（包括任何 Route、Proxy-Require 和 Proxy-Authorization 头字段）。这是为了确保：如果该请求被路由回该代理且其中一个字段发生变化，则它被视为螺旋而非环路（见第 16.3 节）。构造该值的一种常见方式是：对 To tag、From tag、Call-ID 头字段、收到请求的 Request-URI（转换之前）、最顶层 Via 头，以及来自 CSeq 头字段的序列号，再加上可能存在的任何 Proxy-Require 和 Proxy-Authorization 头字段，计算一个密码学哈希。计算哈希所用的算法与实现相关，但以十六进制表示的 MD5（RFC 1321 [35]）是一个合理的选择。（token 不允许使用 Base64。）

如果代理希望检测环路，则它所提供的 "branch" 参数 MUST 依赖于所有影响请求处理的信息，包括进入的 Request-URI 以及影响该请求准入或路由的任何头字段。这对于区分成环的请求与在返回本服务器之前路由参数已发生变化的请求是必要的。

请求方法 MUST NOT 包含在 branch 参数的计算中。特别地，CANCEL 和（针对非 2xx 响应的）ACK 请求 MUST 具有与其所取消或确认的相应请求相同的 branch 值。branch 参数在处理这些请求的服务器上用于关联这些请求（见第 17.2.3 节和第 9.2 节）。

<a id="upd-RFC5393-4-2-1"></a>

> **【更新块 RFC5393-4.2.1】**
>
> - **依据**：RFC 5393 §4.2.1
> - **对象**：RFC 3261 §16.6 第8项 (Add a Via header field value)
> - **类型**：替换 (§16.6 第8项)
> - **说明**：branch 值分为两部分：第二部分取决于影响路由处理的字段，用于循环检测。
>
> ---
>
> [替换 §16.6 第8项 "Add a Via header field value"]
>
> ```text
> 8.  Add a Via Header Field Value
>
> The proxy MUST insert a Via header field value into the copy before
> the existing Via header field values.  The construction of this value
> follows the same guidelines of Section 8.1.1.7.  This implies that
> the proxy will compute its own branch parameter, which will be
> globally unique for that branch, and will contain the requisite magic
> cookie.  Note that following only the guidelines in Section 8.1.1.7
> will result in a branch parameter that will be different for
> different instances of a spiraled or looped request through a proxy.
>
> Proxies required to perform loop detection by RFC 5393 have an
> additional constraint on the value they place in the Via header
> field.  Such proxies SHOULD create a branch value separable into two
> parts in any implementation-dependent way.
>
> The remainder of this section's description assumes the existence of
> these two parts.  If a proxy chooses to employ some other mechanism,
> it is the implementer's responsibility to verify that the detection
> properties defined by the requirements placed on these two parts are
> achieved.
>
> The first part of the branch value MUST satisfy the constraints of
> Section 8.1.1.7.  The second part is used to perform loop detection
> and distinguish loops from spirals.
>
> This second part MUST vary with any field used by the location
> service logic in determining where to retarget or forward this
> request.  This is necessary to distinguish looped requests from
> spirals by allowing the proxy to recognize if none of the values
> affecting the processing of the request have changed.  Hence, the
> second part MUST depend at least on the received Request-URI and any
> Route header field values used when processing the received request.
> Implementers need to take care to include all fields used by the
> location service logic in that particular implementation.
>
> This second part MUST NOT vary with the request method.  CANCEL and
> non-200 ACK requests MUST have the same branch parameter value as the
> corresponding request they cancel or acknowledge.  This branch
> parameter value is used in correlating those requests at the server
> handling them (see Sections 17.2.3 and 9.2).
> ```
>
> [附注] RFC 5393 另定义 Max-Breadth 头字段与 440 (Max-Breadth Exceeded)响应，见 §20/§21 更新块。

9. 如有必要，添加一个 Content-Length 头字段

如果该请求将使用基于流的传输发送到下一跳，且副本中不含 Content-Length 头字段，则代理 MUST 插入一个带有该请求消息体正确值的 Content-Length 头字段（见第 20.14 节）。

10. 转发请求

有状态代理 MUST 按第 17.1 节所述为该请求创建一个新的客户端事务，并指示该事务使用第 7 步中确定的地址、端口和传输来发送该请求。

11. 设置定时器 C

为处理 INVITE 请求始终不产生最终响应的情形，TU 使用一个称为定时器 C（timer C）的定时器。当 INVITE 请求被代理时，MUST 为每个客户端事务设置定时器 C。该定时器 MUST 大于 3 分钟。第 16.7 节第 2 项讨论了该定时器如何随临时响应而更新，第 16.8 节讨论了它触发时的处理。

<a id="sec-16.7"></a>

### 16.7 响应处理

当某个网元收到响应时，它首先尝试定位一个与该响应匹配的客户端事务（第 17.1.3 节）。如果未找到，则该网元 MUST 以无状态代理（如下文所述）的方式处理该响应（即使它是一个信息性响应）。如果找到了匹配，该响应被交给该客户端事务。

对未找到客户端事务（或者更一般地说，没有任何已发送过相关请求的认知）的响应进行转发，可以提高稳健性。特别地，它确保对 INVITE 请求的“迟到”2xx 响应被正确转发。

当客户端事务把响应交给代理层时，MUST 进行以下处理：

<a id="upd-RFC4320-4-2"></a>

> **【更新块 RFC4320-4.2】**
>
> - **依据**：RFC 4320 §4.2
> - **对象**：RFC 3261 §16.7 (non-INVITE 响应处理)
> - **类型**：补充 (禁止转发迟到 non-INVITE 响应)
> - **说明**：transaction-stateful 代理转发 non-INVITE 响应前须有未终止的匹配事务。
>
> ---
>
> **[补充]**
>
> ```text
> A transaction-stateful SIP proxy MUST NOT send any response to a
> non-INVITE request unless it has a matching server transaction that
> is not in the Terminated state.  As a consequence, this proxy will
> not forward any "late" non-INVITE responses (RFC 4320 §4.2).
> ```
>
> [关联] RFC 6026 §7.3 将同一原则推广到所有响应：事务有状态代理收到响应时须将其事务标识与现存事务状态机比对，无匹配者 MUST NOT 转发。

<a id="upd-RFC6026-8-2"></a>

> **【更新块 RFC6026-8.2】**
>
> - **依据**：RFC 6026 §8.2
> - **对象**：RFC 3261 §16.7 第1、2段
> - **类型**：替换 (§16.7 第1、2段)
> - **说明**：无匹配客户端事务的响应不得再被转发(含迟到的 2xx)。
>
> ---
>
> **[替换 §16.7 第1、2段]**
>
> ```text
> When a response is received by an element, it first tries to
> locate a client transaction (Section 17.1.3) matching the
> response.  If a transaction is found, the response is handed to
> the client transaction.  If none is found, the element MUST NOT
> forward the response.
> ```
>
> [说明] 原文要求无匹配事务时按 stateless proxy 转发，并称这有利于“迟到2xx”的转发；RFC 6026 反转为 MUST NOT 转发 (安全考虑：防伪造 strays)。

1. 找到相应的响应上下文

2. 针对临时响应更新定时器 C

3. 去掉最顶层的 Via

4. 把该响应加入响应上下文

5. 检查该响应是否应当立即转发

6. 必要时从响应上下文中选择最佳的最终响应

如果在与该响应上下文关联的每个客户端事务都已终止之后仍未转发任何最终响应，则代理必须从它迄今所见过的响应中选择并转发“最佳的”响应。

对每个被转发的响应，MUST 执行以下处理。对每个请求很可能会有不止一个响应被转发：至少包括每个临时响应和一个最终响应。

7. 如有必要，聚合认证头字段值

8. 可选地重写 Record-Route 头字段值

9. 转发该响应

10. 生成任何必要的 CANCEL 请求

上述每一步详述如下：

1. 找到上下文

代理使用第 16.6 节所述的关键字，定位它在转发原始请求之前所创建的“响应上下文”。其余处理步骤都在该上下文中进行。

2. 针对临时响应更新定时器 C

对于 INVITE 事务，如果该响应是状态码在 101 至 199（含）范围内的临时响应（即除 100 之外的任何临时响应），则代理 MUST 为该客户端事务重置定时器 C。该定时器 MAY 被重置为不同的值，但该值 MUST 大于 3 分钟。

3. Via

代理从响应中去掉最顶层的 Via 头字段值。

如果响应中不再保留任何 Via 头字段值，则该响应是发给本网元的，MUST NOT 被转发。本节所述的其余处理不针对该消息执行，而是遵循第 8.1.3 节所述的 UAC 处理规则（传输层处理已经发生）。

例如，当该网元按第 10 节所述生成 CANCEL 请求时，就会出现这种情况。

4. 把响应加入上下文

收到的最终响应被保存在响应上下文中，直到与该上下文关联的服务器事务上生成了一个最终响应为止。该响应可能是将在该服务器事务上返回的候选最佳最终响应。即使该响应未被选中，在形成最佳响应时也可能需要来自该响应的信息。

如果代理选择通过把 3xx 响应中的任何联系地址加入目标集合来对它们进行递归，则它 MUST 在把该响应加入响应上下文之前把这些联系地址从响应中删除。然而，如果原始请求的 Request-URI 是 SIPS URI，则代理 SHOULD NOT 递归到非 SIPS URI。如果代理对 3xx 响应中的所有联系地址都进行递归，则该代理 SHOULD NOT 把由此得到的不含联系地址的响应加入响应上下文。

在把响应加入响应上下文之前先删除联系地址，可防止上游的下一个网元重试本代理已经尝试过的位置。

3xx 响应可能含有 SIP、SIPS 和非 SIP URI 的混合。代理可以选择对 SIP 和 SIPS URI 进行递归，并把其余部分放入响应上下文中以便返回，可能出现在最终响应中。

如果代理收到针对某个请求的 416（Unsupported URI Scheme，不支持的 URI 方案）响应，该请求的 Request-URI 方案不是 SIP，但最初收到的请求中的方案是 SIP 或 SIPS（即该代理在代理某个请求时把方案从 SIP 或 SIPS 改成了别的方案），则代理 SHOULD 向目标集合添加一个新的 URI。该 URI SHOULD 是刚刚尝试过的那个非 SIP URI 的 SIP URI 形式。对于 tel URL，这可以通过把 tel URL 中的 telephone-subscriber 部分放入 SIP URI 的 user 部分、并把 hostpart 设置为先前的请求所发往的域来实现。关于从 tel URL 构造 SIP URI 的更多细节，见第 19.1.6 节。

与 3xx 响应类似，如果代理通过改试某个 SIP 或 SIPS URI 来对 416 进行“递归”，则该 416 响应 SHOULD NOT 被加入响应上下文。

5. 检查响应是否应转发

在服务器事务上尚未发送最终响应之前，以下响应 MUST 被立即转发：

- 除 100（Trying）之外的任何临时响应

- 任何 2xx 响应

如果收到一个 6xx 响应，则它不会被立即转发，但有状态代理 SHOULD 按第 10 节所述取消所有待处理的客户端事务，并且 MUST NOT 在此上下文中创建任何新的分支。

这是与 RFC 2543 相比的变化，后者规定代理应立即转发 6xx 响应。对于 INVITE 事务，那种做法存在一个问题：另一个分支上可能到达 2xx 响应，此时代理将不得不转发该 2xx。结果是 UAC 可能收到一个 6xx 响应后又收到一个 2xx 响应，而这种情形绝不应被允许发生。在新规则下，收到 6xx 时，代理将发出一个 CANCEL 请求，这通常会导致所有未完成的客户端事务返回 487 响应，然后此时才把该 6xx 向上游转发。

在服务器事务上已经发送最终响应之后，以下响应 MUST 被立即转发：

- 对 INVITE 请求的任何 2xx 响应

有状态代理 MUST NOT 立即转发任何其他响应。特别地，有状态代理 MUST NOT 转发任何 100（Trying）响应。那些作为稍后要转发的“最佳”响应候选的响应，已按“把响应加入上下文”步骤所述收集起来。

任何被选择立即转发的响应 MUST 按“聚合授权头字段值”到“Record-Route”这些步骤所述进行处理。

此步骤与下一步骤一起，确保有状态代理对非 INVITE 请求恰好转发一个最终响应，而对 INVITE 请求则要么恰好转发一个非 2xx 响应，要么转发一个或多个 2xx 响应。

6. 选择最佳响应

如果按上述规则没有任何最终响应被立即转发，且该响应上下文中的所有客户端事务都已终止，则有状态代理 MUST 向该响应上下文的服务器事务发送一个最终响应。

有状态代理 MUST 在已收到并保存在响应上下文中的那些响应中选择“最佳的”最终响应。

如果上下文中没有任何最终响应，则代理 MUST 向服务器事务发送 408（Request Timeout，请求超时）响应。

否则，代理 MUST 从保存在响应上下文中的响应中转发一个响应。如果上下文中存在 6xx 类响应，它 MUST 从 6xx 类响应中选择。如果不存在 6xx 类响应，则代理 SHOULD 从响应上下文中保存的最低响应类中选择。代理 MAY 在该选定的类内选择任何响应。如果选择了 4xx 类，则代理 SHOULD 优先选择那些提供了影响该请求重新提交的信息的响应，例如 401、407、415、420 和 484。

收到 503（Service Unavailable，服务不可用）响应的代理 SHOULD NOT 将其向上游转发，除非它能确定它此后可能代理的任何后续请求也会产生 503。换言之，转发 503 意味着该代理知道它无法处理任何请求，而不仅仅是产生该 503 的那个 Request-URI 对应的请求。如果唯一收到的响应是 503，则代理 SHOULD 生成一个 500 响应并向上游转发。

被转发的响应 MUST 按“聚合授权头字段值”到“Record-Route”这些步骤所述进行处理。

例如，如果代理把某个请求转发到 4 个位置，并收到了 503、407、501 和 404 响应，它可以选择转发 407（Proxy Authentication Required，需要代理认证）响应。

1xx 和 2xx 响应可能参与对话的建立。当请求不含 To tag 时，UAC 使用响应中的 To tag 来区分对某个创建对话的请求的多个响应。如果请求不含 tag，代理 MUST NOT 向 1xx 或 2xx 响应的 To 头字段插入 tag。代理 MUST NOT 修改 1xx 或 2xx 响应的 To 头字段中的 tag。

由于代理不能向对某个不含 tag 的请求的 1xx 响应的 To 头字段插入 tag，它无法自行发出非 100 的临时响应。不过，它可以把该请求分支到与该代理共享同一网元的某个 UAS。这个 UAS 可以返回它自己的临时响应，从而与该请求的发起方进入一个早期对话。该 UAS 不必是与代理分离的独立进程，它可以是与代理在同一代码空间中实现的虚拟 UAS。

3-6xx 响应是逐跳交付的。当发出 3-6xx 响应时，该网元实际上在充当 UAS，发出它自己的响应，通常基于从下游网元收到的响应。当把 3-6xx 响应原样转发给一个不含 To tag 的请求时，网元 SHOULD 保留该 To tag。

对于任何含有 To tag 的请求，代理 MUST NOT 修改任何被转发的响应中的 To tag。

尽管代理替换被转发的 3-6xx 响应中的 To tag 对上游网元来说并无区别，但保留原 tag 可能有助于调试。

当代理聚合来自多个响应的信息时，从其中选择 To tag 是任意的，而生成一个新的 To tag 可能使调试更容易。例如，在合并 401（Unauthorized，未授权）和 407（Proxy Authentication Required，需要代理认证）认证挑战时，或者在合并非加密和未认证的 3xx 响应中的 Contact 值时，就会出现这种情况。

7. 聚合授权头字段值

如果选定的响应是 401（Unauthorized，未授权）或 407（Proxy Authentication Required，需要代理认证），则代理 MUST 从本响应上下文中迄今收到的所有其他 401 和 407 响应中收集任何 WWW-Authenticate 和 Proxy-Authenticate 头字段值，并在转发之前不加修改地把它们添加到该响应中。所得的 401 或 407 响应可能含有若干个 WWW-Authenticate 和 Proxy-Authenticate 头字段值。

这是必要的，因为该请求被转发到的任何或所有目的地都可能要求提供凭据。客户端需要收到所有这些挑战，并在重试该请求时为它们逐一提供凭据。第 26 节给出了这种行为的动机。

8. Record-Route

如果选定的响应含有原本由本代理提供的 Record-Route 头字段值，则代理 MAY 选择在转发该响应之前重写该值。这使代理能够为上游的下一个网元和下游的网元分别提供指向它自己的不同 URI。代理可以出于任何理由选择使用这种机制。例如，它对多宿主（multi-homed）主机很有用。

如果代理是通过 TLS 接收该请求，而通过非 TLS 连接把它发出，则代理 MUST 把 Record-Route 头字段中的 URI 重写为 SIPS URI。如果代理是通过非 TLS 连接接收该请求，而通过 TLS 把它发出，则代理 MUST 把 Record-Route 头字段中的 URI 重写为 SIP URI。

<a id="upd-RFC5630-16-7"></a>

> **【更新块 RFC5630-16.7】**
>
> - **依据**：RFC 5630 附录 A
> - **对象**：RFC 3261 §16.7 第8项 Record-Route
> - **类型**：删除 (第二段)
> - **说明**：删除按入/出向 TLS 改写 Record-Route URI 的段落。
>
> ---
>
> [删除段落] RFC 5630 附录 A 规定：删除 §16.7 中描述 Record-Route 的第二段，即下列按入/出向是否使用 TLS 改写 Record-Route URI 的要求：
>
> ```text
> If the proxy received the request over TLS, and sent it out over a
> non-TLS connection, the proxy MUST rewrite the URI in the Record-
> Route header field to be a SIPS URI.  If the proxy received the
> request over a non-TLS connection, and sent it out over TLS, the
> proxy MUST rewrite the URI in the Record-Route header field to be a
> SIP URI.
> ```

代理提供的这个新 URI MUST 满足对请求中放入 Record-Route 头字段的 URI 的相同约束（见第 16.6 节第 4 步），但有以下修改：

该 URI SHOULD NOT 包含 transport 参数，除非代理知晓后续请求路径上的下一个上游（相对于下游而言）网元支持该传输。

当代理确实决定修改响应中的 Record-Route 头字段时，它所执行的操作之一就是定位它先前插入的那个 Record-Route 值。如果该请求是螺旋式经过的，且代理在螺旋的每次迭代中都插入了一个 Record-Route 值，那么在响应中（其必须在反方向上对应正确的迭代）定位正确的值就颇为棘手。上述规则建议，希望重写 Record-Route 头字段值的代理应向 Record-Route 头字段插入区分度足够的 URI，以便能够选出正确的那个来进行重写。实现这一点的一个被推荐（RECOMMENDED）的机制是：代理把一个标识该代理实例的唯一标识符附加到该 URI 的 user 部分。

当响应到达时，代理修改其标识符匹配该代理实例的第一个 Record-Route。修改的结果是得到一个 URI，其 user 部分不再追加这段数据。在下一次迭代时，同样的算法（找到带有该参数的最顶层 Record-Route 头字段值）将正确地取出该代理所插入的下一个 Record-Route 头字段值。

并非对代理添加了 Record-Route 头字段值的请求的每个响应都会含有 Record-Route 头字段。如果该响应确实含有 Record-Route 头字段，则它将含有该代理所添加的那个值。

9. 转发响应

在执行了“聚合授权头字段值”到“Record-Route”这些步骤所述的处理之后，代理 MAY 对选定的响应执行任何与特性相关的操纵。代理 MUST NOT 增加、修改或删除消息体。除非另有规定，代理 MUST NOT 删除第 16.7 节第 3 项所讨论的 Via 头字段值之外的任何头字段值。特别地，代理 MUST NOT 删除它在处理与该响应关联的请求时可能添加到下一个 Via 头字段值中的任何 "received" 参数。代理 MUST 把该响应交给与该响应上下文关联的服务器事务。这将导致该响应被发往此时最顶层 Via 头字段值中所指示的位置。如果该服务器事务已不再可用于处理该传输，则该网元 MUST 通过把该响应发给服务器传输来以无状态方式转发它。服务器事务可能表示发送响应失败，或者在其状态机中发出超时信号。这些错误将视情况为了诊断目的而被记录，但协议不要求代理采取任何补救措施。

<a id="upd-RFC6026-8-3"></a>

> **【更新块 RFC6026-8.3】**
>
> - **依据**：RFC 6026 §8.3
> - **对象**：RFC 3261 §16.7 第9项第1段
> - **类型**：替换 (句子)
> - **说明**：服务器事务不可用时应丢弃响应，而非无状态转发。
>
> ---
>
> **[替换 §16.7 第9项第1段中的句子]**
>
> 原文:
>
> ```text
> If the server transaction is no longer available to handle the
> transmission, the element MUST forward the response statelessly by
> sending it to the server transport.
> ```
>
> 更新为:
>
> ```text
> If the server transaction is no longer available to handle the
> transmission, the response is simply discarded.
> ```

代理 MUST 保持该响应上下文，直到其所有关联事务都已终止为止，即使在转发最终响应之后也是如此。

10. 生成 CANCEL

如果被转发的响应是一个最终响应，则代理 MUST 为与该响应上下文关联的所有待处理的客户端事务生成一个 CANCEL 请求。当代理收到 6xx 响应时，它也 SHOULD 为与该响应上下文关联的所有待处理的客户端事务生成 CANCEL 请求。待处理的客户端事务是指已收到临时响应但尚未收到最终响应（即处于 proceeding（进行中）状态），且尚未为其生成关联 CANCEL 的事务。生成 CANCEL 请求在第 9.1 节中描述。

在转发最终响应时取消待处理的客户端事务这一要求，并不能保证端点不会收到对某个 INVITE 的多个 200（OK）响应。在 CANCEL 请求能够被发送和处理之前，多个分支上可能已经生成了 200（OK）响应。此外，可以合理预期未来的扩展可能覆盖这一发出 CANCEL 请求的要求。

<a id="sec-16.8"></a>

### 16.8 处理定时器 C

如果定时器 C 触发，则代理 MUST 或者用它选择的任何值重置该定时器，或者终止该客户端事务。如果该客户端事务已收到临时响应，则代理 MUST 生成一个与该事务匹配的 CANCEL 请求。如果该客户端事务尚未收到临时响应，则代理 MUST 表现得如同该事务收到了 408（Request Timeout，请求超时）响应一样。

允许代理重置定时器，使代理在定时器触发时能够依据当前条件（如利用率）动态地延长该事务的存活时间。

<a id="sec-16.9"></a>

### 16.9 处理传输错误

如果传输层在代理尝试转发请求时向代理通告错误（见第 18.4 节），则代理 MUST 表现得如同被转发的请求收到了 503（Service Unavailable，服务不可用）响应一样。

如果代理在转发响应时被告知出错，则它丢弃该响应。代理 SHOULD NOT 因该通告而对与该响应上下文关联的任何未完成的客户端事务进行取消。

如果代理取消其未完成的客户端事务，则一个恶意的或行为异常的客户端通过其 Via 头字段就可以导致所有事务失败。

<a id="sec-16.10"></a>

### 16.10 CANCEL 处理

有状态代理 MAY 在任何时候对它已生成的任何其他请求生成一个 CANCEL（但受制于按第 9.1 节所述收到针对该请求的临时响应）。当代理收到一个匹配的 CANCEL 请求时，它 MUST 取消与该响应上下文关联的任何待处理的客户端事务。

有状态代理 MAY 依据 INVITE 的 Expires 头字段所指定的时间到期，为待处理的 INVITE 客户端事务生成 CANCEL 请求。不过，这通常没有必要，因为所涉及的端点会自行处理指示事务的结束。

在有状态代理中，CANCEL 请求由其自身的服务器事务处理，但不会为它创建新的响应上下文。相反，代理层在其现有的响应上下文中搜索处理与该 CANCEL 相关联的请求的服务器事务。如果找到匹配的响应上下文，则该网元 MUST 立即向该 CANCEL 请求返回 200（OK）响应。在此情形下，该网元充当第 8.2 节定义的用户代理服务器。此外，该网元 MUST 按第 16.7 节第 10 步所述为该上下文中所有待处理的客户端事务生成 CANCEL 请求。

如果未找到响应上下文，则该网元没有任何关于可应用该 CANCEL 的请求的认知。它 MUST 以无状态方式转发该 CANCEL 请求（它此前可能已无状态地转发过该关联请求）。

<a id="sec-16.11"></a>

### 16.11 无状态代理

以无状态方式运行时，代理是简单的消息转发器。无状态运行时所执行的许多处理与有状态运行时相同。差异在此详述。

无状态代理没有任何事务的概念，也没有用于描述有状态代理行为的响应上下文的概念。相反，无状态代理直接从传输层（见第 18 节）获取消息，包括请求和响应。因此，无状态代理不会自行重传消息。不过，它们会转发它们收到的所有重传（它们无法区分重传与原始消息）。此外，在以无状态方式处理请求时，网元 MUST NOT 生成它自己的 100（Trying）或任何其他临时响应。

无状态代理 MUST 按第 16.3 节所述校验请求。

无状态代理 MUST 遵循第 16.4 节至第 16.5 节所述的请求处理步骤，但有以下例外：

- 无状态代理 MUST 从目标集合中选择一个且仅一个目标。该选择 MUST 只依赖于消息中的字段以及服务器的时不变属性。特别地，一个被重传的请求在每次被处理时 MUST 被转发到同一个目的地。此外，CANCEL 请求和（不带 Route 的）ACK 请求 MUST 产生与其关联的 INVITE 相同的选择。

无状态代理 MUST 遵循第 16.6 节所述的请求处理步骤，但有以下例外：

- 对 branch ID 在空间和时间上唯一性的要求同样适用于无状态代理。然而，无状态代理无法简单地用随机数生成器来计算 branch ID 的第一个组成部分，如第 16.6 节第 8 项所述。这是因为请求的重传必须具有相同的值，而无状态代理无法区分重传与原始请求。因此，使 branch 参数唯一的那个组成部分，在每次转发被重传的请求时必须相同。所以对于无状态代理，branch 参数 MUST 计算为消息参数的一个组合函数，而这些参数在重传时是不变的。

无状态代理 MAY 使用它希望的任何技术来保证其 branch ID 在各事务间的唯一性。不过，推荐（RECOMMENDED）采用以下过程。代理检查所收到请求最顶层 Via 头字段中的 branch ID。如果它以魔法 cookie 开头，则出站请求 branch ID 的第一个组成部分计算为所收到 branch ID 的哈希。否则，branch ID 的第一个组成部分计算为以下各项的哈希：最顶层 Via、To 头字段中的 tag、From 头字段中的 tag、Call-ID 头字段、CSeq 编号（但不含方法）以及所收到请求的 Request-URI。这些字段中总有一个会在两个不同事务之间发生变化。

- 第 16.6 节中规定的所有其他消息变换 MUST 对被重传的请求产生相同的变换结果。特别地，如果代理插入一个 Record-Route 值或把 URI 压入 Route 头字段，则它 MUST 在请求的重传中放入相同的值。与 Via branch 参数一样，这意味着这些变换 MUST 基于时不变的配置或该请求在重传时不变的性质。

- 无状态代理按第 16.6 节第 10 项对有状态代理所述的方式确定将请求转发到何处。该请求被直接发送到传输层，而不经过客户端事务。

由于无状态代理必须把被重传的请求转发到同一个目的地，并为它们添加完全相同的 branch 参数，因此它只能使用来自消息本身的信息以及时不变的配置数据来进行这些计算。如果配置状态不是时不变的（例如，路由表被更新），则在变更前后相当于事务超时窗口的一段时间内，任何可能受该变更影响的请求都可能无法以无状态方式转发。在该时间间隔内处理受影响请求的方法属于实现决策。一种常见的解决方案是以事务有状态方式转发它们。

无状态代理 MUST NOT 对 CANCEL 请求执行特殊处理。它们按上述规则与任何其他请求一样被处理。特别地，无状态代理对 CANCEL 请求应用的 Route 头字段处理与其对任何其他请求所应用的相同。

第 16.7 节所述的响应处理不适用于以无状态方式运行的代理。当响应到达无状态代理时，代理 MUST 检查第一个（最顶层）Via 头字段值中的 sent-by 值。如果该地址与该代理匹配（即它等于本代理此前插入到先前请求中的某个值），则代理 MUST 从响应中删除该头字段值，并把结果转发到下一个 Via 头字段值中所指示的位置。代理 MUST NOT 增加、修改或删除消息体。除非另有规定，代理 MUST NOT 删除任何其他头字段值。如果该地址不匹配该代理，则 MUST 静默地丢弃该消息。

<a id="sec-16.12"></a>

### 16.12 代理路由处理小结

在没有相反本地策略的情况下，代理对含有 Route 头字段的请求所执行的处理可概括为以下步骤。

1. 代理将检查 Request-URI。如果它指示的是本代理拥有的资源，则代理将用运行位置服务的结果替换它。否则，代理不更改 Request-URI。

2. 代理将检查最顶层 Route 头字段值中的 URI。如果它指示本代理，则代理把它从 Route 头字段中删除（该路由节点已经到达）。

3. 代理将把请求转发到最顶层 Route 头字段值中的 URI 所指示的资源，如果没有 Route 头字段，则转发到 Request-URI 所指示的资源。代理通过对该 URI 应用 [4] 中的过程来确定转发该请求时使用的地址、端口和传输。

如果请求路径上没有遇到严格路由网元，则 Request-URI 将始终指示该请求的目标。

<a id="sec-16.12.1"></a>

#### 16.12.1 示例

<a id="sec-16.12.1.1"></a>

##### 16.12.1.1 基本 SIP 梯形

本情形是基本的 SIP 梯形：U1 -&gt; P1 -&gt; P2 -&gt; U2，两个代理都做 record-routing。其流程如下。

U1 发送：

```text
INVITE sip:callee@domain.com SIP/2.0
Contact: sip:caller@u1.example.com
```

发给 P1。P1 是一个出站代理。P1 不负责 domain.com，因此它在 DNS 中查找该域并把请求发往那里。它还会添加一个 Record-Route 头字段值：

```text
INVITE sip:callee@domain.com SIP/2.0
Contact: sip:caller@u1.example.com
Record-Route: <sip:p1.example.com;lr>
```

P2 收到这个请求。它负责 domain.com，因此运行位置服务并重写 Request-URI。它还会添加一个 Record-Route 头字段值。此时没有 Route 头字段，因此它解析新的 Request-URI 以确定把请求发往何处：

```text
INVITE sip:callee@u2.domain.com SIP/2.0
Contact: sip:caller@u1.example.com
Record-Route: <sip:p2.domain.com;lr>
Record-Route: <sip:p1.example.com;lr>
```

位于 u2.domain.com 的被叫方收到该请求并以 200 OK 响应：

```text
SIP/2.0 200 OK
Contact: sip:callee@u2.domain.com
Record-Route: <sip:p2.domain.com;lr>
Record-Route: <sip:p1.example.com;lr>
```

位于 u2 的被叫方还将其对话状态的远端目标 URI 设置为 sip:caller@u1.example.com，并把其路由集设置为：

(`<sip:p2.domain.com;lr>`,`<sip:p1.example.com;lr>`)

该响应由 P2 经 P1 照常转发给 U1。现在，U1 将其对话状态的远端目标 URI 设置为 sip:callee@u2.domain.com，并把其路由集设置为：

(`<sip:p1.example.com;lr>`,`<sip:p2.domain.com;lr>`)

由于路由集中的所有元素都含有 lr 参数，U1 构造如下 BYE 请求：

```text
BYE sip:callee@u2.domain.com SIP/2.0
Route: <sip:p1.example.com;lr>,<sip:p2.domain.com;lr>
```

与任何其他网元（包括代理）一样，它使用 DNS 解析最顶层 Route 头字段值中的 URI，以确定把请求发往何处。该请求被发往 P1。P1 注意到它不负责 Request-URI 中所指示的资源，因此不更改它。它确实看到自己就是 Route 头字段中的第一个值，于是删除该值，并把请求转发给 P2：

```text
BYE sip:callee@u2.domain.com SIP/2.0
Route: <sip:p2.domain.com;lr>
```

P2 也注意到它不负责 Request-URI 所指示的资源（它负责的是 domain.com，而不是 u2.domain.com），因此不更改它。它确实在第一个 Route 头字段值中看到自己，于是删除该值，并基于对 Request-URI 的 DNS 查找把以下内容转发给 u2.domain.com：

```text
BYE sip:callee@u2.domain.com SIP/2.0
```

<a id="sec-16.12.1.2"></a>

##### 16.12.1.2 穿越严格路由代理

在本情形中，一个对话跨越四个代理建立，每个代理都添加 Record-Route 头字段值。第三个代理实现的是 RFC 2543 以及许多在研工作中所规定的严格路由过程。

U1-&gt;P1-&gt;P2-&gt;P3-&gt;P4-&gt;U2

到达 U2 的 INVITE 含有：

```text
INVITE sip:callee@u2.domain.com SIP/2.0
Contact: sip:caller@u1.example.com
Record-Route: <sip:p4.domain.com;lr>
Record-Route: <sip:p3.middle.com>
Record-Route: <sip:p2.example.com;lr>
Record-Route: <sip:p1.example.com;lr>
```

U2 以 200 OK 对其作出响应。此后，U2 基于第一个 Route 头字段值向 P4 发送如下 BYE 请求。

```text
BYE sip:caller@u1.example.com SIP/2.0
Route: <sip:p4.domain.com;lr>
Route: <sip:p3.middle.com>
Route: <sip:p2.example.com;lr>
Route: <sip:p1.example.com;lr>
```

P4 不负责 Request-URI 中所指示的资源，因此它会原样保留它。它注意到自己就是第一个 Route 头字段值中的网元，于是将其删除。然后它准备基于此时成为第一个 Route 头字段值的 sip:p3.middle.com 发送请求，但它注意到该 URI 不含 lr 参数，因此在发送之前，它把请求重新格式化为：

```text
BYE sip:p3.middle.com SIP/2.0
Route: <sip:p2.example.com;lr>
Route: <sip:p1.example.com;lr>
Route: <sip:caller@u1.example.com>
```

P3 是严格路由器，因此它把以下内容转发给 P2：

```text
BYE sip:p2.example.com;lr SIP/2.0
Route: <sip:p1.example.com;lr>
Route: <sip:caller@u1.example.com>
```

P2 看到 request-URI 是它先前放入 Record-Route 头字段中的某个值，因此在进一步处理之前，它把请求重写为：

```text
BYE sip:caller@u1.example.com SIP/2.0
Route: <sip:p1.example.com;lr>
```

P2 不负责 u1.example.com，因此它基于对 Route 头字段值的解析把请求发送给 P1。

P1 注意到自己就是最顶层 Route 头字段值中的网元，于是将其删除，结果为：

```text
BYE sip:caller@u1.example.com SIP/2.0
```

由于 P1 不负责 u1.example.com 且没有 Route 头字段，P1 将基于 Request-URI 把请求转发给 u1.example.com。

<a id="sec-16.12.1.3"></a>

##### 16.12.1.3 重写 Record-Route 头字段值

在本情形中，U1 和 U2 位于不同的私有命名空间中，它们通过代理 P1 进入一个对话，P1 充当这两个命名空间之间的网关。

U1-&gt;P1-&gt;U2

U1 发送：

```text
INVITE sip:callee@gateway.leftprivatespace.com SIP/2.0
Contact: <sip:caller@u1.leftprivatespace.com>
```

P1 使用其位置服务，并把以下内容发送给 U2：

```text
INVITE sip:callee@rightprivatespace.com SIP/2.0
Contact: <sip:caller@u1.leftprivatespace.com>
Record-Route: <sip:gateway.rightprivatespace.com;lr>
```

U2 把这个 200（OK）发回给 P1：

```text
SIP/2.0 200 OK
Contact: <sip:callee@u2.rightprivatespace.com>
Record-Route: <sip:gateway.rightprivatespace.com;lr>
```

P1 重写其 Record-Route 头参数，以提供一个对 U1 有用的值，并把以下内容发送给 U1：

```text
SIP/2.0 200 OK
Contact: <sip:callee@u2.rightprivatespace.com>
Record-Route: <sip:gateway.leftprivatespace.com;lr>
```

此后，U1 向 P1 发送如下 BYE 请求：

```text
BYE sip:callee@u2.rightprivatespace.com SIP/2.0
Route: <sip:gateway.leftprivatespace.com;lr>
```

P1 将其转发给 U2，内容为：

```text
BYE sip:callee@u2.rightprivatespace.com SIP/2.0
```

<a id="sec-17"></a>

## 17 事务

SIP 是一个事务型协议：各组件之间的交互以一系列相互独立的消息交换进行。具体而言，一个 SIP 事务由单个请求以及对该请求的任何响应组成，其中包括零个或多个临时响应以及一个或多个最终响应。在请求为 INVITE 的事务（称为 INVITE 事务）中，仅当最终响应不是 2xx 响应时，该事务才还包含 ACK。如果响应是 2xx，则该 ACK 不被视为该事务的一部分。

这种分离的原因植根于把所有对 INVITE 的 200（OK）响应交付给 UAC 的重要性。为了把它们全部交付给 UAC，仅由 UAS 承担重传它们的责任（见第 13.3.1.4 节），并且仅由 UAC 承担用 ACK 确认它们的责任（见第 13.2.2.4 节）。由于该 ACK 仅由 UAC 重传，它实际上被视为其自身的一个事务。

事务有客户端侧和服务器侧。客户端侧称为客户端事务，服务器侧称为服务器事务。客户端事务发送请求，服务器事务发送响应。客户端事务和服务器事务是嵌入在任意数量网元中的逻辑功能。具体而言，它们存在于用户代理和有状态代理服务器中。考虑第 4 节中的示例。在该示例中，UAC 执行客户端事务，其出站代理执行服务器事务。该出站代理还执行一个客户端事务，把请求发送给入站代理中的服务器事务。那个代理也执行一个客户端事务，它进而把请求发送给 UAS 中的服务器事务。这如图 4 所示。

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

无状态代理不含客户端事务或服务器事务。事务存在于一侧的 UA 或有状态代理与另一侧的 UA 或有状态代理之间。就 SIP 事务而言，无状态代理实际上是透明的。客户端事务的用途是从嵌入该客户端的网元（称该网元为“事务用户”，即 TU；它可以是 UA 或有状态代理）接收请求，并把该请求可靠地交付给服务器事务。

客户端事务还负责接收响应并将其交付给 TU，过滤掉任何响应重传或不允许的响应（例如对 ACK 的响应）。此外，在 INVITE 请求的情形下，客户端事务负责为任何接受请求的 2xx 响应最终响应生成 ACK 请求。

类似地，服务器事务的用途是从传输层接收请求并将其交付给 TU。服务器事务过滤来自网络的任何请求重传。服务器事务接受来自 TU 的响应并将其交付给传输层以便通过网络传输。在 INVITE 事务的情形下，它吸收针对除 2xx 响应之外的任何最终响应的 ACK 请求。

2xx 响应及其 ACK 受到特殊处理。该响应仅由 UAS 重传，其 ACK 仅由 UAC 生成。需要这种端到端处理，是为了让主叫方知道已接受该呼叫的用户的完整集合。由于这种特殊处理，2xx 响应的重传由 UA 核心而非事务层处理。同样，针对该 2xx 的 ACK 的生成也由 UA 核心处理。路径上的每个代理仅转发每个对 INVITE 的 2xx 响应及其对应的 ACK。

<a id="sec-17.1"></a>

### 17.1 客户端事务

客户端事务通过维护一个状态机来提供其功能。

TU 通过一个简单接口与客户端事务通信。当 TU 希望发起一个新事务时，它创建一个客户端事务，并把要发送的 SIP 请求以及发送到的 IP 地址、端口和传输交给它。客户端事务开始执行其状态机。有效响应从客户端事务被向上传递给 TU。

依据 TU 所传递请求的方法，有两种类型的客户端事务状态机。一种处理 INVITE 请求的客户端事务，这种状态机称为 INVITE 客户端事务。另一种处理除 INVITE 和 ACK 之外所有请求的客户端事务，称为非 INVITE 客户端事务。ACK 没有客户端事务。如果 TU 希望发送 ACK，它把 ACK 直接交给传输层以进行传输。

INVITE 事务与其他方法的事务不同，原因在于其持续时间较长。通常，应答 INVITE 需要人工输入。发送响应所预期的长延迟使得有必要采用三次握手。另一方面，其他方法的请求预期会迅速完成。由于非 INVITE 事务依赖两次握手，TU SHOULD 对非 INVITE 请求立即作出响应。

<a id="sec-17.1.1"></a>

#### 17.1.1 INVITE 客户端事务

<a id="sec-17.1.1.1"></a>

##### 17.1.1.1 INVITE 事务概述

INVITE 事务由三次握手组成。客户端事务发送 INVITE，服务器事务发送响应，客户端事务发送 ACK。对于不可靠传输（如 UDP），客户端事务以 T1 秒为起始间隔、每次重传后将间隔加倍的方式重传请求。T1 是对往返时间（RTT）的估计，其默认为 500 ms。这里描述的事务定时器几乎全部随 T1 成比例变化，改变 T1 会调整这些定时器的值。在可靠传输上请求不会被重传。收到 1xx 响应之后，重传全部停止，客户端等待进一步的响应。服务器事务可以发送额外的 1xx 响应，这些响应不由服务器事务可靠地传输。最终，服务器事务决定发送一个最终响应。对于不可靠传输，该响应被周期性地重传；对于可靠传输，它只被发送一次。对于在客户端事务处收到的每一个最终响应，客户端事务都发送一个 ACK，其目的是抑制该响应的重传。

<a id="sec-17.1.1.2"></a>

##### 17.1.1.2 形式化描述

INVITE 客户端事务的状态机如图 5 所示。当 TU 用 INVITE 请求发起新的客户端事务时，MUST 进入初始状态 "calling"（呼叫中）。客户端事务 MUST 把该请求交给传输层以进行传输（见第 18 节）。如果使用的是不可靠传输，则客户端事务 MUST 启动定时器 A，其值为 T1。如果使用的是可靠传输，则客户端事务 SHOULD NOT 启动定时器 A（定时器 A 控制请求重传）。对于任何传输，客户端事务 MUST 启动定时器 B，其值为 64\*T1 秒（定时器 B 控制事务超时）。

当定时器 A 触发时，客户端事务 MUST 通过把请求交给传输层来重传该请求，并 MUST 以 2\*T1 的值重置该定时器。在事务层上下文中，重传的形式定义是：取出此前发送给传输层的消息，并再次将其交给传输层。

当定时器 A 在 2\*T1 秒后触发时，MUST 再次重传该请求（假定该客户端事务仍处于此状态）。这一过程 MUST 继续，从而请求的重传间隔在每次发送后加倍。这些重传 SHOULD 只在客户端事务处于 "calling" 状态时进行。

T1 的默认值为 500 ms。T1 是对客户端事务与服务器事务之间 RTT 的估计。在封闭的、不允许一般 Internet 连接的私有网络中，网元 MAY（尽管不被推荐）使用更小的 T1 值。T1 MAY 选得更大，并且在事先已知（例如在高时延接入链路上）RTT 更大时，这是被推荐的（RECOMMENDED）。无论 T1 取何值，本节所述的重传指数退避 MUST 被使用。

如果当定时器 B 触发时客户端事务仍处于 "Calling" 状态，则客户端事务 SHOULD 通知 TU 已发生超时。客户端事务 MUST NOT 生成 ACK。64\*T1 的值等于在不可靠传输情形下发送请求七次所需的时间。

如果客户端事务处于 "Calling" 状态时收到临时响应，它转移至 "Proceeding"（进行中）状态。在 "Proceeding" 状态下，客户端事务 SHOULD NOT 再重传该请求。此外，该临时响应 MUST 被传递给 TU。在 "Proceeding" 状态下，任何进一步的临时响应 MUST 被向上传递给 TU。

当处于 "Calling" 或 "Proceeding" 状态时，收到状态码在 300-699 范围内的响应 MUST 使客户端事务转移至 "Completed"（已完成）状态。客户端事务 MUST 把收到的响应向上传递给 TU，并且客户端事务 MUST 生成一个 ACK 请求——即使传输是可靠的（从响应构造 ACK 的指南见第 17.1.1.3 节）——然后把该 ACK 交给传输层以进行传输。该 ACK MUST 被发送到原始请求所发送到的相同地址、端口和传输。客户端事务 SHOULD 在进入 "Completed" 状态时启动定时器 D，对于不可靠传输其值至少为 32 秒，对于可靠传输其值为零秒。定时器 D 反映了在使用不可靠传输时服务器事务能够保持在 "Completed" 状态的时间量。它等于 INVITE 服务器事务中的定时器 H，后者默认为 64\*T1。然而，客户端事务并不知道服务器事务正在使用的 T1 值，因此使用 32 秒这一绝对最小值，而不是让定时器 D 基于 T1。

在 "Completed" 状态期间收到的任何对最终响应的重传 MUST 导致把 ACK 重新交给传输层以进行重传，但新收到的响应 MUST NOT 被向上传递给 TU。响应的重传定义为：依据第 17.1.3 节的规则会匹配同一个客户端事务的任何响应。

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
```

```text
Figure 5: INVITE client transaction
```

如果当客户端事务处于 "Completed" 状态时定时器 D 触发，则客户端事务 MUST 移至 terminated（已终止）状态。

当处于 "Calling" 或 "Proceeding" 状态时，收到 2xx 响应 MUST 使客户端事务进入 "Terminated" 状态，并且该响应 MUST 被向上传递给 TU。对该响应的处理取决于该 TU 是代理核心还是 UAC 核心。UAC 核心将处理为该响应生成 ACK，而代理核心将始终把 200（OK）向上游转发。代理与 UAC 对 200（OK）的不同处理方式，正是它不在事务层中处理的原因。

客户端事务在进入 "Terminated" 状态的那一刻 MUST 被销毁。这实际上是保证正确运行所必需的。原因在于对 INVITE 的 2xx 响应受到不同处理：每个都由代理转发，而 UAC 中的 ACK 处理方式不同。因此，每个 2xx 都需要被传递给代理核心（以便它被转发）和被传递给 UAC 核心（以便它被确认）。不进行任何事务层处理。每当传输收到一个响应时，如果传输层找不到匹配的客户端事务（使用第 17.1.3 节的规则），该响应就被直接传递给核心。由于匹配的客户端事务已被第一个 2xx 销毁，后续的 2xx 将找不到匹配，因而被传递给核心。

<a id="upd-RFC6026-8-4"></a>

> **【更新块 RFC6026-8.4】**
>
> - **依据**：RFC 6026 §8.4
> - **对象**：RFC 3261 §17.1.1.2 (INVITE client transaction)
> - **类型**：替换 (§17.1.1.2 从第7段至本节末尾 + Figure 5)
> - **说明**：新增 Accepted 状态与 Timer M；2xx 不再使客户端事务立即终止。
>
> ---
>
> [替换 §17.1.1.2 第7段(以 "When in either" 开头)至本节末尾]
>
> ```text
> When in either the "Calling" or "Proceeding" states, reception of a
> response with status code from 300-699 MUST cause the client
> transaction to transition to "Completed".  The client transaction
> MUST pass the received response up to the TU, and the client
> transaction MUST generate an ACK request, even if the transport is
> reliable (guidelines for constructing the ACK from the response
> are given in Section 17.1.1.3), and then pass the ACK to the
> transport layer for transmission.  The ACK MUST be sent to the
> same address, port, and transport to which the original request
> was sent.
>
> The client transaction MUST start Timer D when it enters the
> "Completed" state for any reason, with a value of at least 32
> seconds for unreliable transports, and a value of zero seconds for
> reliable transports.  Timer D reflects the amount of time that the
> server transaction can remain in the "Completed" state when
> unreliable transports are used.  This is equal to Timer H in the
> INVITE server transaction, whose default is 64*T1, and is also
> equal to the time a UAS core will wait for an ACK once it sends a
> 2xx response.  However, the client transaction does not know the
> value of T1 in use by the server transaction or any downstream UAS
> cores, so an absolute minimum of 32 s is used instead of basing
> Timer D on T1.
>
> Any retransmissions of a response with status code 300-699 that
> are received while in the "Completed" state MUST cause the ACK to
> be re-passed to the transport layer for retransmission, but the
> newly received response MUST NOT be passed up to the TU.
>
> A retransmission of the response is defined as any response that
> would match the same client transaction based on the rules of
> Section 17.1.3.
>
> If Timer D fires while the client transaction is in the
> "Completed" state, the client transaction MUST move to the
> "Terminated" state.
>
> When a 2xx response is received while in either the "Calling" or
> "Proceeding" states, the client transaction MUST transition to the
> "Accepted" state, and Timer M MUST be started with a value of
> 64*T1.  The 2xx response MUST be passed up to the TU.  The client
> transaction MUST NOT generate an ACK to the 2xx response -- its
> handling is delegated to the TU.  A UAC core will send an ACK to
> the 2xx response using a new transaction.  A proxy core will
> always forward the 2xx response upstream.
>
> The purpose of the "Accepted" state is to allow the client
> transaction to continue to exist to receive, and pass to the TU,
> any retransmissions of the 2xx response and any additional 2xx
> responses from other branches of the INVITE if it forked
> downstream.  Timer M reflects the amount of time that the
> transaction user will wait for such messages.
>
> Any 2xx responses that match this client transaction and that are
> received while in the "Accepted" state MUST be passed up to the
> TU.  The client transaction MUST NOT generate an ACK to the 2xx
> response.  The client transaction takes no further action.
>
> If Timer M fires while the client transaction is in the "Accepted"
> state, the client transaction MUST move to the "Terminated" state.
>
> The client transaction MUST be destroyed the instant it enters the
> "Terminated" state.
> ```
>
> [RFC 6026 §8.4 新 Figure 5：INVITE client transaction]
>
> ```text
>                                  |INVITE from TU
>                Timer A fires     |INVITE sent      Timer B fires
>                Reset A,          V                 or Transport Err.
>                INVITE sent +-----------+           inform TU
>                  +---------|           |--------------------------+
>                  |         |  Calling  |                          |
>                  +-------->|           |-----------+              |
> 300-699                    +-----------+ 2xx       |              |
> ACK sent                      |  |       2xx to TU |              |
> resp. to TU                   |  |1xx              |              |
> +-----------------------------+  |1xx to TU        |              |
> |                                |                 |              |
> |                1xx             V                 |              |
> |                1xx to TU +-----------+           |              |
> |                +---------|           |           |              |
> |                |         |Proceeding |           |              |
> |                +-------->|           |           |              |
> |                          +-----------+ 2xx       |              |
> |         300-699             |    |     2xx to TU |              |
> |         ACK sent,  +--------+    +---------------+              |
> |         resp. to TU|                             |              |
> |                    |                             |              |
> |                    V                             V              |
> |              +-----------+                   +----------+       |
> +------------->|           |Transport Err.     |          |       |
>                | Completed |Inform TU          | Accepted |       |
>             +--|           |-------+           |          |-+     |
>     300-699 |  +-----------+       |           +----------+ |     |
>     ACK sent|    ^  |              |               |  ^     |     |
>             |    |  |              |               |  |     |     |
>             +----+  |              |               |  +-----+     |
>                     |Timer D fires |  Timer M fires|    2xx       |
>                     |-             |             - |    2xx to TU |
>                     +--------+     |   +-----------+              |
>    NOTE:                     V     V   V                          |
> Transitions                 +------------+                        |
> are labeled                 |            |                        |
> with the event              | Terminated |<-----------------------+
> over the action             |            |
> to take.                    +------------+
>                  Figure 5: INVITE client transaction
> ```

<a id="sec-17.1.1.3"></a>

##### 17.1.1.3 ACK 请求的构造

本节规定在客户端事务内发送的 ACK 请求的构造。为 2xx 生成 ACK 的 UAC 核心则 MUST 遵循第 13 节所述的规则。

由客户端事务构造的 ACK 请求 MUST 包含 Call-ID、From 和 Request-URI 的值，这些值 MUST 等于客户端事务交给传输层的请求（称其为 "original request"，即原始请求）中这些头字段的值。ACK 中的 To 头字段 MUST 等于被确认的响应中的 To 头字段，因此通常会因添加了 tag 参数而与原始请求中的 To 头字段不同。ACK MUST 含有一个单一的 Via 头字段，且该 Via 头字段 MUST 等于原始请求的最顶层 Via 头字段。ACK 中的 CSeq 头字段的序列号 MUST 与原始请求中的相同，但 method 参数 MUST 等于 "ACK"。

如果其响应正在被确认的 INVITE 请求含有 Route 头字段，则这些头字段 MUST 出现在 ACK 中。这是为了确保该 ACK 能够正确地被路由穿过任何下游无状态代理。

尽管任何请求 MAY 含有消息体，但 ACK 中的消息体是特殊的，因为即使该消息体不被理解，该请求也不能被拒绝。因此，不推荐（NOT RECOMMENDED）在针对非 2xx 的 ACK 中放置消息体；但如果确实放置了，则消息体类型被限制为曾出现在该 INVITE 中的任何类型，前提是对该 INVITE 的响应不是 415。如果是 415，则 ACK 中的消息体 MAY 为该 415 的 Accept 头字段中列出的任何类型。

例如，考虑以下请求：

```text
INVITE sip:bob@biloxi.com SIP/2.0
Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKkjshdyff
To: Bob <sip:bob@biloxi.com>
From: Alice <sip:alice@atlanta.com>;tag=88sja8x
Max-Forwards: 70
Call-ID: 987asjd97y7atg
CSeq: 986759 INVITE
```

针对该请求的非 2xx 最终响应的 ACK 请求如下所示：

```text
ACK sip:bob@biloxi.com SIP/2.0
Via: SIP/2.0/UDP pc33.atlanta.com;branch=z9hG4bKkjshdyff
To: Bob <sip:bob@biloxi.com>;tag=99sa0xk
From: Alice <sip:alice@atlanta.com>;tag=88sja8x
Max-Forwards: 70
Call-ID: 987asjd97y7atg
CSeq: 986759 ACK
```

<a id="sec-17.1.2"></a>

#### 17.1.2 非 INVITE 客户端事务

<a id="sec-17.1.2.1"></a>

##### 17.1.2.1 非 INVITE 事务概述

非 INVITE 事务不使用 ACK。它们是简单的请求-响应交互。对于不可靠传输，请求以 T1 为起始间隔、每次将间隔加倍直到达到 T2 的方式重传。如果收到临时响应，对于不可靠传输，重传继续进行，但间隔为 T2。服务器事务仅当收到请求的重传时，才重传它所发送的最后一个响应（该响应可以是临时响应或最终响应）。这正是为什么即使收到临时响应之后，请求重传仍需继续的原因：它们是为了确保最终响应的可靠交付。

与 INVITE 事务不同，非 INVITE 事务对 2xx 响应没有特殊处理。其结果是，对非 INVITE 请求的 2xx 响应只会有一个被交付给 UAC。

<a id="sec-17.1.2.2"></a>

##### 17.1.2.2 形式化描述

非 INVITE 客户端事务的状态机如图 6 所示。它与 INVITE 的状态机非常相似。

当 TU 用某个请求发起新的客户端事务时，进入 "Trying"（尝试中）状态。进入该状态时，客户端事务 SHOULD 设置定时器 F 使其在 64\*T1 秒后触发。该请求 MUST 被交给传输层以进行传输。如果使用不可靠传输，则客户端事务 MUST 设置定时器 E 使其在 T1 秒后触发。如果当仍处于该状态时定时器 E 触发，则重置该定时器，但这次其值为 MIN(2\*T1, T2)。当该定时器再次触发时，被重置为 MIN(4\*T1, T2)。这一过程继续，从而使重传以指数增长的间隔发生，并以 T2 为上限。T2 的默认值为 4 秒，它表示非 INVITE 服务器事务在不立即响应的情况下对一个请求作出响应所需的时长。对于 T1 和 T2 的默认值，这导致间隔为 500 ms、1 s、2 s、4 s、4 s、4 s，等等。

如果当客户端事务仍处于 "Trying" 状态时定时器 F 触发，则客户端事务 SHOULD 通知 TU 已超时，然后 SHOULD 进入 "Terminated" 状态。如果在 "Trying" 状态时收到临时响应，则该响应 MUST 被传递给 TU，然后客户端事务 SHOULD 移至 "Proceeding" 状态。如果在 "Trying" 状态时收到最终响应（状态码 200-699），则该响应 MUST 被传递给 TU，并且客户端事务 MUST 转移至 "Completed" 状态。

如果当处于 "Proceeding" 状态时定时器 E 触发，则请求 MUST 被交给传输层以进行重传，并且定时器 E MUST 被重置为 T2 秒。如果当处于 "Proceeding" 状态时定时器 F 触发，则 MUST 通知 TU 已超时，并且客户端事务 MUST 转移至 terminated 状态。如果在 "Proceeding" 状态时收到最终响应（状态码 200-699），则该响应 MUST 被传递给 TU，并且客户端事务 MUST 转移至 "Completed" 状态。

一旦客户端事务进入 "Completed" 状态，它 MUST 设置定时器 K：对于不可靠传输在 T4 秒后触发，对于可靠传输为零秒。 "Completed" 状态的存在的目的是缓冲可能收到的任何额外的响应重传（这正是为什么客户端事务仅在不可靠传输时才停留在该状态）。T4 表示网络在客户端事务与服务器事务之间清除消息所需的时间。T4 的默认值为 5 秒。依据第 17.1.3 节规定的规则，当一个响应匹配同一个事务时即为重传。如果当处于该状态时定时器 K 触发，则客户端事务 MUST 转移至 "Terminated" 状态。

一旦事务处于 terminated 状态，它 MUST 被立即销毁。

<a id="sec-17.1.3"></a>

#### 17.1.3 将响应匹配到客户端事务

当客户端的传输层收到一个响应时，它必须确定由哪个客户端事务来处理该响应，以便能够进行第 17.1.1 节和第 17.1.2 节的处理。为此使用最顶层 Via 头字段中的 branch 参数。一个响应在两个条件下匹配某个客户端事务：

1. 该响应最顶层 Via 头字段中的 branch 参数值，与创建该事务的请求最顶层 Via 头字段中的 branch 参数值相同。

2. 该响应中 CSeq 头字段的 method 参数与创建该事务的请求的方法相匹配。之所以需要该方法，是因为 CANCEL 请求构成一个不同的事务，却共享相同的 branch 参数值。

如果请求是通过多播发送的，它可能从不同服务器产生多个响应。这些响应在最顶层 Via 中都具有相同的 branch 参数，但 To tag 各不相同。依据上述规则，将使用收到的第一个响应，其他响应则被视为重传。这并非错误；多播 SIP 仅提供一种粗糙的、类似“单跳发现”的服务，其局限于处理单个响应。详见第 18.1.1 节。

<a id="sec-17.1.4"></a>

#### 17.1.4 处理传输错误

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
```

```text
Figure 6: non-INVITE client transaction
```

当客户端事务把请求交给传输层以便发送时，如果传输层指示失败，则遵循以下过程。

客户端事务 SHOULD 通知 TU 已发生传输失败，并且客户端事务 SHOULD 直接转移至 "Terminated" 状态。TU 将处理 [4] 中所描述的故障切换机制。

<a id="sec-17.2"></a>

### 17.2 服务器事务

服务器事务负责把请求交付给 TU，以及可靠地传输响应。它通过一个状态机来完成这一点。当收到一个请求且希望对该请求进行事务处理时，由核心创建服务器事务（并非总是如此）。

与客户端事务一样，该状态机取决于所收到的请求是否为 INVITE 请求。

<a id="sec-17.2.1"></a>

#### 17.2.1 INVITE 服务器事务

INVITE 服务器事务的状态图如图 7 所示。

当为某个请求构造服务器事务时，它进入 "Proceeding" 状态。服务器事务 MUST 生成 100（Trying）响应，除非它知道 TU 将在 200 ms 内生成临时响应或最终响应，在后一种情况下它 MAY 生成 100（Trying）响应。该临时响应对于迅速抑制请求重传、避免网络拥塞是必要的。100（Trying）响应按第 8.2.6 节的过程构造，但其中在响应 To 头字段中插入 tag（当请求中不存在 tag 时）由 MAY 降级为 SHOULD NOT。该请求 MUST 被传递给 TU。

TU 向服务器事务传递任意数量的临时响应。只要服务器事务处于 "Proceeding" 状态，其中每一个都 MUST 被交给传输层以进行传输。它们不由事务层可靠地发送（不由其重传），也不会导致服务器事务状态的改变。如果在 "Proceeding" 状态时收到请求的重传，则最近一次从 TU 收到的临时响应 MUST 被交给传输层以进行重传。依据第 17.2.3 节的规则，如果一个请求匹配同一个服务器事务，它即为重传。

如果在 "Proceeding" 状态时，TU 向服务器事务传递一个 2xx 响应，则服务器事务 MUST 把该响应交给传输层以进行传输。它不由服务器事务重传；2xx 响应的重传由 TU 处理。服务器事务随后 MUST 转移至 "Terminated" 状态。

<a id="upd-RFC6026-8-5"></a>

> **【更新块 RFC6026-8.5】**
>
> - **依据**：RFC 6026 §8.5
> - **对象**：RFC 3261 §17.2.1 第4段
> - **类型**：替换 (§17.2.1 第4段)
> - **说明**：TU 递交 2xx 后服务器事务进入 Accepted 状态(而非 Terminated)。
>
> ---
>
> **[替换 §17.2.1 第4段]**
>
> ```text
> If, while in the "Proceeding" state, the TU passes a 2xx response
> to the server transaction, the server transaction MUST pass this
> response to the transport layer for transmission.  It is not
> retransmitted by the server transaction; retransmissions of 2xx
> responses are handled by the TU.  The server transaction MUST then
> transition to the "Accepted" state.
> ```

在 "Proceeding" 状态时，如果 TU 向服务器事务传递一个状态码为 300 到 699 的响应，则该响应 MUST 被交给传输层以进行传输，并且状态机 MUST 进入 "Completed" 状态。对于不可靠传输，设置定时器 G 使其在 T1 秒后触发；对于可靠传输则不设置其触发。

这是与 RFC 2543 相比的变化，后者中的响应总是被重传，即使在可靠传输上也是如此。

当进入 "Completed" 状态时，对于所有传输，定时器 H MUST 被设置为在 64\*T1 秒后触发。定时器 H 决定服务器事务何时放弃重传该响应。其值被选为等于定时器 B，即客户端事务继续尝试发送请求的时间量。如果定时器 G 触发，则该响应再次被交给传输层以进行重传，并且定时器 G 被设置为在 MIN(2\*T1, T2) 秒后触发。此后，每当定时器 G 触发时，该响应再次被交给传输层以进行传输，并且定时器 G 以一个加倍的值被重置，除非该值超过 T2，此时则以 T2 的值重置。这与非 INVITE 客户端事务 "Trying" 状态中请求的重传行为完全相同。此外，在 "Completed" 状态时，如果收到请求的重传，则服务器 SHOULD 把该响应交给传输层以进行重传。

如果当服务器事务处于 "Completed" 状态时收到 ACK，则服务器事务 MUST 转移至 "Confirmed"（已确认）状态。由于该状态下定时器 G 被忽略，响应的任何重传都将停止。

如果当处于 "Completed" 状态时定时器 H 触发，这表明 ACK 从未被收到。在此情形下，服务器事务 MUST 转移至 "Terminated" 状态，并且 MUST 向 TU 表明已发生事务失败。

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

"Confirmed" 状态的目的是吸收因最终响应的重传而到达的任何额外 ACK 消息。当进入该状态时，定时器 I 被设置为：对于不可靠传输在 T4 秒后触发，对于可靠传输为零秒。一旦定时器 I 触发，服务器 MUST 转移至 "Terminated" 状态。

一旦事务处于 "Terminated" 状态，它 MUST 被立即销毁。与客户端事务一样，这是确保对 INVITE 的 2xx 响应可靠性所必需的。

<a id="upd-RFC6026-8-6-8-7"></a>

> **【更新块 RFC6026-8.6/8.7】**
>
> - **依据**：RFC 6026 §8.6, §8.7
> - **对象**：RFC 3261 §17.2.1 末尾 (Figure 7 与末段)
> - **类型**：替换 (§17.2.1 末段 + Figure 7)
> - **说明**：Accepted 状态吸收 INVITE 重传；Timer L = 64\*T1。
>
> ---
>
> [替换 §17.2.1 末段 (以 "Once the transaction" 开头)]
>
> ```text
> The purpose of the "Accepted" state is to absorb retransmissions
> of an accepted INVITE request.  Any such retransmissions are
> absorbed entirely within the server transaction.  They are not
> passed up to the TU since any downstream UAS cores that accepted
> the request have taken responsibility for reliability and will
> already retransmit their 2xx responses if necessary.
>
> While in the "Accepted" state, if the TU passes a 2xx response,
> the server transaction MUST pass the response to the transport
> layer for transmission.
>
> When the INVITE server transaction enters the "Accepted" state,
> Timer L MUST be set to fire in 64*T1 for all transports.  This
> value matches both Timer B in the next upstream client state
> machine (the amount of time the previous hop will wait for a
> response when no provisionals have been sent) and the amount of
> time this (or any downstream) UAS core might be retransmitting the
> 2xx while waiting for an ACK.  If an ACK is received while the
> INVITE server transaction is in the "Accepted" state, then the ACK
> must be passed up to the TU.  If Timer L fires while the INVITE
> server transaction is in the "Accepted" state, the transaction
> MUST transition to the "Terminated" state.
>
> Once the transaction is in the "Terminated" state, it MUST be
> destroyed immediately.
> ```
>
> [RFC 6026 §8.6 新 Figure 7：INVITE server transaction]
>
> ```text
>                                    |INVITE
>                                    |pass INV to TU
>                 INVITE             V send 100 if TU won't in 200 ms
>                 send response+------------+
>                     +--------|            |--------+ 101-199 from TU
>                     |        |            |        | send response
>                     +------->|            |<-------+
>                              | Proceeding |
>                              |            |--------+ Transport Err.
>                              |            |        | Inform TU
>                              |            |<-------+
>                              +------------+
>                 300-699 from TU |    |2xx from TU
>                 send response   |    |send response
>                  +--------------+    +------------+
>                  |                                |
> INVITE           V          Timer G fires         |
> send response +-----------+ send response         |
>      +--------|           |--------+              |
>      |        |           |        |              |
>      +------->| Completed |<-------+      INVITE  |  Transport Err.
>               |           |               -       |  Inform TU
>      +--------|           |----+          +-----+ |  +---+
>      |        +-----------+    | ACK      |     | v  |   v
>      |          ^   |          | -        |  +------------+
>      |          |   |          |          |  |            |---+ ACK
>      +----------+   |          |          +->|  Accepted  |   | to TU
>      Transport Err. |          |             |            |<--+
>      Inform TU      |          V             +------------+
>                     |      +-----------+        |  ^     |
>                     |      |           |        |  |     |
>                     |      | Confirmed |        |  +-----+
>                     |      |           |        |  2xx from TU
>       Timer H fires |      +-----------+        |  send response
>       -             |          |                |
>                     |          | Timer I fires  |
>                     |          | -              | Timer L fires
>                     |          V                | -
>                     |        +------------+     |
>                     |        |            |<----+
>                     +------->| Terminated |
>                              |            |
>                              +------------+
>                  Figure 7: INVITE server transaction
> ```

<a id="sec-17.2.2"></a>

#### 17.2.2 非 INVITE 服务器事务

非 INVITE 服务器事务的状态机如图 8 所示。

该状态机初始化为 "Trying" 状态，并在初始化时接收一个非 INVITE、非 ACK 的请求。该请求被向上传递给 TU。一旦处于 "Trying" 状态，任何进一步的请求重传都被丢弃。依据第 17.2.3 节规定的规则，如果一个请求匹配同一个服务器事务，它即为重传。

在 "Trying" 状态时，如果 TU 向服务器事务传递一个临时响应，则服务器事务 MUST 进入 "Proceeding" 状态。该响应 MUST 被交给传输层以进行传输。在 "Proceeding" 状态时从 TU 收到的任何进一步的临时响应 MUST 被交给传输层以进行传输。如果在 "Proceeding" 状态时收到请求的重传，则最近发送的临时响应 MUST 被交给传输层以进行重传。如果当处于 "Proceeding" 状态时 TU 向服务器传递一个最终响应（状态码 200-699），则该事务 MUST 进入 "Completed" 状态，并且该响应 MUST 被交给传输层以进行传输。

当服务器事务进入 "Completed" 状态时，它 MUST 设置定时器 J：对于不可靠传输在 64\*T1 秒后触发，对于可靠传输为零秒。在 "Completed" 状态时，每当收到请求的重传，服务器事务 MUST 把该最终响应交给传输层以进行重传。在 "Completed" 状态时，TU 传递给服务器事务的任何其他最终响应 MUST 被丢弃。服务器事务保持在该状态直到定时器 J 触发，届时它 MUST 转移至 "Terminated" 状态。

服务器事务在进入 "Terminated" 状态的那一刻 MUST 被销毁。

<a id="upd-RFC4320-4-1"></a>

> **【更新块 RFC4320-4.1】**
>
> - **依据**：RFC 4320 §4.1
> - **对象**：RFC 3261 §17.2.2 (non-INVITE server transaction)
> - **类型**：补充 (non-INVITE 事务的临时响应与 408)
> - **说明**：禁止对 non-INVITE 发送非 100 临时响应；UDP 上 Timer E 到 T2 前不得发 100；禁止对 non-INVITE 回 408。
>
> ---
>
> [补充 §17.2.2：RFC 4320 §4.1/§4.2 的规范性更新]
> - 除 100 外，SIP 元素 MUST NOT 对 non-INVITE 请求发送任何临时响应(Status-Code != 100)。
> - 在不可靠传输 (如 UDP) 上，SIP 元素 MUST NOT 在“客户端事务 Timer E 被重置为T2 所需的时间”之前对 non-INVITE 请求回 100。
> - 在可靠传输上，SIP 元素 MAY 在任何时候对 non-INVITE 请求回 100。
> - 无论传输类型，若在“Timer E 重置为 T2 所需时间”之后仍未响应，SIP 元素MUST 对该 non-INVITE 请求回 100 (以便对端区分“慢”与“不可达”)。
> - transaction-stateful 的 SIP 元素 MUST NOT 对 non-INVITE 请求发送 408 (Request Timeout)。因此，若不能在事务超时前响应，则不发送任何最终响应。

<a id="sec-17.2.3"></a>

#### 17.2.3 将请求匹配到服务器事务

当服务器从网络收到一个请求时，它必须把该请求匹配到某个现有事务。这按以下方式完成。

检查该请求最顶层 Via 头字段中的 branch 参数。如果它存在且以魔法 cookie "z9hG4bK" 开头，则该请求是由符合本规范的客户端事务生成的。因此，该 branch 参数在该客户端发送的所有事务中都是唯一的。如果满足以下条件，则该请求匹配某个事务：

1. 请求中的 branch 参数等于创建该事务的请求的最顶层 Via 头字段中的 branch 参数，并且

2. 请求最顶层 Via 中的 sent-by 值等于创建该事务的请求中的 sent-by 值，并且

3. 请求的方法与创建该事务的请求的方法相匹配，但对于 ACK 而言，创建该事务的请求的方法是 INVITE。

该匹配规则同样适用于 INVITE 事务和非 INVITE 事务。

sent-by 值被用作匹配过程的一部分，是因为不同客户端之间可能存在偶然的或恶意的 branch 参数重复。

如果最顶层 Via 头字段中的 branch 参数不存在，或不含该魔法 cookie，则使用以下过程。这些过程的存在是为了处理与符合 RFC 2543 的实现的向后兼容。

如果 INVITE 请求的 Request-URI、To tag、From tag、Call-ID、CSeq 和顶层 Via 头字段都匹配创建该事务的 INVITE 请求中对应的部分，则该 INVITE 请求匹配该事务。在此情形下，该 INVITE 是创建该事务的原始 INVITE 的重传。如果 ACK 请求的 Request-URI、From tag、Call-ID、CSeq 编号（不含方法）和顶层 Via 头字段都匹配创建该事务的 INVITE 请求中对应的部分，并且该 ACK 的 To tag 匹配服务器事务所发送响应的 To tag，则该 ACK 请求匹配该事务。匹配依据为各该头字段所定义的匹配规则进行。在 ACK 匹配过程中把 To 头字段中的 tag 纳入其中，有助于在代理处消除针对 2xx 的 ACK 与针对其他响应的 ACK 之间的歧义——该代理可能已转发了这两种响应（这可能在异常情形下发生。具体而言，当某个代理对请求进行了分叉然后崩溃时，响应可能被交付给另一个代理，后者最终可能向上游转发多个响应）。如果某个 ACK 请求匹配某个已被先前的 ACK 匹配的 INVITE 事务，则该 ACK 请求被视为那个先前 ACK 的重传。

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

对于所有其他请求方法，如果请求的 Request-URI、To tag、From tag、Call-ID、CSeq（含方法）和顶层 Via 头字段都匹配创建该事务的请求中对应的部分，则该请求匹配该事务。匹配依据为各该头字段所定义的匹配规则进行。当非 INVITE 请求匹配某个现有事务时，它即为创建该事务的请求的重传。

由于这些匹配规则包含 Request-URI，服务器无法把响应匹配到某个事务。当 TU 向服务器事务传递响应时，它必须把响应传递给该响应所针对的那个特定服务器事务。

<a id="sec-17.2.4"></a>

#### 17.2.4 处理传输错误

当服务器事务把响应交给传输层以便发送时，如果传输层指示失败，则遵循以下过程。

首先，遵循 [4] 中的过程，它们会尝试把该响应交付给一个备用目的。如果这些尝试全部失败（依据 [4] 中对失败的定义），则服务器事务 SHOULD 通知 TU 已发生失败，并 SHOULD 转移至 terminated 状态。

<a id="upd-RFC6026-8-8"></a>

> **【更新块 RFC6026-8.8】**
>
> - **依据**：RFC 6026 §8.8
> - **对象**：RFC 3261 §17.2.4 第2段
> - **类型**：替换 (§17.2.4 第2段)
> - **说明**：传输失败时服务器事务 MUST 保持当前状态，而非转入 Terminated。
>
> ---
>
> **[替换 §17.2.4 第2段]**
>
> ```text
> First, the procedures in [4] are followed, which attempt to
> deliver the response to a backup.  If those should all fail, based
> on the definition of failure in [4], the server transaction SHOULD
> inform the TU that a failure has occurred, and MUST remain in the
> current state.
> ```

<a id="sec-18"></a>

## 18 传输

传输层负责在网络上实际发送请求和响应。这包括在面向连接传输的情形下确定用于某个请求或响应的连接。

传输层负责管理诸如 TCP 和 SCTP（以及承载于其上的 TLS）等传输协议的持久连接，包括打开给传输层的那些连接。这包括由客户端或服务器传输打开的连接，从而使连接在客户端与服务器传输功能之间被共享。这些连接以连接远端的地址、端口和传输协议构成的元组作为索引。当连接由传输层打开时，该索引被设置为目的 IP、端口和传输。当连接由传输层接受时，该索引被设置为源 IP 地址、端口号和传输。请注意，由于源端口往往是临时端口，但又无法知道它是临时的还是按 [4] 中的过程选定的，被传输层接受的连接往往不会被复用。其结果是，两个处于“对等（peering）”关系、使用面向连接传输的代理通常会有两条正在使用的连接，一个方向上的事务各用一条。

建议（RECOMMENDED）在最后一条消息在该连接上被发送或接收之后，按实现定义的时长保持连接打开。该时长 SHOULD 至少等于该网元把一个事务从实例化带到 terminated 状态所需的最长时间。这是为了使事务有可能在发起它们的同一连接上完成（例如，请求、响应，以及在 INVITE 情形下针对非 2xx 响应的 ACK）。这通常意味着至少 64\*T1（T1 的定义见第 17.1.1.1 节）。然而，在具有使用较大定时器 C 值（第 16.6 节第 11 项）的 TU 的网元中，它可能更大。

所有 SIP 网元 MUST 实现 UDP 和 TCP。SIP 网元 MAY 实现其他协议。

把 TCP 规定为 UA 的必备实现，是与 RFC 2543 相比的一个重大变化。它源于处理更大消息的需要，如下文所述，这些消息 MUST 使用 TCP。因此，即使某个网元从不发送大消息，它也可能收到一条，并需要能够处理它。

<a id="sec-18.1"></a>

### 18.1 客户端

<a id="sec-18.1.1"></a>

#### 18.1.1 发送请求

传输层的客户端侧负责发送请求和接收响应。传输层的使用者把请求、一个 IP 地址、端口、传输以及可能的（针对多播目的地的）TTL 交给客户端传输。

如果某个请求的大小在路径 MTU 的 200 字节以内，或者它大于 1300 字节且路径 MTU 未知，则该请求 MUST 使用 RFC 2914 [43] 的拥塞受控传输协议（如 TCP）发送。如果这导致传输协议与最顶层 Via 中所指示的传输不同，则 MUST 更改最顶层 Via 中的值。这可防止消息在 UDP 上被分片，并为更大的消息提供拥塞控制。然而，实现 MUST 能够处理最大数据报大小的消息。对于 UDP，该大小为 65,535 字节，包括 IP 和 UDP 头。

消息大小与 MTU 之间的 200 字节“缓冲”是为了容纳这样一个事实：SIP 中的响应可能比请求更大。例如，这是由于在响应 INVITE 的响应中添加了 Record-Route 头字段值所致。有了额外的缓冲，响应可以比请求大约 170 字节，而在 IPv4 上仍然不被分片（假定没有 IPSec，则 IP/UDP 消耗大约 30 字节）。在路径 MTU 未知时，基于 1500 字节以太网 MTU 的假定，选择 1300 这个值。

如果某个网元因为上述消息大小的约束而通过 TCP 发送请求，而该请求在其他情况下会通过 UDP 发送，那么如果尝试建立连接时产生 ICMP Protocol Not Supported，或导致 TCP reset，则该网元 SHOULD 改用 UDP 重试该请求。这仅是为了提供与不支持 TCP 的符合 RFC 2543 的实现的向后兼容。预期这一行为将在本规范的未来修订中被废弃。

向多播地址发送请求的客户端 MUST 在其 Via 头字段值中添加含该目的多播地址的 "maddr" 参数，并且对于 IPv4，SHOULD 添加值为 1 的 "ttl" 参数。IPv6 多播的使用在本规范中未被定义，在需要时将成为未来标准化的主题。

这些规则导致了对 SIP 中多播的有意限制。其主要功能是提供一种“类似单跳发现”的服务，把请求交付给一组同类服务器，而其中只需要处理来自任何一台服务器的响应。这一功能对注册最为有用。事实上，依据第 17.1.3 节的事务处理规则，客户端事务将接受第一个响应，并把任何其他响应视为重传，因为它们都含有相同的 Via branch 标识符。

在请求被发送之前，客户端传输 MUST 把一个 "sent-by" 字段值插入 Via 头字段。该字段含有一个 IP 地址或主机名，以及端口。推荐（RECOMMENDED）使用 FQDN。该字段用于在下文所述的某些条件下发送响应。如果端口缺失，其默认值取决于传输：对 UDP、TCP 和 SCTP 为 5060，对 TLS 为 5061。

对于可靠传输，响应通常在该请求被接收的那条连接上发送。因此，客户端传输 MUST 准备好在该请求所用的同一条连接上接收响应。在出错情形下，服务器可能尝试打开一条新连接来发送该响应。为处理这种情况，传输层 MUST 也准备好从该请求被发送的源 IP 地址及 "sent-by" 字段中的端口号上接收进入的连接。它还 MUST 准备好在该服务器基于 [4] 第 5 节所述过程所选择的任何地址和端口上接收进入的连接。

对于不可靠单播传输，客户端传输 MUST 准备好从该请求被发送的源 IP 地址（因为响应被发回源地址）以及 "sent-by" 字段中的端口号上接收响应。此外，与可靠传输一样，在某些情形下响应会被发送到别处。客户端 MUST 准备好在该服务器基于 [4] 第 5 节所述过程所选择的任何地址和端口上接收响应。

对于多播，客户端传输 MUST 准备好在该请求所发往的同一多播组和端口上接收响应（也就是说，它需要是它所发送请求的目标多播组的成员）。

如果某个请求的目的地是已有连接打开着的 IP 地址、端口和传输，则推荐使用该连接来发送该请求，但也可以打开并使用另一条连接。

如果请求使用多播发送，它被发往传输使用者所提供的组地址、端口和 TTL。如果请求使用单播不可靠传输发送，它被发往传输使用者所提供的 IP 地址和端口。

<a id="sec-18.1.2"></a>

#### 18.1.2 接收响应

当收到响应时，客户端传输检查最顶层 Via 头字段值。如果该头字段值中 "sent-by" 参数的值不对应于客户端传输被配置为插入请求中的值，则 MUST 静默地丢弃该响应。

如果存在任何客户端事务，客户端传输使用第 17.1.3 节的匹配过程尝试把该响应匹配到某个现有事务。如果匹配，则该响应 MUST 被传递给该事务。否则，该响应 MUST 被传递给核心（无论它是无状态代理、有状态代理还是 UA）以进一步处理。对此类“游离”响应的处理取决于核心（例如，代理会转发它们，而 UA 会丢弃它们）。

<a id="upd-RFC6026-8-9"></a>

> **【更新块 RFC6026-8.9】**
>
> - **依据**：RFC 6026 §8.9
> - **对象**：RFC 3261 §18.1.2 第2段
> - **类型**：替换 (§18.1.2 第2段)
> - **说明**：无匹配事务的响应，除 stateless proxy 外一律静默丢弃。
>
> ---
>
> **[替换 §18.1.2 第2段]**
>
> ```text
> The client transport uses the matching procedures of Section
> 17.1.3 to attempt to match the response to an existing
> transaction.  If there is a match, the response MUST be passed to
> that transaction.  Otherwise, any element other than a stateless
> proxy MUST silently discard the response.
> ```

<a id="sec-18.2"></a>

### 18.2 服务器

<a id="sec-18.2.1"></a>

#### 18.2.1 接收请求

服务器 SHOULD 准备好在其被分发用于与该服务器通信的、对 SIP 或 SIPS URI 所作 DNS 查找可能产生的任何 IP 地址、端口和传输组合上接收请求。在此上下文中，“分发”包括把 URI 放入 REGISTER 请求或重定向响应的 Contact 头字段中，或放入请求或响应的 Record-Route 头字段中。URI 也可以通过把它放到网页或名片上的方式被“分发”。还推荐（RECOMMENDED）服务器在所有公共接口上的默认 SIP 端口（TCP 和 UDP 为 5060，承载于 TCP 之上的 TLS 为 5061）上监听请求。典型的例外是私有网络，或者同一主机上运行多个服务器实例的情形。对于服务器为 UDP 监听的任何端口和接口，它 MUST 也在该同一端口和接口上监听 TCP。这是因为如果消息太大，可能需要使用 TCP 而非 UDP 来发送。因此，反过来并不成立：服务器不必仅因为它在某个地址和端口上监听 TCP，就必须在该同一地址和端口上监听 UDP。当然，服务器可能需要为 UDP 在某个特定地址和端口上监听的其他理由也是存在的。

当服务器传输以任何传输收到请求时，它 MUST 检查最顶层 Via 头字段值中 "sent-by" 参数的值。如果 "sent-by" 参数的主机部分含有域名，或者含有与该数据包源地址不同的 IP 地址，则服务器 MUST 向该 Via 头字段值添加一个 "received" 参数。该参数 MUST 含有接收该数据包的源地址。这是为了协助服务器传输层发送响应，因为响应必须被发往该请求来自的源 IP 地址。

考虑服务器传输收到的某个请求，其部分内容如下：

```text
INVITE sip:bob@Biloxi.com SIP/2.0
Via: SIP/2.0/UDP bobspc.biloxi.com:5060
```

该请求的接收源 IP 地址为 192.0.2.4。在把该请求向上传递之前，传输会添加一个 "received" 参数，因此该请求的部分内容变为：

```text
INVITE sip:bob@Biloxi.com SIP/2.0
Via: SIP/2.0/UDP bobspc.biloxi.com:5060;received=192.0.2.4
```

接下来，服务器传输尝试把该请求匹配到某个服务器事务。它使用第 17.2.3 节所述的匹配规则来做这件事。如果找到匹配的服务器事务，则该请求被传递给该事务以进行处理。如果未找到匹配，则该请求被传递给核心，由核心决定是否为该请求构造一个新的服务器事务。请注意，当 UAS 核心发送对 INVITE 的 2xx 响应时，服务器事务被销毁。这意味着当 ACK 到达时，将没有匹配的服务器事务；依据该规则，该 ACK 被传递给 UAS 核心，在那里被处理。

<a id="upd-RFC6026-8-10"></a>

> **【更新块 RFC6026-8.10】**
>
> - **依据**：RFC 6026 §8.10
> - **对象**：RFC 3261 §18.2.1 末段
> - **类型**：替换 (§18.2.1 末段)
> - **说明**：无匹配服务器事务时由 core 决定是否新建，不再自动丢弃式转交。
>
> ---
>
> **[替换 §18.2.1 末段]**
>
> ```text
> Next, the server transport attempts to match the request to a
> server transaction.  It does so using the matching rules described
> in Section 17.2.3.  If a matching server transaction is found, the
> request is passed to that transaction for processing.  If no match
> is found, the request is passed to the core, which may decide to
> construct a new server transaction for that request.
> ```

<a id="sec-18.2.2"></a>

#### 18.2.2 发送响应

服务器传输使用最顶层 Via 头字段的值来确定把响应发往何处。它 MUST 遵循以下过程：

- 如果 "sent-protocol" 是可靠传输协议（如 TCP 或 SCTP，或承载于其上的 TLS），则如果创建该事务的原始请求的源连接仍处于打开状态，该响应 MUST 使用该现有连接发送。这要求服务器传输在服务器事务与传输连接之间维护关联。如果该连接不再打开，则服务器 SHOULD 打开一条到 "received" 参数中的 IP 地址（如果存在）的连接，使用 "sent-by" 值中的端口；如果未指定端口，则使用该传输的默认端口。如果该连接尝试失败，则服务器 SHOULD 使用 [4] 中针对服务器的过程来确定要打开连接的 IP 地址和端口并发送响应。

- 否则，如果 Via 头字段值含有 "maddr" 参数，则该响应 MUST 被转发到该参数中所列的地址，使用 "sent-by" 中所指示的端口；如果没有端口，则使用端口 5060。如果该地址是多播地址，则该响应 SHOULD 使用 "ttl" 参数中所指示的 TTL 发送；如果该参数不存在，则使用 TTL 为 1 发送。

- 否则（对于不可靠单播传输），如果最顶层 Via 含有 "received" 参数，则该响应 MUST 被发往 "received" 参数中的地址，使用 "sent-by" 值中所指示的端口；如果未显式指定端口，则使用端口 5060。如果这失败（例如引发 ICMP "port unreachable" 响应），则 SHOULD 使用 [4] 第 5 节的过程来确定把响应发往何处。

- 否则，如果它不是被接收方打了 tag 的（receiver-tagged），则该响应 MUST 被发往 "sent-by" 值所指示的地址，使用 [4] 第 5 节中的过程。

<a id="sec-18.3"></a>

### 18.3 框架（Framing）

对于面向消息的传输（如 UDP），如果消息含有 Content-Length 头字段，则假定消息体含有该数量的字节。如果传输数据包中在消息体结束之后还有额外字节，则这些字节 MUST 被丢弃。如果传输数据包在消息体结束之前就结束了，这被视为一个错误。如果该消息是响应，它 MUST 被丢弃。如果该消息是请求，则该网元 SHOULD 生成一个 400（Bad Request，错误请求）响应。如果消息不含 Content-Length 头字段，则假定消息体在传输数据包结束处结束。

对于面向流的传输（如 TCP），Content-Length 头字段指示消息体的大小。Content-Length 头字段 MUST 与面向流的传输一起使用。

<a id="sec-18.4"></a>

### 18.4 错误处理

错误处理与消息是请求还是响应无关。

如果传输使用者要求通过不可靠传输发送一条消息，而结果是 ICMP 错误，则其行为取决于 ICMP 错误的类型。主机、网络、端口或协议不可达错误，或参数问题错误，SHOULD 使传输层向传输使用者通告发送失败。源抑制（Source quench）和 TTL 超限的 ICMP 错误 SHOULD 被忽略。

如果传输使用者要求通过可靠传输发送一个请求，而结果是连接失败，则传输层 SHOULD 向传输使用者通告发送失败。

<a id="sec-19"></a>

## 19 通用消息组件

SIP 消息中有某些组件出现在 SIP 消息中的不同位置（有时也在这些消息之外），值得单独讨论。

<a id="sec-19.1"></a>

### 19.1 SIP 和 SIPS 统一资源指示符

SIP 或 SIPS URI 标识一个通信资源。与所有 URI 一样，SIP 和 SIPS URI 可以被放在网页、电子邮件消息或印刷材料中。它们含有足以与该资源发起并维持通信会话的信息。

通信资源的例子包括以下各项：

- 在线服务的某个用户

- 多线电话上的某个话路（appearance）

- 消息系统上的某个邮箱

- 网关服务上的某个 PSTN 号码

- 组织内部的某个组（例如 "sales" 或 "helpdesk"）

SIPS URI 规定与该资源的联系必须是安全的。这特别意味着 UAC 与拥有该 URI 的域之间要使用 TLS。从那里起，到达用户采用安全通信，而具体的安全机制取决于该域的策略。如果希望安全地与某个由 SIP URI 描述的资源通信，只需更改方案即可把该 URI “升级”为 SIPS URI。

<a id="upd-RFC5630-19-1"></a>

> **【更新块 RFC5630-19.1】**
>
> - **依据**：RFC 5630 附录 A
> - **对象**：RFC 3261 §19.1 末段 (SIPS URI 语义)
> - **类型**：改写 (§19.1 最后一段)
> - **说明**：SIPS 语义改为“UAC 到目标资源之间每一跳均使用 TLS”。
>
> ---
>
> [更新后段落] (原文最后一段改写为)
>
> ```text
> A SIPS URI specifies that the resource be contacted securely.  This
> means, in particular, that TLS is to be used on each hop between the
> UAC and the resource identified by the target SIPS URI.  Any
> ```
>
> resources described by a SIP URI (...)  ; 其余内容保留原文
>
> [对比] 原文为 "TLS is to be used between the UAC and the domain that
>
> ```text
> owns the URI.  From there, secure communications are used to reach
> ```
>
> the user..."，现改为逐跳 TLS 的表述。

<a id="sec-19.1.1"></a>

#### 19.1.1 SIP 和 SIPS URI 组件

"sip:" 和 "sips:" 方案遵循 RFC 2396 [5] 的指南。它们使用类似于 mailto URL 的形式，允许规定 SIP 请求头字段和 SIP 消息体。这使得通过在网页或电子邮件消息中使用 URI 来规定由其所发起会话的主题、媒体类型或紧急程度成为可能。SIP 或 SIPS URI 的形式化语法在第 25 节给出。对于 SIP URI，其一般形式为：

sip:user:password@host:port;uri-parameters?headers

SIPS URI 的格式相同，只是方案为 "sips" 而不是 sip。这些 token，以及其扩展中的某些 token，具有以下含义：

user：所寻址主机上某个特定资源的标识符。此上下文中的“主机（host）”一词通常指一个域。URI 的 "userinfo" 由该 user 字段、password 字段以及其后的 @ 符号组成。URI 的 userinfo 部分是可选的，当目的主机没有用户的概念或当主机本身就是被标识的资源时，它可以缺失。如果 SIP 或 SIPS URI 中存在 @ 符号，则 user 字段 MUST NOT 为空。

如果所寻址的主机能够处理电话号码（例如 Internet 电话网关），则 MAY 使用 RFC 2806 [9] 中定义的 telephone-subscriber 字段来填充 user 字段。在 SIP 和 SIPS URI 中编码 telephone-subscriber 字段有特殊的转义规则，在第 19.1.2 节中描述。

password：与该用户关联的口令。虽然 SIP 和 SIPS URI 语法允许该字段存在，但不推荐（NOT RECOMMENDED）使用它，因为在几乎所有使用它的情形中，以明文（如 URI）传递认证信息已被证明是一种安全风险。例如，在此字段中传输 PIN 码会暴露该 PIN。

请注意，password 字段只是 user 部分的扩展。不希望对该字段的 password 部分赋予特殊含义的实现 MAY 简单地把 "user:password" 当作单个字符串处理。

host：提供该 SIP 资源的主机。主机部分含有完全限定域名或数字 IPv4 或 IPv6 地址。只要可能，推荐（RECOMMENDED）使用完全限定域名形式。

port：请求要发往的端口号。

URI 参数：影响由该 URI 构造的请求的参数。

URI 参数被添加在 hostport 组件之后，并以分号分隔。

URI 参数的形式为：

parameter-name "=" parameter-value

尽管 URI 中可以包含任意数量的 URI 参数，但任何给定的 parameter-name MUST NOT 出现多于一次。

这一可扩展机制包括 transport、maddr、ttl、user、method 和 lr 参数。

transport 参数决定用于发送 SIP 消息的传输机制，如 [4] 所规定。SIP 可以使用任何网络传输协议。已经为 UDP（RFC 768 [14]）、TCP（RFC 761 [15]）和 SCTP（RFC 2960 [16]）定义了参数名。对于 SIPS URI，transport 参数 MUST 指示一种可靠传输。

maddr 参数指示为该用户要联系的服务器地址，它覆盖任何由 host 字段得出的地址。当存在 maddr 参数时，URI 的 port 和 transport 组件适用于 maddr 参数值中所指示的地址。[4] 描述了为获得发送请求所用的目的地址、端口和传输而对 transport、maddr 和 hostport 的正确解释。

maddr 字段曾被用作松散源路由的一种简单形式。它允许 URI 指定一个必须途经的代理才能到达目的地。强烈不鼓励继续以这种方式使用 maddr 参数（使能它的机制已被废弃）。实现应当改用本文档所述的 Route 机制，必要时建立一个预置的路由集（见第 8.1.1.1 节）。这提供了一个用于描述待途经节点的完整 URI。

ttl 参数决定 UDP 多播数据包的生存时间（time-to-live）值，且仅当 maddr 是多播地址且传输协议为 UDP 时才 MUST 使用。例如，要以多播方式向 239.255.255.1 呼叫 alice@atlanta.com 且 ttl 为 15，将使用以下 URI：

sip:alice@atlanta.com;maddr=239.255.255.1;ttl=15

有效的 telephone-subscriber 字符串集合是有效 user 字符串的子集。user URI 参数的存在是为了把电话号码与碰巧看起来像电话号码的用户名区分开。如果 user 字符串含有以 telephone-subscriber 格式化的电话号码，则 SHOULD 存在 user 参数值 "phone"。即使没有该参数，如果本地对用户名命名空间的限制允许，SIP 和 SIPS URI 的接收方也可以把 @ 之前的部分解释为电话号码。

由该 URI 构造的 SIP 请求的方法可以用 method 参数来规定。

lr 参数在存在时表明负责该资源的网元实现本文档所规定的路由机制。该参数将被用于代理放入 Record-Route 头字段值的 URI 中，并且可以出现在预置路由集中的 URI 里。

该参数用于实现与实现 RFC 2543 及 rfc2543bis 草案（直到 bis-05）中严格路由机制的系统的向后兼容。准备基于不含此参数的 URI 发送请求的网元，可以假定接收网元实现严格路由，并把消息重新格式化以保留 Request-URI 中的信息。

由于 uri-parameter 机制是可扩展的，SIP 网元 MUST 静默地忽略它们不理解的任何 uri-parameter。

Headers：要包含在由该 URI 构造的请求中的头字段。

SIP 请求中的头字段可以用 URI 内的 "?" 机制来指定。头名称和值被编码为以 & 分隔的 hname = hvalue 对。特殊的 hname "body" 表明所关联的 hvalue 是该 SIP 请求的消息体。

表 1 依据 URI 出现的上下文，概括了 SIP 和 SIPS URI 各组件的使用。external 列描述出现在 SIP 消息之外的任何位置的 URI，例如在网页或名片上。标记为 "m" 的条目是必选的，标记为 "o" 的条目是可选的，标记为 "-" 的条目是不允许的。处理 URI 的网元 SHOULD 忽略任何不允许的组件（如果它们存在）。第二列指明某个可选元素在不存在时的默认值。"--" 表示该元素要么不是可选的，要么没有默认值。

Contact 头字段中的 URI 依据该头字段出现的上下文而有不同的限制。一组适用于建立和维护对话的消息（INVITE 及其 200（OK）响应）。另一组适用于注册和重定向消息（REGISTER、其 200（OK）响应，以及对任何方法的 3xx 类响应）。

<a id="sec-19.1.2"></a>

#### 19.1.2 字符转义要求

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
```

(1)：默认端口值取决于传输和方案。对于使用 UDP、TCP 或 SCTP 的 sip:，默认为 5060。对于在 TCP 之上使用 TLS 的 sip: 以及 TCP 之上的 sips:，默认为 5061。

(2)：默认传输取决于方案。对于 sip:，为 UDP。对于 sips:，为 TCP。

表 1：SIP 头字段值、Request-URI 和引用中 URI 组件的使用与默认值

SIP 在定义 SIP URI 中必须转义的字符集时遵循 RFC 2396 [5] 的要求与指南，并使用其 ""%" HEX HEX" 机制进行转义。引自 RFC 2396 [5]：

在任一给定的 URI 组件中实际保留的字符集由该组件定义。一般而言，如果一个字符被其转义的 US-ASCII 编码替换后 URI 的语义发生变化，则该字符是被保留的（[5]）。被排除的 US-ASCII 字符（RFC 2396 [5]），例如空格和控制字符以及用作 URI 定界符的字符，也 MUST 被转义。URI MUST NOT 含有未转义的空格和控制字符。

对于每个组件，有效的 BNF 展开集精确地定义了哪些字符可以未转义地出现。所有其他字符 MUST 被转义。

例如，"@" 不在 user 组件的字符集中，因此用户 "j@s0n" 必须至少对 @ 符号进行编码，如 "j%40s0n"。

展开第 25 节中的 hname 和 hvalue token 可知，头字段名和值中的所有 URI 保留字符 MUST 被转义。

user 组件中的 telephone-subscriber 子集有特殊的转义考虑。在 RFC 2806 [9] 对 telephone-subscriber 的描述中未被保留的字符集，含有若干在各种语法元素中出现的字符，它们在用于 SIP URI 时需要被转义。任何出现在 telephone-subscriber 中、但未出现在 user 规则 BNF 的某个展开中的字符，MUST 被转义。

请注意，SIP 或 SIPS URI 的 host 组件中不允许字符转义（% 字符在其展开中无效）。随着国际化域名（IDN）要求的最终确定，这一点未来很可能改变。当前实现 MUST NOT 试图通过把 host 组件中收到的转义字符视为与其未转义对应字面等价来提高稳健性。为满足 IDN 要求所需的行为可能显著不同。

<a id="sec-19.1.3"></a>

#### 19.1.3 SIP 和 SIPS URI 示例

sip:alice@atlanta.com sip:alice:secretword@atlanta.com;transport=tcp sips:alice@atlanta.com?subject=project%20x&priority=urgent sip:+1-212-555-1212:1234@gateway.com;user=phone sips:1212@gateway.com sip:alice@192.0.2.4 sip:atlanta.com;method=REGISTER?to=alice%40atlanta.com sip:alice;day=tuesday@atlanta.com

上面最后一个示例 URI 的 user 字段值为 "alice;day=tuesday"。上文定义的转义规则允许分号在该字段中未转义地出现。就本协议而言，该字段是不透明的。该值的结构仅对负责该资源的 SIP 网元有用。

<a id="sec-19.1.4"></a>

#### 19.1.4 URI 比较

本规范中的某些操作需要确定两个 SIP 或 SIPS URI 是否等价。在本规范中，注册服务器需要比较 REGISTER 请求中 Contact URI 的绑定（见第 10.3 节）。SIP 和 SIPS URI 依据以下规则比较是否相等：

- SIP URI 与 SIPS URI 永不等价。

- SIP 和 SIPS URI 的 userinfo 比较是区分大小写的。这包括含有口令的或以 telephone-subscriber 格式化的 userinfo。URI 所有其他组件的比较是不区分大小写的，除非另有明确定义。

- 在比较 SIP 和 SIPS URI 时，参数和头字段的顺序不具有意义。

- 除 "reserved" 集合中的字符（见 RFC 2396 [5]）之外的字符，与其 ""%" HEX HEX" 编码等价。

- 对某个主机名作 DNS 查找所得的 IP 地址与该主机名不匹配。

- 要使两个 URI 相等，其 user、password、host 和 port 组件必须匹配。

<a id="upd-RFC5954-4-2"></a>

> **【更新块 RFC5954-4.2】**
>
> - **依据**：RFC 5954 §4.2
> - **对象**：RFC 3261 §19.1.4 URI 比较规则
> - **类型**：修改 (比较规则) + 新增示例
> - **说明**：含 IP 地址文本表示的 host，按二进制等价判定；并给出等价 URI 示例。
>
> ---
>
> [修改 §19.1.4 项目符号: "For two URIs to be equal, ..."]原文:
>
> ```text
> o  For two URIs to be equal, the user, password, host, and port
>    components must match.
> ```
>
> 更新为:
>
> ```text
> o  For two URIs to be equal, the user, password, host, and port
>    components must match.  If the host component contains a textual
>    representation of IP addresses, then the representation of those
>    IP addresses may vary.  If so, the host components are considered
>    to match if the different textual representations yield the same
>    binary IP address.
> ```
>
> **[在 §19.1.4 示例列表中加入以下等价示例]**
>
> ```text
> The following URIs are equivalent because the underlying binary
> representation of the IP addresses are the same although their
> textual representations vary:
>
>    sip:bob@[::ffff:192.0.2.128]
>    sip:bob@[::ffff:c000:280]
>
>    sip:bob@[2001:db8::9:1]
>    sip:bob@[2001:db8::9:01]
>
>    sip:bob@[0:0:0:0:0:FFFF:129.144.52.38]
>    sip:bob@[::FFFF:129.144.52.38]
> ```
>
> [附] RFC 5954 §5：实现 SHOULD 按 RFC 5952 生成 IPv6 地址的规范文本表示。

省略 user 组件的 URI 将不匹配含有该组件的 URI。省略 password 组件的 URI 将不匹配含有该组件的 URI。

省略任何具有默认值的组件的 URI，将不匹配显式含有该组件且取其默认值的 URI。例如，省略可选 port 组件的 URI 将不匹配显式声明端口 5060 的 URI。对于 transport 参数、ttl 参数、user 参数和 method 组件也是如此。

把 sip:user@host 定义为不等价于 sip:user@host:5060 是与 RFC 2543 相比的一处变化。从 URI 推导地址时，期望等价的 URI 产生等价的地址。URI sip:user@host:5060 将总是解析到端口 5060。而 URI sip:user@host 可能通过 [4] 中详述的 DNS SRV 机制解析到其他端口。

- URI 的 uri-parameter 组件按如下方式比较：

- 任何同时出现在两个 URI 中的 uri-parameter 必须匹配。

```text
-  A user, ttl, or method uri-parameter appearing in only one
   URI never matches, even if it contains the default value.
```

```text
-  A URI that includes an maddr parameter will not match a URI
   that contains no maddr parameter.
```

```text
-  All other uri-parameters appearing in only one URI are
   ignored when comparing the URIs.
```

- URI 的头组件绝不会被忽略。任何存在的头组件 MUST 在两个 URI 中都存在且匹配，两个 URI 才算匹配。匹配规则在第 20 节中针对每个头字段定义。

以下每组内的 URI 是等价的：

sip:%61lice@atlanta.com;transport=TCP sip:alice@AtLanTa.CoM;Transport=tcp

sip:carol@chicago.com sip:carol@chicago.com;newparam=5 sip:carol@chicago.com;security=on

sip:biloxi.com;transport=tcp;method=REGISTER?to=sip:bob%40biloxi.com sip:biloxi.com;method=REGISTER;transport=tcp?to=sip:bob%40biloxi.com

sip:alice@atlanta.com?subject=project%20x&priority=urgent sip:alice@atlanta.com?priority=urgent&subject=project%20x

以下每组内的 URI 不是等价的：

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

请注意，相等性不具有传递性：

- sip:carol@chicago.com 与 sip:carol@chicago.com;security=on 等价

- sip:carol@chicago.com 与 sip:carol@chicago.com;security=off 等价

- sip:carol@chicago.com;security=on 与 sip:carol@chicago.com;security=off 不等价

<a id="sec-19.1.5"></a>

#### 19.1.5 从 URI 构造请求

实现在直接从 URI 构造请求时需要谨慎。来自名片、网页，甚至来自协议内部的来源（如已注册的联系地址）的 URI 可能含有不适当的头字段或消息体部分。

实现 MUST 把所提供的任何 transport、maddr、ttl 或 user 参数包含在所形成的请求的 Request-URI 中。如果该 URI 含有 method 参数，则其值 MUST 被用作该请求的方法。method 参数 MUST NOT 被放入 Request-URI 中。未知的 URI 参数 MUST 被放入该消息的 Request-URI 中。

实现 SHOULD 把 URI 中任何头或消息体部分的存在视为希望把它们包含在消息中，并按逐个组件的方式选择遵从该请求。

实现 SHOULD NOT 遵从这些明显有危险的头字段：From、Call-ID、CSeq、Via 和 Record-Route。

实现 SHOULD NOT 遵从任何所请求的 Route 头字段值，以免被当作不知情的代理而卷入恶意攻击。

实现 SHOULD NOT 遵从那些可能使其虚假宣称其位置或能力的头字段的包含请求。这些包括：Accept、Accept-Encoding、Accept-Language、Allow、Contact（在其对话用途中）、Organization、Supported 和 User-Agent。

实现 SHOULD 核验任何所请求的描述性头字段的准确性，包括：Content-Disposition、Content-Encoding、Content-Language、Content-Length、Content-Type、Date、Mime-Version 和 Timestamp。

如果从给定 URI 构造消息而形成的请求不是有效的 SIP 请求，则该 URI 无效。实现 MUST NOT 继续传输该请求。它应当改为在其出现的上下文中采取对无效 URI 应采取的措施。

所构造的请求可能以多种方式无效。这些包括但不限于：头字段的语法错误、URI 参数的无效组合，或对消息体的错误描述。

发送由给定 URI 形成的请求可能需要该实现不具备的能力。例如，该 URI 可能指示使用一种未实现的传输或扩展。实现 SHOULD 拒绝发送这些请求，而不是修改它们以匹配自己的能力。实现 MUST NOT 发送要求它所不支持的扩展的请求。

例如，此类请求可以通过存在某个 Require 头参数、或存在带有未知或明确不支持取值的 method URI 参数而形成。

<a id="sec-19.1.6"></a>

#### 19.1.6 SIP URI 与 tel URL 的关系

当 tel URL（RFC 2806 [9]）被转换为 SIP 或 SIPS URI 时，该 tel URL 的整个 telephone-subscriber 部分（包括任何参数）被放入该 SIP 或 SIPS URI 的 userinfo 部分。

因此，tel:+358-555-1234567;postd=pp22 变为

sip:+358-555-1234567;postd=pp22@foo.com;user=phone

```text
or
   sips:+358-555-1234567;postd=pp22@foo.com;user=phone
```

```text
not
   sip:+358-555-1234567@foo.com;postd=pp22;user=phone
```

或者

sips:+358-555-1234567@foo.com;postd=pp22;user=phone

一般而说，按这种方式转换为 SIP 或 SIPS URI 的等价 "tel" URL，可能不会产生等价的 SIP 或 SIPS URI。SIP 和 SIPS URI 的 userinfo 作为区分大小写的字符串进行比较。tel URL 中不区分大小写部分的差异，以及 tel URL 参数的重排，不影响 tel URL 的等价性，但会影响由它们所构成的 SIP URI 的等价性。

例如，

tel:+358-555-1234567;postd=pp22 tel:+358-555-1234567;POSTD=PP22

是等价的，而

sip:+358-555-1234567;postd=pp22@foo.com;user=phone sip:+358-555-1234567;POSTD=PP22@foo.com;user=phone

不等价。

同样，

tel:+358-555-1234567;postd=pp22;isub=1411 tel:+358-555-1234567;isub=1411;postd=pp22

是等价的，而

sip:+358-555-1234567;postd=pp22;isub=1411@foo.com;user=phone sip:+358-555-1234567;isub=1411;postd=pp22@foo.com;user=phone

不等价。

为缓解这一问题，构造要放入 SIP 或 SIPS URI 的 userinfo 部分的 telephone-subscriber 字段的网元 SHOULD 把 telephone-subscriber 中任何不区分大小写的部分折叠为小写，并按参数名的字典序排列 telephone-subscriber 参数，但 isdn-subaddress 和 post-dial 例外，它们排在最前且按该顺序排列。（tel URL 的所有组件除未来扩展参数外都被定义为不区分大小写地比较。）

按照这一建议，以下两者

tel:+358-555-1234567;postd=pp22 tel:+358-555-1234567;POSTD=PP22

都变为

```text
sip:+358-555-1234567;postd=pp22@foo.com;user=phone
```

而以下两者

```text
tel:+358-555-1234567;tsp=a.b;phone-context=5
tel:+358-555-1234567;phone-context=5;tsp=a.b
```

都变为

```text
sip:+358-555-1234567;phone-context=5;tsp=a.b@foo.com;user=phone
```

<a id="sec-19.2"></a>

### 19.2 选项标签（Option Tags）

选项标签是用于在 SIP 中指定新选项（扩展）的唯一标识符。这些标签用于 Require（第 20.32 节）、Proxy-Require（第 20.29 节）、Supported（第 20.37 节）和 Unsupported（第 20.40 节）头字段中。请注意，这些选项在这些头字段中以 option-tag = token 形式的参数出现（token 的定义见第 25 节）。

选项标签在标准跟踪 RFC 中定义。这是与以往做法的变化，其设立是为了确保持续的多厂商互操作性（见第 20.32 节和第 20.37 节中的讨论）。使用一个 IANA 的选项标签注册表以确保便于参考。

<a id="sec-19.3"></a>

### 19.3 标签（Tags）

"tag" 参数用于 SIP 消息的 To 和 From 头字段。它充当标识对话的一种通用机制——对话是 Call-ID 与两个 tag（对话的每个参与者各提供一个）的组合。当 UA 发送对话之外的请求时，它只含有一个 From tag，提供对话 ID 的“一半”。对话由（一个或多个）响应补全，每个响应在 To 头字段中贡献另一半。SIP 请求的分叉意味着由单个请求可以建立多个对话。这也解释了两侧对话标识符的必要性：如果没有接收方的贡献，发起方无法消除由单个请求所建立的多个对话之间的歧义。

当 UA 生成一个 tag 以插入请求或响应中时，它 MUST 是全局唯一的，并且是具有至少 32 位随机性的密码学随机值。这一选择要求的一个性质是：UA 插入到 INVITE 的 From 头中的 tag，与它插入到对同一 INVITE 的响应的 To 头中的 tag 不同。这是 UA 邀请自己加入会话所需要的，而这在 PSTN 网关中呼叫的“发夹（hairpinning）”情形中很常见。同样，针对不同呼叫的两个 INVITE 将具有不同的 From tag，针对不同呼叫的两个响应将具有不同的 To tag。

除了对全局唯一性的要求外，生成 tag 的算法与实现相关。tag 在容错系统中很有用——在该类系统中，对话要在发生故障后由另一台服务器恢复。UAS 可以用这样的方式选择 tag：使备份服务器能够把某个请求识别为发生故障的服务器上某个对话的一部分，从而判定它应当尝试恢复该对话以及与之关联的任何其他状态。

<a id="sec-20"></a>

## 20 头字段

头字段的一般语法在第 7.3 节中涵盖。本节列出完整的头字段集合，并附有关于语法、含义和用法的说明。在本节全文中，我们用 [HX.Y] 来指代当前 HTTP/1.1 规范 RFC 2616 [8] 的第 X.Y 节。每个头字段都给出了示例。

关于头字段与方法及代理处理之间关系的信息概括于表 2 和表 3。

"where" 列描述该头字段可以在哪些请求和响应类型中使用。该列中的取值如下：

R：头字段只能出现在请求中；

r：头字段只能出现在响应中；

2xx、4xx 等：一个数值或范围，指示该头字段可用于哪些响应码；

c：头字段从请求复制到响应中。

"where" 列中的空条目表明该头字段可以出现在所有请求和响应中。

"proxy" 列描述代理可以对头字段执行的操作：

a：如果该头字段不存在，代理可以添加或连接该头字段。

m：代理可以修改现有的头字段值。

d：代理可以删除某个头字段值。

r：代理必须能够读取该头字段，因此该头字段不能被加密。

接下来的六列涉及头字段在某种方法中的存在性：

c：有条件的；对头字段的要求取决于消息的上下文。

m：该头字段是必选的。

m\*：该头字段 SHOULD 被发送，但客户端/服务器需要准备好接收不含该头字段的消息。

o：该头字段是可选的。

t：该头字段 SHOULD 被发送，但客户端/服务器需要准备好接收不含该头字段的消息。

```text
If a stream-based protocol (such as TCP) is used as a
transport, then the header field MUST be sent.
```

\*：如果消息体非空，则该头字段是必需的。详见第 20.14 节、第 20.15 节和第 7.4 节。

-：该头字段不适用。

“可选”意味着网元 MAY 在请求或响应中包含该头字段，且 UA MAY 忽略请求或响应中的该头字段（此规则的例外是第 20.32 节讨论的 Require 头字段）。“必选”头字段 MUST 出现在请求中，并且 MUST 被接收该请求的 UAS 理解。必选的响应头字段 MUST 出现在响应中，且该头字段 MUST 被处理该响应的 UAC 理解。“不适用”意味着该头字段 MUST NOT 出现在请求中。如果误放入请求中，则 MUST 被接收该请求的 UAS 忽略。同样，对响应标记为“不适用”的头字段意味着 UAS MUST NOT 把该头字段放入响应中，且 UAC MUST 忽略该响应中的该头字段。

UA SHOULD 忽略不理解的扩展头参数。

还为一些常见头字段名定义了紧凑形式，以便在整体消息大小成为问题时使用。

Contact、From 和 To 头字段含有一个 URI。如果该 URI 含有逗号、问号或分号，则该 URI MUST 被括在尖括号（&lt; 和 &gt;）内。任何 URI 参数都包含在这些括号之内。如果该 URI 未被括在尖括号内，则任何以分号分隔的参数是头参数，而不是 URI 参数。

<a id="upd-RFC8217-3"></a>

> **【更新块 RFC8217-3】**
>
> - **依据**：RFC 8217 §3
> - **对象**：RFC 3261 §20 引言 (name-addr 约束)
> - **类型**：替换 (§20 引言中『The Contact, From, and To...』段)
> - **说明**：把 name-addr 约束泛化为：凡语法允许 (name-addr / addr-spec) 的头字段均适用。
>
> ---
>
> **[替换 §20 引言中的段落]**
>
> 原文:
>
> ```text
> The Contact, From, and To header fields contain a URI.  If the URI
> contains a comma, question mark or semicolon, the URI MUST be
> enclosed in angle brackets (< and >).  Any URI parameters are
> contained within these brackets.  If the URI is not enclosed in
> angle brackets, any semicolon-delimited parameters are header-
> parameters, not URI parameters.
> ```
>
> 更新为:
>
> ```text
> When constructing the value of any SIP header field whose grammar
> allows choosing between name-addr and addr-spec, such as those that
> use the form '(name-addr / addr-spec)', the addr-spec form MUST NOT
> be used if its value would contain a comma, semicolon, or question
> mark.
>
> When a URI appears in such a header field, any URI parameters MUST
> be contained within angle brackets (< and >).  If the URI is not
> enclosed in angle brackets, any semicolon-delimited parameters are
> header-parameters, not URI parameters.
>
> The header fields defined in this specification that allow this
> choice are "To", "From", "Contact", and "Reply-To".
> ```
>
> [说明] 该约束同时适用于语法中使用 (name-addr / addr-spec) 的扩展头字段(RFC 8217 §4 更新了 RFC 3325、3515、3892、4508、5002、5318、5360、5502)。

<a id="sec-20.1"></a>

### 20.1 Accept

Accept 头字段遵循 [H14.1] 中定义的语法。其语义也相同，但有一点例外：如果不存在 Accept 头字段，则服务器 SHOULD 假定默认值为 application/sdp。

空的 Accept 头字段意味着没有任何格式是可接受的。

示例：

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
```

```text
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
```

表 3：头字段小结，P--Z；(1)：被复制，可能附加 tag

Accept: application/sdp;level=1, application/x-private, text/html

<a id="sec-20.2"></a>

### 20.2 Accept-Encoding

Accept-Encoding 头字段与 Accept 类似，但限制响应中可接受的内容编码 [H3.5]。见 [H14.3]。在 SIP 中的语义与 [H14.3] 中定义的相同。

允许空的 Accept-Encoding 头字段。它等价于 Accept-Encoding: identity，即只允许 identity 编码，也就是不做任何编码。

如果不存在 Accept-Encoding 头字段，则服务器 SHOULD 假定默认值为 identity。

这与 HTTP 的定义略有不同，后者指出当该头字段不存在时可以使用任何编码，但优先使用 identity 编码。

示例：

Accept-Encoding: gzip

<a id="sec-20.3"></a>

### 20.3 Accept-Language

Accept-Language 头字段用于在请求中表明对作为消息体携带在响应中的原因短语、会话描述或状态响应的首选语言。如果不存在 Accept-Language 头字段，则服务器 SHOULD 假定所有语言对客户端都是可接受的。

Accept-Language 头字段遵循 [H14.4] 中定义的语法。基于 "q" 参数对语言排序的规则也适用于 SIP。

示例：

Accept-Language: da, en-gb;q=0.8, en;q=0.7

<a id="sec-20.4"></a>

### 20.4 Alert-Info

当出现在 INVITE 请求中时，Alert-Info 头字段向 UAS 指定一种替代的振铃音。当出现在 180（Ringing）响应中时，Alert-Info 头字段向 UAC 指定一种替代的回铃音。一种典型用法是由代理插入该头字段以提供特色振铃功能。

<a id="upd-RFC7462-4-1-4-2"></a>

> **【更新块 RFC7462-4.1/4.2】**
>
> - **依据**：RFC 7462 §4.1, §4.2
> - **对象**：RFC 3261 §20.4 Alert-Info
> - **类型**：替换 (首段) + 补充
> - **说明**：Alert-Info 可用于任意非 100 临时响应；代理可增删该头字段或其值。
>
> ---
>
> **[替换 §20.4 第1段]**
>
> ```text
> When present in an INVITE request, the Alert-Info header field
> specifies an alternative ring tone to the User Agent Server (UAS).
> When present in a non-100 provisional response, the Alert-Info header
> field specifies an alternative ringback tone to the UAC.  A typical
> usage is for a proxy to insert this header field to provide a
> distinctive ring feature.
> ```
>
> **[补充 §4.2]**
>
> ```text
> A SIP proxy MAY add or remove an Alert-Info header field, and it MAY
> add or remove Alert-Info header field values, in a SIP request or a
> non-100 provisional response.
> ```
>
> [说明] 原文仅允许 Alert-Info 出现在 INVITE 请求与 180 (Ringing) 响应中；RFC 7462 将其扩展到任何非 100 的临时响应 (如 181、182、183)。RFC 7462 另行定义了一组 urn:alert:\* URN 用于告警语义。

Alert-Info 头字段可能引入安全风险。这些风险及其处理方式在第 20.9 节中讨论，该节讨论 Call-Info 头字段，因为风险是相同的。

此外，用户 SHOULD 能够有选择地禁用此功能。

这有助于防止因不受信任的网元使用该头字段而可能造成的干扰。

示例：

Alert-Info: `<http://www.example.com/sounds/moo.wav>`

<a id="upd-RFC7463-7"></a>

> **【更新块 RFC7463-7】**
>
> - **依据**：RFC 7463 §7
> - **对象**：RFC 3261 §20.4 Alert-Info (appearance 参数)
> - **类型**：补充 (新增 appearance 参数)
> - **说明**：Alert-Info 增加 appearance 参数以承载共享外观号；代理可修改/删除该头字段。
>
> ---
>
> [新增 ABNF] RFC 7463 §7 对 alert-param 的扩展：
>
> ```text
> alert-param      =  LAQUOT absoluteURI RAQUOT *( SEMI
>                        (generic-param / appearance-param) )
> appearance-param = "appearance" EQUAL 1*DIGIT
> ```
>
> **[要点]**
> - 代理可在 INVITE 的 Alert-Info 中插入 appearance 参数以指示该对话的外观号；同一 Alert-Info 头字段中 MUST NOT 出现多于一个 appearance 参数。
> - 若无需特殊铃声，SHOULD 用 urn:alert:service:normal 指示普通振铃。
> - 若 INVITE 被转发到组外，SHOULD 移除 appearance 参数。
> - 示例:  Alert-Info: `<urn:alert:service:normal>`;appearance=1
> - RFC 7463 亦承认代理可以修改或删除 Alert-Info 头字段/其值 (与 RFC 7462 一致)。

<a id="sec-20.5"></a>

### 20.5 Allow

Allow 头字段列出生成该消息的 UA 所支持的方法集合。

UA 所理解的所有方法（包括 ACK 和 CANCEL）在 Allow 头字段存在时 MUST 被包含在该头字段的方法列表中。Allow 头字段的缺失 MUST NOT 被解释为发送该消息的 UA 不支持任何方法。相反，它意味着该 UA 没有提供关于它支持哪些方法的信息。

在对除 OPTIONS 之外的方法的响应中提供 Allow 头字段，可减少所需的消息数量。

示例：

Allow: INVITE, ACK, OPTIONS, CANCEL, BYE

<a id="sec-20.6"></a>

### 20.6 Authentication-Info

Authentication-Info 头字段提供基于 HTTP Digest 的相互认证。对于使用基于 Authorization 头字段的摘要成功认证过的请求，UAS MAY 在其 2xx 响应中包含该头字段。

其语法和语义遵循 RFC 2617 [17] 所规定的内容。

示例：

Authentication-Info: nextnonce="47364c23432d2e131a5fb210812c"

<a id="sec-20.7"></a>

### 20.7 Authorization

Authorization 头字段含有 UA 的认证凭据。第 22.2 节概述了 Authorization 头字段的使用，第 22.4 节描述了在与 HTTP 认证一起使用时的语法和语义。

该头字段与 Proxy-Authorization 一起，打破了关于多个头字段值的一般规则。尽管不是逗号分隔的列表，该头字段名可以出现多次，并且 MUST NOT 使用第 7.3 节所述的通常规则合并为单个头条。

在下面的示例中，Digest 参数周围没有引号：

```abnf
Authorization: Digest username="Alice", realm="atlanta.com",
 nonce="84a4cc6f3082121f32b42a2187831a9e",
 response="7587245234b3434cc3412213e5f113a5432"
```

<a id="sec-20.8"></a>

### 20.8 Call-ID

Call-ID 头字段唯一标识某个特定的邀请，或某个特定客户端的全部注册。单个多媒体会议可以产生若干个具有不同 Call-ID 的呼叫，例如，当某个用户多次邀请同一个人参加同一个（长时间的）会议时。Call-ID 区分大小写，并且简单地逐字节比较。

Call-ID 头字段的紧凑形式是 i。

示例：

Call-ID: f81d4fae-7dec-11d0-a765-00a0c91e6bf6@biloxi.com i:f81d4fae-7dec-11d0-a765-00a0c91e6bf6@192.0.2.4

<a id="sec-20.9"></a>

### 20.9 Call-Info

Call-Info 头字段提供关于主叫方或被叫方的附加信息，取决于它出现在请求还是响应中。URI 的用途由 "purpose" 参数描述。"icon" 参数指定一幅适合作为主叫方或被叫方图标表示的图像。"info" 参数概括地描述主叫方或被叫方，例如通过一个网页。"card" 参数提供一张名片，例如采用 vCard [36] 或 LDIF [37] 格式。可以使用 IANA 和第 27 节中的过程注册额外的 token。

使用 Call-Info 头字段可能构成安全风险。如果被叫方获取了恶意主叫方提供的 URI，被叫方可能面临显示不适当或具冒犯性的内容、危险或非法内容等风险。因此，推荐（RECOMMENDED）UA 只有在能够验证发起该头字段的网元的真实性并信任该网元时，才呈现 Call-Info 头字段中的信息。该网元不必是对端 UA；代理也可以把该头字段插入请求中。

示例：

```text
Call-Info: <http://wwww.example.com/alice/photo.jpg> ;purpose=icon,
  <http://www.example.com/alice/> ;purpose=info
```

<a id="sec-20.10"></a>

### 20.10 Contact

Contact 头字段值提供一个 URI，其含义取决于它所在的请求或响应的类型。

Contact 头字段值可以含有显示名、带 URI 参数的 URI，以及头参数。

本文档定义了 Contact 参数 "q" 和 "expires"。这些参数仅在 Contact 出现在 REGISTER 请求或响应中，或出现在 3xx 响应中时使用。其他规范中可以定义额外的参数。

当该头字段值含有显示名时，包含所有 URI 参数的 URI 被括在 "`<" 和 ">`" 内。如果没有 "`<" 和 ">`"，则 URI 之后的所有参数是头参数，而不是 URI 参数。显示名可以是 token，或者在需要更大字符集时是带引号的字符串。

即使 "display-name" 为空，如果 "addr-spec" 含有逗号、分号或问号，也 MUST 使用 "name-addr" 形式。display-name 与 "&lt;" 之间可以有也可以没有 LWS。

这些用于解析显示名、URI 与 URI 参数以及头参数的规则，也适用于头字段 To 和 From。

Contact 头字段的作用类似于 HTTP 中的 Location 头字段。然而，HTTP 头字段只允许一个地址，且不加引号。由于 URI 可以含有作为保留字符的逗号和分号，它们可能分别被误认为头定界符或参数定界符。

Contact 头字段的紧凑形式是 m（表示 "moved"）。

示例：

Contact: "Mr. Watson" `<sip:watson@worcester.bell-telephone.com>` ;q=0.7; expires=3600, "Mr. Watson" `<mailto:watson@bell-telephone.com>` ;q=0.1 m: `<sips:bob@192.0.2.4>`;expires=60

<a id="sec-20.11"></a>

### 20.11 Content-Disposition

Content-Disposition 头字段描述消息体（或对于多部分消息，某个消息体部件）应如何被 UAC 或 UAS 解释。该 SIP 头字段扩展了 MIME Content-Type（RFC 2183 [18]）。

SIP 定义了 Content-Disposition 头的若干新的“disposition-type”。值 "session" 表明该消息体部件描述一个会话，用于呼叫或早期（呼叫前）媒体。值 "render" 表明该消息体部件应被显示或以其他方式呈现给用户。注意使用值 "render" 而非 "inline"，是为了避免“该 MIME 体作为整个消息呈现的一部分被显示”这一含义（因为 SIP 消息的 MIME 体往往并不显示给用户）。为向后兼容，如果 Content-Disposition 头字段缺失，则服务器 SHOULD 假定 Content-Type 为 application/sdp 的消息体的 disposition 为 "session"，而其他内容类型为 "render"。

disposition 类型 "icon" 表明该消息体部件含有一幅适合作为主叫方或被叫方图标表示的图像，它可以由用户代理在收到消息时信息性地呈现，或者在对话进行期间持久地呈现。值 "alert" 表明该消息体部件含有诸如音频片段之类的信息，应由用户代理呈现以试图提醒用户已收到请求（通常是发起对话的请求）；例如，在发送 180 Ringing 临时响应之后，该提醒体可以作为电话呼叫的振铃音来呈现。

任何向用户呈现内容的、带有某 "disposition-type" 的 MIME 体，只应在消息已被正确认证时才被处理。

handling 参数（handling-param）描述当 UAS 收到一个其内容类型或 disposition 类型不被理解的消息体时应如何反应。该参数已定义值为 "optional" 和 "required"。如果 handling 参数缺失，则 SHOULD 假定值为 "required"。handling 参数在 RFC 3204 [19] 中描述。

如果该头字段缺失，则由 MIME 类型决定默认的内容 disposition。如果也没有，则假定为 "render"。

示例：

Content-Disposition: session

<a id="sec-20.12"></a>

### 20.12 Content-Encoding

Content-Encoding 头字段用作 "media-type" 的修饰。当它存在时，其值表明对实体主体应用了哪些额外内容编码，从而为获得 Content-Type 头字段所引用的 media-type，MUST 应用哪些解码机制。Content-Encoding 主要用于允许消息体被压缩而不丢失其底层媒体类型的标识。

如果对某个实体主体应用了多个编码，则内容编码 MUST 按它们被应用的顺序列出。

所有 content-coding 值都不区分大小写。IANA 充当 content-coding 值 token 的注册机构。content-coding 的语法定义见 [H3.5]。

客户端 MAY 对请求中的消息体应用内容编码。服务器 MAY 对响应中的消息体应用内容编码。服务器 MUST 只使用请求的 Accept-Encoding 头字段中列出的编码。

Content-Encoding 头字段的紧凑形式是 e。示例：

Content-Encoding: gzip e: tar

<a id="sec-20.13"></a>

### 20.13 Content-Language

见 [H14.12]。示例：

Content-Language: fr

<a id="sec-20.14"></a>

### 20.14 Content-Length

Content-Length 头字段以十进制八位组数表示发送给接收方的消息体大小。应用程序 SHOULD 使用该字段来表示待传输的消息体大小，而不论该实体的媒体类型为何。如果使用基于流的协议（如 TCP）作为传输，则 MUST 使用该头字段。

消息体的大小不包括分隔头字段与消息体的 CRLF。任何大于或等于零的 Content-Length 都是合法值。如果消息中不存在消息体，则 Content-Length 头字段值 MUST 被设置为零。

能够省略 Content-Length 简化了动态生成响应的类 cgi 脚本的编写。

该头字段的紧凑形式是 l。

示例：

Content-Length: 349 l: 173

<a id="sec-20.15"></a>

### 20.15 Content-Type

Content-Type 头字段表明发送给接收方的消息体的媒体类型。"media-type" 元素在 [H3.7] 中定义。如果消息体非空，则 Content-Type 头字段 MUST 存在。如果消息体为空而存在 Content-Type 头字段，它表明该特定类型的消息体长度为零（例如一个空的音频文件）。

该头字段的紧凑形式是 c。

示例：

Content-Type: application/sdp c: text/html; charset=ISO-8859-4

<a id="sec-20.16"></a>

### 20.16 CSeq

请求中的 CSeq 头字段含有一个十进制序列号以及该请求的方法。该序列号 MUST 能够表示为 32 位无符号整数。CSeq 的方法部分区分大小写。CSeq 头字段的作用是在对话内对事务排序，提供唯一标识事务的手段，以及区分新请求与请求重传。如果序列号和请求方法都相同，则两个 CSeq 头字段被视为相等。示例：

CSeq: 4711 INVITE

<a id="sec-20.17"></a>

### 20.17 Date

Date 头字段含有日期和时间。与 HTTP/1.1 不同，SIP 仅支持最新的 RFC 1123 [20] 日期格式。与 [H3.3] 一样，SIP 把 SIP-date 中的时区限制为 "GMT"，而 RFC 1123 允许任何时区。RFC 1123 日期是区分大小写的。

Date 头字段反映该请求或响应首次被发送的时间。

Date 头字段可被没有电池供电时钟的简单终端系统用来获得当前时间的概念。然而，在其 GMT 形式下，它要求客户端知道其相对于 GMT 的偏移。

示例：

Date: Sat, 13 Nov 2010 23:29:00 GMT

<a id="sec-20.18"></a>

### 20.18 Error-Info

Error-Info 头字段提供关于错误状态响应的附加信息的指针。

SIP UAC 的用户界面能力各不相同，从 PC 软客户端的弹出窗口和音频，到“黑电话”或经网关连接的端点上仅有音频。Error-Info 头字段使服务器无需在“发送带有详细原因短语的错误状态码”与“播放一段录音”之间作出选择，而是允许两者都发送。随后 UAC 可以选择向主叫方呈现哪一种错误指示。

UAC MAY 把 Error-Info 头字段中的 SIP 或 SIPS URI 视为重定向中的 Contact 一样处理，并生成一个新的 INVITE，从而建立一个录音通告会话。非 SIP URI MAY 被呈现给用户。

示例：

```text
SIP/2.0 404 The number you have dialed is not in service
Error-Info: <sip:not-in-service-recording@atlanta.com>
```

<a id="sec-20.19"></a>

### 20.19 Expires

Expires 头字段给出该消息（或内容）过期之后的相对时间。

其确切含义取决于方法。

INVITE 中的过期时间不影响可能因该邀请而产生的实际会话的持续时间。不过，会话描述协议可能提供表达会话持续时间时限的能力。

该字段的值为介于 0 与 (2\*\*32)-1 之间的整数秒数（十进制），自收到该请求时起算。

示例：

Expires: 5

<a id="sec-20.20"></a>

### 20.20 From

From 头字段表明该请求的发起方。它可能与对话的发起方不同。被叫方向主叫方发送的请求在 From 头字段中使用被叫方的地址。

可选的 "display-name" 意在被人类用户界面呈现。如果客户端身份需要保持隐藏，系统 SHOULD 使用显示名 "Anonymous"。即使 "display-name" 为空，如果 "addr-spec" 含有逗号、问号或分号，也 MUST 使用 "name-addr" 形式。语法问题在第 7.3.1 节中讨论。

如果两个 From 头字段的 URI 匹配且其参数匹配，则它们是等价的。为比较目的，一方头字段中存在而另一方不存在的扩展参数被忽略。这意味着显示名以及尖括号的有无都不影响匹配。

解析显示名、URI 与 URI 参数以及头字段参数的规则见第 20.10 节。

From 头字段的紧凑形式是 f。

示例：

```text
From: "A. G. Bell" <sip:agb@bell-telephone.com> ;tag=a48s
From: sip:+12125551212@server.phone2net.com;tag=887s
f: Anonymous <sip:c8oqz84zk7z@privacy.org>;tag=hyh8
```

<a id="sec-20.21"></a>

### 20.21 In-Reply-To

In-Reply-To 头字段枚举本次呼叫所引用或所回复的 Call-ID。这些 Call-ID 可能已被客户端缓存，然后包含在一次回呼的该头字段中。

这允许自动呼叫分配系统把回呼路由到首次呼叫的发起方。这也允许被叫方过滤呼叫，从而只接受针对其自己发起的呼叫的回呼。该字段不能替代请求认证。

示例：

In-Reply-To: 70710@saturn.bell-tel.com, 17320@saturn.bell-tel.com

<a id="sec-20.22"></a>

### 20.22 Max-Forwards

Max-Forwards 头字段必须与任何 SIP 方法一起使用，以限制可以把请求转发到下一个下游服务器的代理或网关数量。当客户端试图追踪一条看起来在链中部失败或成环的请求链时，这也很有用。

Max-Forwards 值为 0-255 范围内的一个整数，表明该请求消息被允许转发的剩余次数。该计数由每个转发该请求的服务器递减。推荐的初始值为 70。

该头字段应由无法以其他方式保证环路检测的网元插入。例如，B2BUA 应插入一个 Max-Forwards 头字段。

示例：

Max-Forwards: 6

<a id="sec-20.23"></a>

### 20.23 Min-Expires

Min-Expires 头字段传达该服务器所管理的软状态元素所支持的最小刷新间隔。这包括由注册服务器保存的 Contact 头字段。该头字段含有 0 到 (2\*\*32)-1 的十进制整数秒数。该头字段在 423（Interval Too Brief，间隔过短）响应中的用法在第 10.2.8 节、第 10.3 节和第 21.4.17 节中描述。

示例：

Min-Expires: 60

<a id="sec-20.24"></a>

### 20.24 MIME-Version

见 [H19.4.1]。

示例：

MIME-Version: 1.0

<a id="sec-20.25"></a>

### 20.25 Organization

Organization 头字段传达发出该请求或响应的 SIP 网元所属组织的名称。

客户端软件 MAY 使用该字段来过滤呼叫。

示例：

Organization: Boxes by Bob

<a id="sec-20.26"></a>

### 20.26 Priority

Priority 头字段表明客户端所感知的请求紧急程度。Priority 头字段描述该 SIP 请求对于接收方人员或其代理而言应具有的优先级。例如，它可以被纳入关于呼叫路由和接受的决定。对于这些决定，不含 Priority 头字段的消息 SHOULD 被当作指定了 "normal" 的 Priority 对待。Priority 头字段不影响通信资源的使用，例如路由器中的数据包转发优先级或对 PSTN 网关中电路的使用。该头字段可以取值为 "non-urgent"、"normal"、"urgent" 和 "emergency"，但其他取值可以在别处定义。推荐（RECOMMENDED）仅当生命、肢体或财产处于紧迫危险时才使用 "emergency" 值。除此之外，没有为该头字段定义任何语义。

这些是 RFC 2076 [38] 的取值，另加 "emergency"。

示例：

```text
Subject: A tornado is heading our way!
Priority: emergency
```

<a id="upd-RFC6878-2"></a>

> **【更新块 RFC6878-2】**
>
> - **依据**：RFC 6878 §2
> - **对象**：RFC 3261 §20.26 Priority
> - **类型**：补充 (IANA 注册表)
> - **说明**：为 Priority 头字段建立取值注册表 (non-urgent/normal/urgent/emergency)，注册策略 IETF Review。
>
> ---
>
> [补充] RFC 6878 在 "Session Initiation Protocol (SIP) Parameters" 下新增"Priority Header Field Values" 子注册表，初始值：
>
> ```text
> non-urgent | RFC 3261
> normal     | RFC 3261
> urgent     | RFC 3261
> emergency  | RFC 3261
> ```
>
> 注册策略为 IETF Review (RFC 5226)。该 RFC 未修改 §20.26 的规范文本，仅将“additional values can be defined elsewhere”落到注册表管理。

或

```text
Subject: Weekend plans
Priority: non-urgent
```

<a id="sec-20.27"></a>

### 20.27 Proxy-Authenticate

Proxy-Authenticate 头字段值含有一个认证挑战。

该头字段的用法在 [H14.33] 中定义。关于其用法的更多细节见第 22.3 节。

示例：

```abnf
Proxy-Authenticate: Digest realm="atlanta.com",
 domain="sip:ss1.carrier.com", qop="auth",
 nonce="f84f1cec41e6cbe5aea9c8e88d359",
 opaque="", stale=FALSE, algorithm=MD5
```

<a id="sec-20.28"></a>

### 20.28 Proxy-Authorization

Proxy-Authorization 头字段允许客户端向要求认证的代理表明自身（或其用户）身份。Proxy-Authorization 字段值由凭据组成，其中含有用户代理针对该代理和/或所请求资源的 realm 的认证信息。

关于该头字段用法的定义见第 22.3 节。

该头字段与 Authorization 一起，打破了关于多个头字段名的一般规则。尽管不是逗号分隔的列表，该头字段名可以出现多次，并且 MUST NOT 使用第 7.3.1 节所述的通常规则合并为单个头条。

示例：

```abnf
Proxy-Authorization: Digest username="Alice", realm="atlanta.com",
   nonce="c60f3082ee1212b402a21831ae",
   response="245f23415f11432b3434341c022"
```

<a id="sec-20.29"></a>

### 20.29 Proxy-Require

Proxy-Require 头字段用于指示代理敏感的特性，这些特性必须由代理支持。关于该消息的机制和用法示例的更多细节，见第 20.32 节。

示例：

Proxy-Require: foo

<a id="sec-20.30"></a>

### 20.30 Record-Route

Record-Route 头字段由代理插入请求中，以强制该对话中今后的请求都经该代理路由。

其与 Route 头字段一起使用的示例在第 16.12.1 节中描述。

示例：

```text
Record-Route: <sip:server10.biloxi.com;lr>,
              <sip:bigbox3.site3.atlanta.com;lr>
```

<a id="sec-20.31"></a>

### 20.31 Reply-To

Reply-To 头字段含有一个逻辑回呼 URI，它可能与 From 头字段不同。例如，该 URI MAY 用于回呼未接听的呼叫或未建立的会话。如果用户希望保持匿名，则该头字段 SHOULD 要么从请求中省略，要么以不泄露任何私人信息的方式填充。

即使 "display-name" 为空，如果 "addr-spec" 含有逗号、问号或分号，也 MUST 使用 "name-addr" 形式。语法问题在第 7.3.1 节中讨论。

示例：

Reply-To: Bob `<sip:bob@biloxi.com>`

<a id="sec-20.32"></a>

### 20.32 Require

Require 头字段由 UAC 用来告知 UAS：UAC 期望 UAS 支持哪些选项才能处理该请求。虽然是一个可选头字段，但如果 Require 存在，则 MUST NOT 被忽略。

Require 头字段含有第 19.2 节所述的一组 option tag。每个 option tag 定义一个必须被理解才能处理该请求的 SIP 扩展。通常用其来表明需要理解一组特定的扩展头字段。符合本规范的 UAC MUST 只包含与标准跟踪 RFC 对应的 option tag。

示例：

Require: 100rel

<a id="sec-20.33"></a>

### 20.33 Retry-After

Retry-After 头字段可以与 500（Server Internal Error）或 503（Service Unavailable）响应一起使用，以表明该服务预期对请求客户端不可用的时长；也可以与 404（Not Found）、413（Request Entity Too Large）、480（Temporarily Unavailable）、486（Busy Here）、600（Busy）或 603（Decline）响应一起使用，以表明被叫方预期何时再次可用。该字段的值为该响应时刻之后的正整数秒数（十进制）。

可使用一个可选注释来表明关于回呼时间的附加信息。可选的 "duration" 参数表明被叫方自最初可用时刻起将可被联系多久。如果未给出 duration 参数，则假定该服务无限期可用。

示例：

```text
Retry-After: 18000;duration=3600
Retry-After: 120 (I'm in a meeting)
```

<a id="sec-20.34"></a>

### 20.34 Route

Route 头字段用于强制使某个请求经所列的一组代理路由。Route 头字段的使用示例在第 16.12.1 节中。

示例：

```text
Route: <sip:bigbox3.site3.atlanta.com;lr>,
       <sip:server10.biloxi.com;lr>
```

<a id="sec-20.35"></a>

### 20.35 Server

Server 头字段含有关于 UAS 处理该请求所用软件的信息。

泄露服务器的具体软件版本，可能使服务器更容易受到针对已知含有安全漏洞的软件的攻击。实现者 SHOULD 把 Server 头字段做成可配置选项。

示例：

Server: HomeServer v2

<a id="sec-20.36"></a>

### 20.36 Subject

Subject 头字段提供一个摘要或表明呼叫的性质，从而无需解析会话描述即可进行呼叫过滤。会话描述不必使用与邀请相同的主题指示。

Subject 头字段的紧凑形式是 s。

示例：

Subject: Need more boxes s: Tech Support

<a id="sec-20.37"></a>

### 20.37 Supported

Supported 头字段枚举由 UAC 或 UAS 所支持的全部扩展。

Supported 头字段含有第 19.2 节所述的一组 option tag，它们是 UAC 或 UAS 所理解的。符合本规范的 UA MUST 只包含与标准跟踪 RFC 对应的 option tag。如果为空，意味着不支持任何扩展。

Supported 头字段的紧凑形式是 k。

示例：

Supported: 100rel

<a id="sec-20.38"></a>

### 20.38 Timestamp

Timestamp 头字段描述 UAC 向 UAS 发送该请求的时间。

关于如何对含有该头字段的请求生成响应，详见第 8.2.6 节。尽管这里没有定义利用该头字段的规范性行为，但它允许扩展或 SIP 应用获得 RTT 估计。

示例：

Timestamp: 54

<a id="sec-20.39"></a>

### 20.39 To

To 头字段指定该请求的逻辑接收方。

可选的 "display-name" 意在被人类用户界面呈现。"tag" 参数充当对话标识的一种通用机制。

关于 "tag" 参数的细节见第 19.3 节。

To 头字段的相等比较与 From 头字段的比较相同。解析显示名、URI 与 URI 参数以及头字段参数的规则见第 20.10 节。

To 头字段的紧凑形式是 t。

以下是合法的 To 头字段示例：

To: The Operator `<sip:operator@cs.columbia.edu>`;tag=287447 t: sip:+12125551212@server.phone2net.com

<a id="sec-20.40"></a>

### 20.40 Unsupported

Unsupported 头字段列出 UAS 不支持的特性。其动机见第 20.32 节。

示例：

Unsupported: foo

<a id="sec-20.41"></a>

### 20.41 User-Agent

User-Agent 头字段含有关于发起该请求的 UAC 的信息。该头字段的语义在 [H14.43] 中定义。

泄露用户代理的具体软件版本，可能使用户代理更容易受到针对已知含有安全漏洞的软件的攻击。实现者 SHOULD 把 User-Agent 头字段做成可配置选项。

示例：

User-Agent: Softphone Beta1.5

<a id="sec-20.42"></a>

### 20.42 Via

Via 头字段表明该请求迄今所经过的路径，并表明在路由响应时应遵循的路径。Via 头字段值中的 branch ID 参数充当事务标识符，并被代理用来检测环路。

Via 头字段值含有用于发送该消息的传输协议、客户端的主机名或网络地址，以及（可能的）它希望接收响应的端口号。Via 头字段值还可以含有诸如 "maddr"、"ttl"、"received" 和 "branch" 等参数，其含义和用法在其他章节中描述。对于符合本规范的实现，branch 参数的值 MUST 以魔法 cookie "z9hG4bK" 开头，如第 8.1.1.7 节所讨论。

这里定义的传输协议有 "UDP"、"TCP"、"TLS" 和 "SCTP"。"TLS" 表示承载于 TCP 之上的 TLS。当请求被发往 SIPS URI 时，协议仍指示 "SIP"，而传输协议为 TLS。

```text
Via: SIP/2.0/UDP erlang.bell-telephone.com:5060;branch=z9hG4bK87asdks7
Via: SIP/2.0/UDP 192.0.2.1:5060 ;received=192.0.2.207
     ;branch=z9hG4bK77asjd
```

Via 头字段的紧凑形式是 v。

在本示例中，该消息来自一台具有两个地址（192.0.2.1 和 192.0.2.207）的多宿主主机。发送方关于将使用哪个网络接口的猜测是错误的。Erlang.bell-telephone.com 注意到了这一不匹配，并向前一跳的 Via 头字段值添加了一个参数，其中含有该数据包实际来自的地址。

主机或网络地址以及端口号不要求遵循 SIP URI 语法。具体而言，"：" 或 "/" 两侧允许有 LWS，如下所示：

```text
Via: SIP / 2.0 / UDP first.example.com: 4000;ttl=16
  ;maddr=224.2.0.1 ;branch=z9hG4bKa7c6a8dlze.1
```

尽管本规范要求 branch 参数出现在所有请求中，该头字段的 BNF 却表明它是可选的。这允许与不必插入 branch 参数的 RFC 2543 网元进行互操作。

如果两个 Via 头字段的 sent-protocol 和 sent-by 字段相等、两者具有相同的参数集合，且所有参数的值都相等，则这两个 Via 头字段相等。

<a id="sec-20.43"></a>

### 20.43 Warning

Warning 头字段用于携带关于响应状态的附加信息。Warning 头字段值随响应发送，含有三位数字的警告码、主机名和警告文本。

"warn-text" 应使用最有可能被接收该响应的人类用户所理解的自然语言。这一决定可以基于任何可用的知识，例如用户所在位置、请求中的 Accept-Language 字段，或响应中的 Content-Language 字段。默认语言为 i-default [21]。

下面列出当前已定义的 "warn-code"，附有推荐的英文 warn-text 及其含义说明。这些警告描述由会话描述引起的失败。以 "3" 开头的警告码的第一位数字表示 SIP 特有的警告。警告 300 到 329 保留用于指示会话描述中关键词的问题，330 到 339 是与会话描述中所请求的基本网络服务相关的警告，370 到 379 是与会话描述中所请求的定量 QoS 参数相关的警告，390 到 399 是不属于上述任何类别的杂项警告。

300 Incompatible network protocol（不兼容的网络协议）：会话描述中所含的一个或多个网络协议不可用。

301 Incompatible network address formats（不兼容的网络地址格式）：会话描述中所含的一个或多个网络地址格式不可用。

302 Incompatible transport protocol（不兼容的传输协议）：会话描述中所描述的一个或多个传输协议不可用。

303 Incompatible bandwidth units（不兼容的带宽单位）：会话描述中所含的一个或多个带宽计量单位未被理解。

304 Media type not available（媒体类型不可用）：会话描述中所含的一个或多个媒体类型不可用。

305 Incompatible media format（不兼容的媒体格式）：会话描述中所含的一个或多个媒体格式不可用。

306 Attribute not understood（属性未被理解）：会话描述中的一个或多个媒体属性不受支持。

307 Session description parameter not understood（会话描述参数未被理解）：某个未在上述列出的参数未被理解。

330 Multicast not available（多播不可用）：用户所在的站点不支持多播。

331 Unicast not available（单播不可用）：用户所在的站点不支持单播通信（通常由于存在防火墙）。

370 Insufficient bandwidth（带宽不足）：会话描述中所指定或由媒体所定义的带宽超过了已知可用的带宽。

399 Miscellaneous warning（杂项警告）：警告文本可以含有呈现给人类用户或被记录下来的任意信息。收到该警告的系统 MUST NOT 采取任何自动动作。

```text
1xx and 2xx have been taken by HTTP/1.1.
```

可以通过 IANA 定义额外的 "warn-code"，如第 27.2 节所规定。

示例：

```text
Warning: 307 isi.edu "Session parameter 'foo' not understood"
Warning: 301 isi.edu "Incompatible network address type 'E.164'"
```

<a id="upd-RFC5630-20-43"></a>

> **【更新块 RFC5630-20.43】**
>
> - **依据**：RFC 5630 附录 A
> - **对象**：RFC 3261 §20.43 Warning (第3段)
> - **类型**：改写 (措辞)
> - **说明**：警告描述对象由 session description 改为 SIP；390→380；miscellaneous warnings→miscellaneous SIP-related warnings。
>
> ---
>
> **[改写 §20.43 第3段中的措辞]**
> - 首句 "the session description" 替换为 "SIP"；
> - 该段中的 "390" 替换为 "380"；
> - "miscellaneous warnings" 替换为 "miscellaneous SIP-related warnings"。
>
> **[改写后关键句]**
>
> ```text
> These warnings describe failures induced by SIP.  ...
> 380 through 399 are miscellaneous SIP-related warnings that do not
> fall into one of the above categories.
> ```

<a id="sec-20.44"></a>

### 20.44 WWW-Authenticate

WWW-Authenticate 头字段值含有一个认证挑战。关于其用法的更多细节见第 22.2 节。

示例：

```abnf
WWW-Authenticate: Digest realm="atlanta.com",
  domain="sip:boxesbybob.com", qop="auth",
  nonce="f84f1cec41e6cbe5aea9c8e88d359",
  opaque="", stale=FALSE, algorithm=MD5
```

<a id="upd-RFC6665-8"></a>

> **【更新块 RFC6665-8】**
>
> - **依据**：RFC 6665 §8 (取代 RFC 3265 §4)
> - **对象**：RFC 3261 §20 末尾 (新增方法、头字段与 ABNF)
> - **类型**：补充 (事件通知扩展要素)
> - **说明**：SUBSCRIBE/NOTIFY 方法，Event / Allow-Events / Subscription-State 头字段及 ABNF。
>
> ---
>
> [新增方法] (§8.1)
>
> ```text
> SUBSCRIBEm        = %x53.55.42.53.43.52.49.42.45 ; SUBSCRIBE in caps
> NOTIFYm           = %x4E.4F.54.49.46.59         ; NOTIFY in caps
> extension-method  = SUBSCRIBEm / NOTIFYm / token
> ```
> - SUBSCRIBE：请求在稍后时间异步通知某事件或事件集；方法名大小写敏感。
> - NOTIFY：向已订阅节点通知事件发生及其细节。
> - 二者均属于对话框建立/target-refresh 方法（见 §12.1 更新块）。
>
> [新增头字段] (§8.2)
>
> ```text
> Event             =  ( "Event" / "o" ) HCOLON event-type
>                      *( SEMI event-param )
> event-type        =  event-package *( "." event-template )
> event-package     =  token-nodot
> event-template    =  token-nodot
> token-nodot       =  1*( alphanum / "-" / "!" / "%" / "*"
>                          / "_" / "+" / "`" / "'" / "~" )
> ```
>
> ; "id" 参数已弃用，仅为向后兼容保留
>
> ```text
> event-param       =  generic-param / ( "id" EQUAL token )
>
> Allow-Events      =  ( "Allow-Events" / "u" ) HCOLON event-type
>                      *(COMMA event-type)
>
> Subscription-State   = "Subscription-State" HCOLON substate-value
>                        *( SEMI subexp-params )
> substate-value   = "active" / "pending" / "terminated"
>                    / extension-substate
> extension-substate = token
> subexp-params    =   ("reason" EQUAL event-reason-value)
>                    / ("expires" EQUAL delta-seconds)
>                    / ("retry-after" EQUAL delta-seconds)
>                    / generic-param
> event-reason-value   =   "deactivated"
>                        / "probation"
>                        / "rejected"
>                        / "timeout"
>                        / "giveup"
>                        / "noresource"
>                        / "invariant"
>                        / event-reason-extension
> event-reason-extension = token
> ```
>
> **[使用约束]**
> - Event 仅用于 SUBSCRIBE/NOTIFY 及显式引用它的请求；MUST NOT 出现在其他请求或任何响应中；每个 Event 头字段只允许一个 event type (§8.2.1)。
> - Allow-Events 可用于任何请求或响应 (§8.2.2)。
> - Subscription-State 仅用于 NOTIFY (§8.2.3)。
> - 头字段紧凑形式："o" = Event，"u" = Allow-Events。
>
> [表 2/表 3 增补行] RFC 3265/6665 在 SIP 头字段总表中加入：Allow-Events、Event、Subscription-State；方法总表中加入 SUBSCRIBE、NOTIFY。

<a id="sec-21"></a>

## 21 响应码

这些响应码与 HTTP/1.1 响应码一致并对其进行了扩展。并非所有 HTTP/1.1 响应码都适用，这里只给出适用的那些。其他 HTTP/1.1 响应码 SHOULD NOT 被使用。此外，SIP 定义了一个新类别，即 6xx。

<a id="sec-21.1"></a>

### 21.1 临时响应 1xx

临时响应（也称为信息性响应）表明所联系的服务器正在执行某些进一步的动作，且尚无确定的响应。如果服务器预期需要超过 200 ms 才能获得最终响应，它就发送一个 1xx 响应。请注意，1xx 响应不被可靠地传输。它们绝不会导致客户端发送 ACK。临时（1xx）响应 MAY 含有消息体，包括会话描述。

<a id="sec-21.1.1"></a>

#### 21.1.1 100 Trying

该响应表明该请求已被下一跳服务器收到，并且正在代表本次呼叫采取某种未指明的动作（例如正在查询数据库）。该响应与所有其他临时响应一样，会停止 UAC 对 INVITE 的重传。100（Trying）响应与其他临时响应不同之处在于，它绝不会被有状态代理向上游转发。

<a id="sec-21.1.2"></a>

#### 21.1.2 180 Ringing

收到 INVITE 的 UA 正在试图提醒用户。该响应 MAY 用于启动本地回铃音。

<a id="sec-21.1.3"></a>

#### 21.1.3 181 Call Is Being Forwarded

服务器 MAY 使用该状态码来表明该呼叫正在被转发到另一组目的地。

<a id="sec-21.1.4"></a>

#### 21.1.4 182 Queued

被叫方暂时不可用，但服务器已决定把该呼叫排队而不是拒绝它。当被叫方变得可用时，它将返回适当的最终状态响应。原因短语 MAY 给出关于该呼叫状态的更多细节，例如 "5 calls queued; expected waiting time is 15 minutes"（已排队 5 个呼叫；预计等待 15 分钟）。服务器 MAY 发出若干个 182（Queued）响应，以向主叫方更新该排队呼叫的状态。

<a id="sec-21.1.5"></a>

#### 21.1.5 183 Session Progress

183（Session Progress，会话进展）响应用于传达关于该呼叫进展的、未另行分类的信息。Reason-Phrase、头字段或消息体 MAY 用于传达关于呼叫进展的更多细节。

<a id="sec-21.2"></a>

### 21.2 成功 2xx

请求已成功。

<a id="sec-21.2.1"></a>

#### 21.2.1 200 OK

请求已成功。随响应返回的信息取决于请求所使用的方法。

<a id="sec-21.3"></a>

### 21.3 重定向 3xx

3xx 响应给出关于用户新位置的信息，或关于可能满足该呼叫的替代服务的信息。

<a id="sec-21.3.1"></a>

#### 21.3.1 300 Multiple Choices

该请求中的地址解析为若干个选择，每个都有其自己的特定位置，用户（或 UA）可以选定一个首选的通信端点并把其请求重定向到该位置。

如果 Accept 请求头字段允许，该响应 MAY 包含一个消息体，其中含有一组资源特征和位置，用户或 UA 可以从中选择最合适的一个。然而，尚未为该消息体定义任何 MIME 类型。

这些选择也应该以 Contact 字段的形式列出（第 20.10 节）。与 HTTP 不同，SIP 响应 MAY 含有多个 Contact 字段，或一个 Contact 字段中的一列地址。UA MAY 使用 Contact 头字段值进行自动重定向，或 MAY 要求用户确认某个选择。然而，本规范未定义此类自动选择的任何标准。

如果被叫方可以在若干个不同位置被联系到，而服务器不能或不愿代理该请求，则该状态响应是适当的。

<a id="sec-21.3.2"></a>

#### 21.3.2 301 Moved Permanently

该用户已不能再在 Request-URI 中的地址处被找到，请求客户端 SHOULD 在 Contact 头字段所给出的新地址（第 20.10 节）重试。请求方 SHOULD 用这个新值更新任何本地目录、地址簿和用户位置缓存，并把今后的请求重定向到所列出的地址。

<a id="sec-21.3.3"></a>

#### 21.3.3 302 Moved Temporarily

请求客户端 SHOULD 在 Contact 头字段所给出的新地址（第 20.10 节）重试请求。新请求的 Request-URI 使用该响应中 Contact 头字段的值。

Contact URI 的有效期可以通过 Expires（第 20.19 节）头字段或 Contact 头字段中的 expires 参数来表明。代理和 UA 都 MAY 在过期时间内缓存该 URI。如果没有显式的过期时间，则该地址仅在本次递归中有效一次，且 MUST NOT 为今后的事务而缓存。

如果从 Contact 头字段缓存的 URI 失败，则可以再次把被重定向请求中的 Request-URI 尝试一次。

该临时 URI 可能在过期时间之前就已失效，而新的临时 URI 可能已可用。

<a id="sec-21.3.4"></a>

#### 21.3.4 305 Use Proxy

所请求的资源 MUST 通过 Contact 字段所给出的代理来访问。Contact 字段给出该代理的 URI。接收方应通过该代理重复这单个请求。305（Use Proxy，使用代理）响应 MUST 只由 UAS 生成。

<a id="sec-21.3.5"></a>

#### 21.3.5 380 Alternative Service

该呼叫未成功，但可能有替代服务。

替代服务在响应的消息体中描述。此类消息体的格式未在此定义，可能成为未来标准化的主题。

<a id="sec-21.4"></a>

### 21.4 请求失败 4xx

4xx 响应是来自某个特定服务器的确定失败响应。客户端 SHOULD NOT 不加修改地重试同一请求（例如添加适当的授权信息）。不过，向另一台服务器发送同一请求可能会成功。

<a id="sec-21.4.1"></a>

#### 21.4.1 400 Bad Request

由于语法格式有误，该请求无法被理解。Reason-Phrase SHOULD 更详细地指明语法问题，例如 "Missing Call-ID header field"（缺少 Call-ID 头字段）。

<a id="sec-21.4.2"></a>

#### 21.4.2 401 Unauthorized

该请求需要用户认证。该响应由 UAS 和注册服务器发出，而 407（Proxy Authentication Required）由代理服务器使用。

<a id="sec-21.4.3"></a>

#### 21.4.3 402 Payment Required

保留供今后使用。

<a id="sec-21.4.4"></a>

#### 21.4.4 403 Forbidden

服务器理解了该请求，但拒绝完成它。授权不会有帮助，且该请求 SHOULD NOT 被重复。

<a id="sec-21.4.5"></a>

#### 21.4.5 404 Not Found

服务器已有确定的信息表明该用户在 Request-URI 所指定的域中不存在。如果 Request-URI 中的域与接收该请求的一方所处理的任何域都不匹配，也会返回该状态。

<a id="sec-21.4.6"></a>

#### 21.4.6 405 Method Not Allowed

Request-Line 中所指定的方法是被理解的，但不允许用于 Request-URI 所标识的地址。

该响应 MUST 包含一个 Allow 头字段，其中含有针对所指示地址的合法方法列表。

<a id="sec-21.4.7"></a>

#### 21.4.7 406 Not Acceptable

由该请求标识的资源只能生成内容特征（依据请求中所发送的 Accept 头字段）不可接受的响应实体。

<a id="sec-21.4.8"></a>

#### 21.4.8 407 Proxy Authentication Required

该码与 401（Unauthorized）类似，但表明客户端必须先向代理认证自身。SIP 接入认证在第 26 节和第 22.3 节中说明。

该状态码可以用于这样的应用：需要对通信信道（例如电话网关）的访问而不是对被叫方的访问进行认证。

<a id="sec-21.4.9"></a>

#### 21.4.9 408 Request Timeout

服务器无法在适当的时间内产生响应，例如它未能及时确定用户的位置。客户端 MAY 在此后任何时候不加修改地重复该请求。

<a id="sec-21.4.10"></a>

#### 21.4.10 410 Gone

所请求的资源已不再在服务器上可用，且没有已知的转发地址。预期这种情况被视为永久的。如果服务器不知道或没有能力确定该情况是否为永久的，则 SHOULD 改用状态码 404（Not Found）。

<a id="sec-21.4.11"></a>

#### 21.4.11 413 Request Entity Too Large

服务器拒绝处理某个请求，因为该请求实体主体大于服务器愿意或能够处理的大小。服务器 MAY 关闭连接以防止客户端继续该请求。

如果该情况是暂时的，服务器 SHOULD 包含一个 Retry-After 头字段，以表明它是暂时的以及客户端在多久之后 MAY 再试。

<a id="sec-21.4.12"></a>

#### 21.4.12 414 Request-URI Too Long

服务器拒绝为该请求服务，因为 Request-URI 长于服务器愿意解释的长度。

<a id="sec-21.4.13"></a>

#### 21.4.13 415 Unsupported Media Type

服务器拒绝为该请求服务，因为该请求的消息体采用服务器针对所请求方法不支持的格式。服务器 MUST 根据内容的具体问题，使用 Accept、Accept-Encoding 或 Accept-Language 头字段返回一个可接受格式的列表。UAC 对该响应的处理在第 8.1.3.5 节中描述。

<a id="sec-21.4.14"></a>

#### 21.4.14 416 Unsupported URI Scheme

服务器无法处理该请求，因为 Request-URI 中 URI 的方案不为该服务器所知。客户端对该响应的处理在第 8.1.3.5 节中描述。

<a id="sec-21.4.15"></a>

#### 21.4.15 420 Bad Extension

服务器不理解在 Proxy-Require（第 20.29 节）或 Require（第 20.32 节）头字段中所指定的协议扩展。服务器 MUST 在响应的 Unsupported 头字段中包含所不支持扩展的列表。UAC 对该响应的处理在第 8.1.3.5 节中描述。

<a id="sec-21.4.16"></a>

#### 21.4.16 421 Extension Required

UAS 需要某个特定扩展来处理该请求，但该扩展未在请求的 Supported 头字段中列出。带有该状态码的响应 MUST 包含一个 Require 头字段，列出所需的扩展。

除非 UAS 确实无法向客户端提供任何有用的服务，否则 SHOULD NOT 使用该响应。相反，如果某个期望的扩展未在 Supported 头字段中列出，服务器 SHOULD 使用基准 SIP 能力以及客户端所支持的任何扩展来处理该请求。

<a id="sec-21.4.17"></a>

#### 21.4.17 423 Interval Too Brief

服务器拒绝该请求，因为该请求所刷新的资源的过期时间过短。该响应可由注册服务器用来拒绝其 Contact 头字段过期时间过小的注册。该响应及相关 Min-Expires 头字段的用法在第 10.2.8 节、第 10.3 节和第 20.23 节中描述。

<a id="sec-21.4.18"></a>

#### 21.4.18 480 Temporarily Unavailable

被叫方端系统已被成功联系到，但被叫方当前不可用（例如未登录、已登录但处于无法与被叫方通信的状态，或已启用“请勿打扰”功能）。该响应 MAY 在 Retry-After 头字段中表明一个更好的呼叫时间。该用户也可能在其他地方可用（本服务器并不知情）。原因短语 SHOULD 表明被叫方不可用的更精确原因。该值 SHOULD 可由 UA 设置。状态 486（Busy Here）MAY 用于更精确地表明呼叫失败的某个特定原因。

如果某个重定向服务器或代理服务器识别出 Request-URI 所标识的用户，但当前没有该用户的有效转发位置，也会返回该状态。

<a id="sec-21.4.19"></a>

#### 21.4.19 481 Call/Transaction Does Not Exist

该状态表明 UAS 收到了一个不匹配任何现有对话或事务的请求。

<a id="sec-21.4.20"></a>

#### 21.4.20 482 Loop Detected

服务器检测到环路（第 16.3 节第 4 项）。

<a id="sec-21.4.21"></a>

#### 21.4.21 483 Too Many Hops

服务器收到的请求含有一个值为零的 Max-Forwards（第 20.22 节）头字段。

<a id="sec-21.4.22"></a>

#### 21.4.22 484 Address Incomplete

服务器收到的请求的 Request-URI 不完整。SHOULD 在原因短语中提供附加信息。

该状态码允许重叠拨号（overlapped dialing）。在重叠拨号中，客户端不知道拨号串的长度。它发送长度递增的字符串，提示用户输入更多内容，直到不再收到 484（Address Incomplete）状态响应为止。

<a id="sec-21.4.23"></a>

#### 21.4.23 485 Ambiguous

该 Request-URI 是不明确的。该响应 MAY 在 Contact 头字段中含有对可能的明确地址的列举。泄露这些备选可能会侵犯用户或组织的隐私。MUST 能够配置服务器使其以状态 404（Not Found）响应，或对不明确的 Request-URI 抑制可能选项的列举。

对 Request-URI 为 sip:lee@example.com 的请求的示例响应：

```text
SIP/2.0 485 Ambiguous
Contact: Carol Lee <sip:carol.lee@example.com>
Contact: Ping Lee <sip:p.lee@example.com>
Contact: Lee M. Foote <sips:lee.foote@example.com>
```

某些电子邮件和语音邮件系统提供这一功能。使用与 3xx 分开的状态码，是因为语义不同：对于 300，假定通过所提供的选项可联系到同一个人或服务。对于 3xx 响应，自动选择或顺序搜索是有意义的，而对于 485（Ambiguous）响应则需要用户干预。

<a id="sec-21.4.24"></a>

#### 21.4.24 486 Busy Here

被叫方端系统已被成功联系到，但被叫方当前不愿意或无法在该端系统上接听更多呼叫。该响应 MAY 在 Retry-After 头字段中表明一个更好的呼叫时间。该用户也可能在其他地方可用，例如通过语音邮件服务。如果客户端知道没有其他端系统能够接受该呼叫，则 SHOULD 使用状态 600（Busy Everywhere）。

<a id="sec-21.4.25"></a>

#### 21.4.25 487 Request Terminated

该请求被 BYE 或 CANCEL 请求终止。该响应绝不会针对 CANCEL 请求本身返回。

<a id="sec-21.4.26"></a>

#### 21.4.26 488 Not Acceptable Here

该响应与 606（Not Acceptable）含义相同，但仅适用于 Request-URI 所寻址的那个特定资源，且该请求在其他地方可能成功。

响应中 MAY 存在一个含有媒体能力描述的消息体，其格式依据 INVITE 中的 Accept 头字段（如果不存在则为 application/sdp），与对 OPTIONS 请求的 200（OK）响应中的消息体相同。

<a id="sec-21.4.27"></a>

#### 21.4.27 491 Request Pending

该请求被一个在同一对话内已有待处理请求的 UAS 收到。第 14.2 节描述了此类“对撞（glare）”情形如何解决。

<a id="sec-21.4.28"></a>

#### 21.4.28 493 Undecipherable

该请求被一个 UAS 收到，其中含有加密的 MIME 消息体，而接收方不持有或不愿提供适当的解密密钥。该响应 MAY 含有一个单独的消息体，其中含有应当用于加密发往本 UA 的 MIME 消息体的适当公钥。关于该响应码用法的细节见第 23.2 节。

<a id="sec-21.5"></a>

### 21.5 服务器失败 5xx

5xx 响应是服务器自身出错时给出的失败响应。

<a id="sec-21.5.1"></a>

#### 21.5.1 500 Server Internal Error

服务器遇到了意外情况，导致它无法完成该请求。客户端 MAY 显示该具体错误情况，并 MAY 在若干秒后重试该请求。

如果该情况是暂时的，服务器 MAY 使用 Retry-After 头字段表明客户端何时可以重试该请求。

<a id="sec-21.5.2"></a>

#### 21.5.2 501 Not Implemented

服务器不支持完成该请求所需的功能。当 UAS 不识别该请求方法且无法为任何用户支持它时，这是适当的响应。（代理转发所有请求，而不论方法为何。）

请注意，当服务器识别该请求方法、但不允许或不支持该方法时，发送 405（Method Not Allowed）。

<a id="sec-21.5.3"></a>

#### 21.5.3 502 Bad Gateway

服务器作为网关或代理运行时，在试图完成请求的过程中，从其所访问的下游服务器收到了无效响应。

<a id="sec-21.5.4"></a>

#### 21.5.4 503 Service Unavailable

由于服务器暂时的过载或维护，它暂时无法处理该请求。服务器 MAY 在 Retry-After 头字段中表明客户端应何时重试该请求。如果未给出 Retry-After，则客户端 MUST 表现得如同收到了 500（Server Internal Error）响应一样。

收到 503（Service Unavailable）的客户端（代理或 UAC）SHOULD 尝试把请求转发给另一台服务器。如果存在 Retry-After 头字段，则在其中指定的时间内 SHOULD NOT 向该服务器转发任何其他请求。

服务器 MAY 拒绝该连接或丢弃该请求，而不是以 503（Service Unavailable）响应。

<a id="sec-21.5.5"></a>

#### 21.5.5 504 Server Time-out

服务器在试图处理该请求的过程中，未从其访问的外部服务器收到及时的响应。如果在上游服务器的 Expires 头字段所指定的时间内没有响应，则应改用 408（Request Timeout）。

<a id="sec-21.5.6"></a>

#### 21.5.6 505 Version Not Supported

服务器不支持或拒绝支持该请求中所用的 SIP 协议版本。服务器以此表明：除使用此错误消息之外，它无法或不愿使用与客户端相同的主版本来完成该请求。

<a id="sec-21.5.7"></a>

#### 21.5.7 513 Message Too Large

服务器无法处理该请求，因为消息长度超出了其能力。

<a id="sec-21.6"></a>

### 21.6 全局失败 6xx

6xx 响应表明服务器拥有关于某个特定用户的确定信息，而不仅仅是 Request-URI 中所指示的那个特定实例。

<a id="sec-21.6.1"></a>

#### 21.6.1 600 Busy Everywhere

被叫方端系统已被成功联系到，但被叫方忙，且此时不希望接听该呼叫。该响应 MAY 在 Retry-After 头字段中表明一个更好的呼叫时间。如果被叫方不希望透露拒绝该呼叫的原因，则被叫方改用状态码 603（Decline）。仅当客户端知道没有其他端点（例如语音邮件系统）会应答该请求时，才返回该状态响应。否则，应返回 486（Busy Here）。

<a id="sec-21.6.2"></a>

#### 21.6.2 603 Decline

被叫方的机器已被成功联系到，但用户明确表示不愿或无法参与。该响应 MAY 在 Retry-After 头字段中表明一个更好的呼叫时间。仅当客户端知道没有其他端点会应答该请求时，才返回该状态响应。

<a id="sec-21.6.3"></a>

#### 21.6.3 604 Does Not Exist Anywhere

服务器有权威信息表明 Request-URI 中所指示的用户在任何地方都不存在。

<a id="sec-21.6.4"></a>

#### 21.6.4 606 Not Acceptable

用户代理已被成功联系到，但会话描述的某些方面（例如所请求的媒体、带宽或寻址方式）不可接受。

606（Not Acceptable）响应意味着用户希望通信，但无法充分支持所描述的会话。606（Not Acceptable）响应 MAY 在 Warning 头字段中含有一组原因，描述为何不能支持所描述的会话。警告原因码在第 20.43 节中列出。

响应中 MAY 存在一个含有媒体能力描述的消息体，其格式依据 INVITE 中的 Accept 头字段（如果不存在则为 application/sdp），与对 OPTIONS 请求的 200（OK）响应中的消息体相同。

希望协商不会频繁需要进行；而当某个新用户被邀请加入一个已经存在的会议时，协商可能无法进行。是否根据 606（Not Acceptable）响应采取行动，由邀请发起方决定。

仅当客户端知道没有其他端点会应答该请求时，才返回该状态响应。

<a id="upd-RFC6665-8-3"></a>

> **【更新块 RFC6665-8.3】**
>
> - **依据**：RFC 6665 §8.3
> - **对象**：RFC 3261 §21 响应码
> - **类型**：补充 (489 Bad Event；202 弃用)
> - **说明**：新增 489 (Bad Event)；202 (Accepted) 仅保留历史定义、不得再由 SUBSCRIBE/NOTIFY 生成。
>
> ---
>
> [新增 489 (Bad Event) — Client-Error]
>
> ```text
> The 489 (Bad Event) response is used to indicate that the server did
> not understand the event package specified in an "Event" header
> field.
> ```
>
> [202 (Accepted) 的历史化 (RFC 6665 §8.3.1)]
> - 202 仅为历史原因保留在 Success 类别定义中。
> - 实现 MUST 将收到的 202 视为与 200 相同；MUST NOT 对 SUBSCRIBE 或NOTIFY 请求生成 202 响应 (用 200 等成功响应替代)。
> - RFC 3265 曾规定 202 的用法；RFC 6665 已取消其特定语义。

<a id="upd-RFC5626-11-5-11-6"></a>

> **【更新块 RFC5626-11.5/11.6】**
>
> - **依据**：RFC 5626 §11.5, §11.6
> - **对象**：RFC 3261 §21 响应码
> - **类型**：补充 (430, 439)
> - **说明**：新增 430 (Flow Failed) 与 439 (First Hop Lacks Outbound Support)。
>
> ---
>
> [新增 430 (Flow Failed)] — 由边缘代理/注册商在对某条流使用失败时返回，指示该流已失败；客户端据此触发流恢复/重注册 (RFC 5626 §11.5)。[新增 439 (First Hop Lacks Outbound Support)] — registrar 发现首跳(Path 首值)不支持 outbound 时，对携带 reg-id 且 Supported: outbound 的 REGISTER 返回(RFC 5626 §11.6)。

<a id="upd-RFC5393-6-2"></a>

> **【更新块 RFC5393-6.2】**
>
> - **依据**：RFC 5393 §6.2
> - **对象**：RFC 3261 §21 响应码
> - **类型**：补充 (440 Max-Breadth Exceeded)
> - **说明**：新增 440 (Max-Breadth Exceeded) 与 Max-Breadth 机制配套。
>
> ---
>
> [新增 440 (Max-Breadth Exceeded)] — 当代理没有足够的 Max-Breadth 额度完成期望的并行分叉时返回给上游 (RFC 5393 §5、§6.2)。Max-Breadth 头字段 ABNF：
>
> ```text
> Max-Breadth = "Max-Breadth" HCOLON 1*DIGIT
> ```

<a id="sec-22"></a>

## 22 HTTP 认证的使用

SIP 提供一种无状态的、基于挑战的认证机制，它基于 HTTP 中的认证。每当代理服务器或 UA 收到一个请求时（第 22.1 节给出的例外除外），它 MAY 对请求的发起方发起挑战，以要求其证明身份。一旦发起方被识别，请求的接收方 SHOULD 确定该用户是否有权发出该请求。本文档中不推荐也不讨论任何授权系统。

本节所述的 "Digest" 认证机制仅提供消息认证和重放保护，不提供消息完整性或机密性。需要采取超出 Digest 所提供的保护措施，以防止主动攻击者修改 SIP 请求和响应。

请注意，由于其安全性薄弱，"Basic" 认证的使用已被废弃。服务器 MUST NOT 接受使用 "Basic" 授权方案的凭据，并且服务器也 MUST NOT 以 "Basic" 发起挑战。这是与 RFC 2543 相比的一处变化。

<a id="sec-22.1"></a>

### 22.1 框架

SIP 认证的框架与 HTTP（RFC 2617 [17]）的框架非常相似。特别是 auth-scheme、auth-param、challenge、realm、realm-value 和 credentials 的 BNF 完全相同（尽管不允许把 "Basic" 用作方案）。在 SIP 中，UAS 使用 401（Unauthorized）响应来对 UAC 的身份发起挑战。此外，注册服务器和重定向服务器 MAY 使用 401（Unauthorized）响应进行认证，但代理 MUST NOT 这样做，而是 MAY 使用 407（Proxy Authentication Required）响应。在各种消息中包含 Proxy-Authenticate、Proxy-Authorization、WWW-Authenticate 和 Authorization 的要求与 RFC 2617 [17] 中所述相同。

由于 SIP 没有规范根 URL 的概念，保护空间（protection space）的概念在 SIP 中的解释不同。仅由 realm 字符串定义保护域（protection domain）。这是与 RFC 2543 相比的变化，后者中 Request-URI 与 realm 一起定义保护域。

这种先前的保护域定义造成了一些混淆，因为 UAC 所发送的 Request-URI 与发起挑战的服务器所收到的 Request-URI 可能不同，而且事实上 UAC 可能并不知道 Request-URI 的最终形式。此外，先前的定义依赖于 Request-URI 中存在 SIP URI，并且似乎排除了替代的 URI 方案（例如 tel URL）。

对所收到请求进行认证的用户代理或代理服务器的运营者，MUST 遵循以下关于为其服务器创建 realm 字符串的指南：

- realm 字符串 MUST 全局唯一。推荐（RECOMMENDED）realm 字符串含有主机名或域名，遵循 RFC 2617 [17] 第 3.2.1 节中的建议。

- realm 字符串 SHOULD 提供一个可读的标识符，能够呈现给用户。

例如：

```text
INVITE sip:bob@biloxi.com SIP/2.0
Authorization: Digest realm="biloxi.com", <...>
```

一般而言，SIP 认证对某个特定 realm（保护域）是有意义的。因此，对于 Digest 认证，每个这样的保护域都有其自己的一组用户名和口令。如果服务器对某个特定请求不要求认证，它 MAY 接受默认用户名 "anonymous"，其没有口令（口令为 ""）。同样，代表许多用户的 UAC（例如 PSTN 网关）MAY 为其 realm 拥有自己设备特定的用户名和口令，而不是针对特定用户的账户。

尽管服务器可以正当地对大多数 SIP 请求发起挑战，本文档定义了两个在认证方面需要特殊处理的请求：ACK 和 CANCEL。

在使用通过响应携带用于计算 nonce 的值（如 Digest）的认证方案时，对于任何不带响应的请求（包括 ACK）会出现一些问题。因此，INVITE 中任何被服务器接受的凭据，该服务器 MUST 对 ACK 也予以接受。生成 ACK 消息的 UAC 将复制与该 ACK 对应的 INVITE 中出现的所有 Authorization 和 Proxy-Authorization 头字段值。服务器 MUST NOT 试图对 ACK 发起挑战。

尽管 CANCEL 方法确实会有响应（一个 2xx），服务器 MUST NOT 试图对 CANCEL 请求发起挑战，因为这些请求无法被重新提交。一般而言，如果 CANCEL 请求来自发送被取消请求的同一跳（前提是存在某种传输层或网络层安全关联，如第 26.2.1 节所述），则服务器 SHOULD 接受该 CANCEL 请求。

当 UAC 收到一个挑战时，如果 UAC 设备尚不知道该 realm 的凭据，它 SHOULD 向用户呈现该挑战中 "realm" 参数的内容（该参数出现在 WWW-Authenticate 头字段或 Proxy-Authenticate 头字段中）。为其 realm 预先配置了凭据的服务提供者应当意识到：在预先配置的设备上被挑战时，用户将没有机会提供自己的、针对该 realm 的凭据。

最后，请注意，即使 UAC 能够找到与正确 realm 关联的凭据，这些凭据也可能已不再有效，或者发起挑战的服务器因任何原因不会接受这些凭据（特别是当提交的是无口令的 "anonymous" 时）。在此情形下，服务器可以重复其挑战，或者以 403 Forbidden 响应。UAC MUST NOT 用刚刚被拒绝的凭据重新尝试请求（但如果 nonce 已过期失效，则可以重试该请求）。

<a id="sec-22.2"></a>

### 22.2 用户到用户认证

当 UAS 收到来自 UAC 的请求时，UAS MAY 在处理该请求之前对发起方进行认证。如果请求中未提供任何凭据（在 Authorization 头字段中），则 UAS 可以通过以 401（Unauthorized）状态码拒绝该请求来要求发起方提供凭据。

WWW-Authenticate 响应头字段 MUST 被包含在 401（Unauthorized）响应消息中。该字段值由至少一个挑战组成，表明适用于该 realm 的认证方案和参数。

401 挑战中 WWW-Authenticate 头字段的一个示例如下：

```abnf
WWW-Authenticate: Digest
        realm="biloxi.com",
        qop="auth,auth-int",
        nonce="dcd98b7102dd2f0e8b11d0f600bfb0c093",
        opaque="5ccc069c403ebaf9f0171e9517f40e41"
```

当发起方 UAC 收到 401（Unauthorized）时，如果它有能力，SHOULD 用正确的凭据重新发起该请求。在继续之前，UAC 可能需要来自发起方用户的输入。一旦提供了认证凭据（无论是用户直接提供，还是在内部密钥环中找到），UA SHOULD 针对给定的 To 头字段值和 "realm" 缓存这些凭据，并尝试在对该目的地的下一个请求中复用这些值。UA MAY 以它希望的任何方式缓存凭据。

如果找不到某个 realm 的凭据，UAC MAY 尝试以用户名 "anonymous" 且无口令（口令为 ""）重试该请求。

一旦找到了凭据，任何希望向 UAS 或注册服务器认证自身的 UA——通常但并非必然是在收到 401（Unauthorized）响应之后——MAY 通过在请求中包含一个 Authorization 头字段来实现。Authorization 字段值由凭据组成，其中含有该 UA 针对所请求资源 realm 的认证信息，以及支持认证和重放保护所需的参数。

Authorization 头字段的一个示例如下：

```abnf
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

当 UAC 在收到 401（Unauthorized）或 407（Proxy Authentication Required）响应后携带其凭据重新提交请求时，它 MUST 像通常在发送更新请求时那样递增 CSeq 头字段值。

<a id="upd-RFC8760-2-3-2-4"></a>

> **【更新块 RFC8760-2.3/2.4】**
>
> - **依据**：RFC 8760 §2.3-§2.5
> - **对象**：RFC 3261 §22.2 用户到用户认证
> - **类型**：补充 (多挑战与算法选择)
> - **说明**：UAS 可按偏好给出多个(同 realm)不同算法的挑战；UAC 选最靠前的受支持项；分叉代理聚合时保持顺序。
>
> ---
>
> **[UAS 行为 (RFC 8760 §2.3)]**
> - UAS MAY 在 401/407 中携带多个 WWW-Authenticate/Proxy-Authenticate 头字段，以提供最合适的可用算法。
> - 若用多个头字段挑战同一 realm，每个头字段 MUST 使用不同的摘要算法；UAS 须按其偏好顺序排列 (最偏好者在最上)；UAS 不能假定 UAC 一定使用最上面的算法。
>
> **[UAC 行为 (§2.4)]**
> - 收到同一 realm 的多个挑战时，UAC SHOULD 使用其支持的最上面的头字段(除非本地策略另有规定)；MUST 忽略任何不理解的挑战。
> - 收到含不同 realm 的多个 WWW-Authenticate 的 401 时，SHOULD 按最上面头字段之 realm 的凭据重试 (除非本地策略另有规定)。
> - 若无法响应任何挑战，SHOULD 放弃该请求 (除非本地策略另有规定)。
>
> **[分叉 (§2.5)]**
> - 分叉代理须把各分支返回的所有 WWW-Authenticate/Proxy-Authenticate 值聚合到给 UAC 的单一响应中；对来自同一上游代理的多个头字段 MUST 保持其顺序。

<a id="upd-RFC8898-2-1-1"></a>

> **【更新块 RFC8898-2.1.1】**
>
> - **依据**：RFC 8898 §2.1.1
> - **对象**：RFC 3261 §22.2 / §22.3 (多认证方案)
> - **类型**：补充 (同一 realm 多种认证方案)
> - **说明**：收到同一 realm 的多种 scheme 挑战时，UAC 按本地策略选择一个支持的方案提供凭据。
>
> ---
>
> [补充] RFC 8898 在 §22 的认证框架上新增 "Bearer" 认证方案 (基于 OAuth 2.0 / OpenID Connect)，并更新 UAC 对多挑战的响应：
>
> ```text
> If the UAC receives a 401/407 response with multiple WWW-Authenticate/
> Proxy-Authenticate header fields, providing challenges using different
> authentication schemes for the same realm, the UAC provides credentials
> for one of the schemes that it supports, based on local policy.
> ```
>
> [注] RFC 8760 处理的是“同一 realm、同一 Digest 方案、不同算法”的多挑战；RFC 8898 处理“同一 realm、不同认证方案”的多挑战。详细的跨方案选择流程当时尚未标准化，由本地策略决定。

<a id="sec-22.3"></a>

### 22.3 代理到用户认证

类似地，当 UAC 向代理服务器发送请求时，代理服务器 MAY 在处理该请求之前对发起方进行认证。如果请求中未提供任何凭据（在 Proxy-Authorization 头字段中），则代理可以通过以 407（Proxy Authentication Required）状态码拒绝该请求来要求发起方提供凭据。代理 MUST 在 407（Proxy Authentication Required）消息中填充一个适用于该代理的、针对所请求资源的 Proxy-Authenticate 头字段值。

Proxy-Authenticate 和 Proxy-Authorization 的使用与 [17] 中所述并列一致，但有一处不同。代理 MUST NOT 向 Proxy-Authorization 头字段添加值。所有 407（Proxy Authentication Required）响应 MUST 按照针对任何其他响应的过程向上游转发往 UAC。应由 UAC 负责添加 Proxy-Authorization 头字段值，其中含有针对要求认证的该代理 realm 的凭据。

如果代理要添加 Proxy-Authorization 头字段值并重新提交请求，它就需要在新请求中递增 CSeq。然而，这会导致提交原始请求的 UAC 丢弃来自 UAS 的响应，因为 CSeq 值不同。

当发起方 UAC 收到 407（Proxy Authentication Required）时，如果它有能力，SHOULD 用正确的凭据重新发起该请求。它应遵循上文给出的、用于响应 401 时显示 "realm" 参数的相同过程。

如果找不到某个 realm 的凭据，UAC MAY 尝试以用户名 "anonymous" 且无口令（口令为 ""）重试该请求。

UAC SHOULD 也缓存在重新发起的请求中使用的凭据。

以下规则是为缓存代理凭据所推荐（RECOMMENDED）的：

如果 UA 在针对具有某个特定 Call-ID 的请求的 401/407 响应中收到某个 Proxy-Authenticate 头字段值，它应在所有含有同一 Call-ID 的后续请求中纳入该 realm 的凭据。这些凭据 MUST NOT 跨对话缓存；不过，如果 UA 被配置了其本地出站代理（若存在）的 realm，则该 UA MAY 跨对话缓存该 realm 的凭据。请注意，这确实意味着对话中的后续请求可能含有 Route 头路径上任何代理都不需要的凭据。

任何希望向代理服务器认证自身的 UA——通常但并非必然是在收到 407（Proxy Authentication Required）响应之后——MAY 通过在请求中包含一个 Proxy-Authorization 头字段值来实现。Proxy-Authorization 请求头字段允许客户端向要求认证的代理表明自身（或其用户）身份。Proxy-Authorization 头字段值由凭据组成，其中含有该 UA 针对该代理和/或所请求资源 realm 的认证信息。

Proxy-Authorization 头字段值仅适用于其 realm 在 "realm" 参数中被标识的那个代理（该代理此前可能已使用 Proxy-Authenticate 字段要求认证）。当一条链上使用多个代理时，Proxy-Authorization 头字段值 MUST NOT 被任何其 realm 与该值中所指定的 "realm" 参数不匹配的代理所消费。

请注意，如果在 Proxy-Authorization 头字段中使用不支持 realm 的认证方案，则代理服务器 MUST 尝试解析所有 Proxy-Authorization 头字段值，以判定它们中是否有代理服务器认为有效的凭据。由于这在大型网络中可能非常耗时，代理服务器 SHOULD 在 Proxy-Authorization 头字段中使用支持 realm 的认证方案。

如果请求被分叉（如第 16.7 节所述），各种代理服务器和/或 UA 可能希望对 UAC 发起挑战。在此情形下，执行分叉的代理服务器负责把这些挑战聚合为单个响应。在针对被分叉请求的响应中收到的每个 WWW-Authenticate 和 Proxy-Authenticate 值，MUST 被放入由分叉代理发给 UA 的单个响应中；这些头字段值的顺序不具有意义。

当代理服务器响应某个请求而发起挑战时，在 UAC 用有效凭据重试该请求之前，它不会代理该请求。执行分叉的代理可能同时把请求转发给多个要求认证的代理服务器，而其中每一个在发起方 UAC 在其各自的 realm 中认证自身之前也不会转发该请求。如果 UAC 不为每个挑战提供凭据，则发起挑战的那些代理服务器不会把请求转发到目的用户可能所在的 UA，因此分叉的优点在很大程度上就丧失了。

当针对含有多个挑战的 401（Unauthorized）或 407（Proxy Authentication Required）重新提交请求时，UAC MAY 为每个 WWW-Authenticate 值包含一个 Authorization 值，并为每个 Proxy-Authenticate 值包含一个 Proxy-Authorization 值（针对其希望提供凭据的那些）。如上所述，请求中的多个凭据 SHOULD 通过 "realm" 参数加以区分。

与同一 realm 关联的多个挑战有可能出现在同一个 401（Unauthorized）或 407（Proxy Authentication Required）中。例如，当同一管理域内使用共共同 realm 的多个代理被一个分叉请求所到达时，就可能出现这种情况。因此，当 UAC 重试请求时，MAY 在 Authorization 或 Proxy-Authorization 头字段中提供多个具有相同 "realm" 参数值的凭据。同一 realm SHOULD 使用相同的凭据。

<a id="sec-22.4"></a>

### 22.4 Digest 认证方案

本节描述把 HTTP Digest 认证方案应用于 SIP 所需的修改与澄清。SIP 中该方案的用法与 HTTP [17] 中的用法几乎完全相同。

由于 RFC 2543 基于 RFC 2069 [39] 所定义的 HTTP Digest，支持 RFC 2617 的 SIP 服务器 MUST 确保它们与 RFC 2069 向后兼容。这种向后兼容的过程在 RFC 2617 中规定。但请注意，SIP 服务器 MUST NOT 接受或请求 Basic 认证。

Digest 认证的规则遵循 [17] 中定义的规则，但把 "HTTP/1.1" 替换为 "SIP/2.0"，此外还有以下差异：

1. 挑战中所包含的 URI 具有以下 BNF：

```abnf
URI  =  SIP-URI / SIPS-URI
```

2. RFC 2617 中的 BNF 有一处错误，即 HTTP Digest 的 Authorization 头字段的 'uri' 参数……

```text
authentication is not enclosed in quotation marks.  (The
example in Section 3.5 of RFC 2617 is correct.)  For SIP, the
'uri' MUST be enclosed in quotation marks.
```

3. digest-uri-value 的 BNF 为：

```abnf
digest-uri-value  =  Request-URI ; as defined in Section 25
```

4. 基于 Etag 选择 nonce 的示例过程对 SIP 不适用。

5. RFC 2617 [17] 中关于缓存操作的文字不适用于 SIP。

6. RFC 2617 [17] 要求服务器检查请求行中的 URI 与 Authorization 头字段中所含的 URI 指向同一资源。在 SIP 上下文中，由于某个代理处的转发，这两个 URI 可能指代不同的用户。因此，在 SIP 中，服务器 MAY 检查 Authorization 头字段值中的 Request-URI 是否对应于该服务器愿意接受转发请求或直接请求的某个用户，但这两个字段不等价并不必然是失败。

7. 作为对 Digest 认证方案中消息完整性保证的 A2 值计算的澄清，实现者应当假定：当实体主体为空（即 SIP 消息没有消息体）时，实体主体的哈希解析为空字符串的 MD5 哈希，即：

```text
   H(entity-body) = MD5("") =
"d41d8cd98f00b204e9800998ecf8427e"
```

8. RFC 2617 指出，如果没有发送 qop 指令，则 MUST NOT 在 Authorization（以及扩展地，Proxy-Authorization）头字段中发送 cnonce 值。因此，任何依赖 cnonce 的算法（包括 "MD5-Sess"）都要求发送 qop 指令。在 RFC 2617 中，"qop" 参数的使用是可选的，目的是与 RFC 2069 向后兼容；由于 RFC 2543 基于 RFC 2069，"qop" 参数对于客户端和服务器来说不幸地必须保持为可选接收。然而，服务器 MUST 始终在 WWW-Authenticate 和 Proxy-Authenticate 头字段值中发送 "qop" 参数。如果客户端在挑战头字段中收到 "qop" 参数，则它 MUST 在任何由此产生的授权头字段中发送 "qop" 参数。

RFC 2543 不允许使用 Authentication-Info 头字段（它实际上使用 RFC 2069）。然而，我们现在允许使用该头字段，因为它提供对消息体的完整性检查并提供相互认证。RFC 2617 [17] 定义了使用请求中的 qop 属性实现向后兼容的机制。服务器 MUST 使用这些机制来判定客户端是否支持 RFC 2617 中未在 RFC 2069 中规定的新机制。

<a id="upd-RFC8760-2-6-2-7"></a>

> **【更新块 RFC8760-2.6/2.7】**
>
> - **依据**：RFC 8760 §2.1, §2.2, §2.6, §2.7
> - **对象**：RFC 3261 §22.4 Digest 认证方案
> - **类型**：修改 (参考文档、算法、条目与 ABNF)
> - **说明**：以 RFC 7616 取代 RFC 2617；支持 SHA-256/512-256 等注册算法；qop 必发；更新 ABNF。
>
> ---
>
> [总体] RFC 8760 更新 §22.4：
> - §22.4 引用的 Digest 规范由 RFC 2617 替换为 RFC 7616 (RFC 2617 已作废)。
> - 摘要算法不再限于 MD5：可使用 IANA "Hash Algorithms for HTTP Digest Authentication" 注册表中的任何算法；新增 SHA-256 与 SHA-512/256 (含 -sess 变体)。MD5 仅为向后兼容保留，其使用 NOT RECOMMENDED。
> - 摘要值表示：SHA-256 / SHA-512-256 的 digest 为 64 个十六进制字符(§2.2)。
>
> **[扩展后的 ABNF (§2.7)]**
>
> ```text
> request-digest = LDQUOT *LHEX RDQUOT
> ```
>
> ; 十六进制位数由所用算法的输出长度决定，最少 32；UAC 尚未收到挑战时; 允许空值 (空字符串)。
>
> ```text
> algorithm = "algorithm" EQUAL ( "MD5" / "MD5-sess" / "SHA-256" /
>              "SHA-256-sess" / "SHA-512-256" / "SHA-512-256-sess" / token )
> ```
>
> [§22.4 条目 1、7、8 的语义修改 (§2.6)] 1. 挑战中的 URI 为 Request-URI (不再是 SIP-URI / SIPS-URI 二选一)：
>
> ```text
> URI = Request-URI ; as defined in RFC 3261, Section 25
> ```
>
> 2. "uri" 参数仍 MUST 加引号；digest-uri-value = Request-URI。3. UAS MUST 检查 Authorization/Proxy-Authorization 中的 Request-URI 是否对应其愿意接受转发或直接请求的用户；两者不等价时 MAY 仍接受。4. A2 计算：消息体为空时 H(entity-body) = `<algorithm>`("")；如 SHA-256("") = e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855。5. qop：UAS MUST 在 WWW-Authenticate / Proxy-Authenticate 中发送 qop 参数；UAC MUST 在随后的 Authorization 中发送 qop；未携带时默认值为 "auth"；为兼容 RFC 3261 实现，接收方可容忍缺少 qop。6. Authentication-Info 头字段的使用继续被允许。

<a id="sec-23"></a>

## 23 S/MIME

SIP 消息携带 MIME 体，而 MIME 标准含有用于保护 MIME 内容以确保完整性和机密性的机制（包括 'multipart/signed' 和 'application/pkcs7-mime' MIME 类型，见 RFC 1847 [22]、RFC 2630 [23] 和 RFC 2633 [24]）。然而实现者应当注意，可能存在少见的网络中间体（不是典型的代理服务器），它们依赖查看或修改 SIP 消息的消息体（尤其是 SDP），而安全 MIME 可能使这类中间体无法工作。

这尤其适用于某些类型的防火墙。

RFC 2543 中所描述的用于加密 SIP 消息头字段和消息体的 PGP 机制已被废弃。

<a id="sec-23.1"></a>

### 23.1 S/MIME 证书

用于为 S/MIME 目的标识终端用户的证书与服务器所用的证书在一个重要方面不同：这些证书不是断言持有者的身份对应于某个特定主机名，而是断言持有者由一个终端用户地址来标识。该地址由 SIP 或 SIPS URI 的 "userinfo"、"@" 和 "domainname" 部分连接而成（换言之，形如 "bob@biloxi.com" 的电子邮件地址），最常对应于用户的地址记录（address-of-record）。

这些证书还与用于签名或加密 SIP 消息体的密钥相关联。消息体用发送方的私钥签名（发送方可视情况在消息中包含其公钥），但消息体用预期接收方的公钥加密。显然，发送方必须事先知道接收方的公钥才能加密消息体。公钥可以存储在 UA 内的虚拟密钥环中。

每个支持 S/MIME 的用户代理 MUST 含有一个专门用于终端用户证书的密钥环。该密钥环应把地址记录与对应证书相互映射。随着时间推移，当用户用同一地址记录填充信令的发起 URI（From 头字段）时，SHOULD 使用同一证书。

任何依赖终端用户证书存在的机制都受到严重限制，因为当前几乎没有统一的权威机构为终端用户应用提供证书。不过，用户 SHOULD 从已知的公共证书颁发机构获取证书。作为替代，用户可以 MAY 创建自签名证书。自签名证书的影响在第 26.4.2 节中进一步探讨。在所有 SIP 实体之间已存在先前信任关系的部署中，实现也可以使用预先配置的证书。

除了获取终端用户证书的问题之外，很少有知名的集中式目录用于分发终端用户证书。不过，证书持有者 SHOULD 视情况在公共目录中发布其证书。同样，UAC SHOULD 支持一种机制，用于导入（手动或自动）在与 SIP 请求的目标 URI 相对应的公共目录中发现的证书。

<a id="sec-23.2"></a>

### 23.2 S/MIME 密钥交换

SIP 本身也可以按以下方式用作分发公钥的手段。

每当 CMS SignedData 消息在 S/MIME 中用于 SIP 时，它 MUST 含有携带验证签名所需公钥的证书。

当 UAC 发送一个含有发起对话的 S/MIME 消息体的请求时，或者发送一个对话上下文之外的非 INVITE 请求时，UAC SHOULD 把该消息体构造为一个 S/MIME 'multipart/signed' CMS SignedData 体。如果期望的 CMS 服务是 EnvelopedData（且目标用户的公钥已知），则 UAC SHOULD 发送封装在 SignedData 消息之内的 EnvelopedData 消息。

<a id="upd-RFC8591-4-3-7-3"></a>

> **【更新块 RFC8591-4.3/7.3】**
>
> - **依据**：RFC 8591 §4.3, §7.3
> - **对象**：RFC 3261 §23.2 S/MIME 密钥交换
> - **类型**：修改/补充 (MESSAGE 场景)
> - **说明**：MESSAGE 中先签名后加密；延迟解密时可先回 2xx，密码错误证书时 SHOULD 回 493。
>
> ---
>
> [修改 §23.2 的“先加密后签名”建议 (§4.3)]原文: 发送签名且加密的数据时，UAC SHOULD 把 EnvelopedData 封装在 SignedData中 (即先加密再签名)。更新: 通过 SIP MESSAGE 发送签名且加密的用户内容时，发送方 UA MUST 先对消息签名，再加密 (即把 SignedData 封装在 AuthEnvelopedData 中)。为互操作，接收方 SHOULD 接受按任一顺序签名/加密的消息。
>
> **[补充 §7.3]**
> - 对不支持的媒体类型 (handling 参数为 required)，接收方 MUST 回 415 (RFC 8591 同时更新 RFC 3428 §11.3)。
> - §23.2 要求“收到用错证书加密的 S/MIME 体时 MUST 回 493 (Undecipherable) 并SHOULD 附上有效证书”。RFC 8591 修改为：UAS 在立即尝试解密并确认用错证书时SHOULD 回 493；若延迟解密 (如消息存储/存储转发场景)，MAY 先回 2xx。

当 UAS 收到含有一个带有证书的 S/MIME CMS 消息体的请求时，如果可能，UAS SHOULD 首先用任何可用的证书颁发机构根证书来验证该证书。UAS 还 SHOULD 确定该证书的主题（对于 S/MIME，SubjectAltName 将含有适当的身份标识），并把该值与请求的 From 头字段进行比较。如果该证书无法被验证（因为它是自签名的、或由未知权威机构签名），或者如果它可被验证但其主题不对应于该请求的 From 头字段，则 UAS MUST 通知其用户该证书的状态（包括证书的主题、其签名者以及任何密钥指纹信息），并在继续之前请求明确许可。如果该证书已被成功验证且该证书的主题对应于该 SIP 请求的 From 头字段，或者如果用户（在通知之后）明确授权使用该证书，则 UAS SHOULD 把该证书添加到本地密钥环，并以该证书持有者的地址记录作为索引。

当 UAS 发送一个含有回答对话中第一个请求的 S/MIME 消息体的响应时，或者发送一个对话上下文之外的非 INVITE 请求的响应时，UAS SHOULD 把该消息体构造为一个 S/MIME 'multipart/signed' CMS SignedData 体。如果期望的 CMS 服务是 EnvelopedData，则 UAS SHOULD 发送封装在 SignedData 消息之内的 EnvelopedData 消息。

当 UAC 收到含有一个带有证书的 S/MIME CMS 消息体的响应时，如果可能，UAC SHOULD 首先用任何适当的根证书验证该证书。UAC 还 SHOULD 确定该证书的主题并把该值与响应的 To 字段进行比较；尽管两者完全可能不同，而这并不必然是安全遭到破坏的迹象。如果该证书由于是自签名的、或由未知权威机构签名而无法被验证，则 UAC MUST 通知其用户该证书的状态（包括证书的主题、其签名者以及任何密钥指纹信息），并在继续之前请求明确许可。如果该证书已被成功验证，且该证书的主题对应于响应中的 To 头字段，或者如果用户（在通知之后）明确授权使用该证书，则 UAC SHOULD 把该证书添加到本地密钥环，并以该证书持有者的地址记录作为索引。如果 UAC 在之前任何事务中都未曾向 UAS 发送自己的证书，则它 SHOULD 在其下一个请求或响应中使用 CMS SignedData 体。

在今后，当 UA 收到含有与其实密钥环中某个值相对应的 From 头字段的请求或响应时，UA SHOULD 把这些消息中提供的证书与其密钥环中现有的证书进行比较。如果存在差异，UA MUST 通知其用户证书已发生变化（最好用表明这可能是安全遭到破坏的措辞），并在继续处理信令之前取得用户的许可。如果用户授权该证书，则 SHOULD 把它连同该地址记录的任何先前值一起添加到密钥环中。

不过请特别注意，当使用自签名证书或由不知名权威机构签名的证书时，该密钥交换机制并不保证密钥的安全交换——它容易受到诸多已知攻击的影响。不过，在作者看来，它所提供的安全性用谚语说是“聊胜于无”；事实上它与广泛使用的 SSH 应用相当。这些限制在第 26.4.2 节中更详细地探讨。

如果 UA 收到一个用接收方未知公钥加密的 S/MIME 消息体，它 MUST 以 493（Undecipherable）响应拒绝该请求。该响应 SHOULD 在带有 'certs-only' "smime-type" 参数的 MIME 体内含有针对响应方的一个有效证书（如果可能，对应于被拒绝请求的 To 头字段中所给出的任何地址记录）。

不带任何证书而发送的 493（Undecipherable）表明响应方不能或不愿使用 S/MIME 加密消息，尽管它们可能仍支持 S/MIME 签名。

请注意，收到含有非可选（Content-Disposition 头 "handling" 参数为 "required"）S/MIME 消息体的请求的用户代理，如果该 MIME 类型不被理解，MUST 以 415 Unsupported Media Type 响应拒绝该请求。当发送 S/MIME 而收到此类响应的用户代理 SHOULD 通知其用户远端设备不支持 S/MIME，并且如果适当，它可以随后在不再使用 S/MIME 的情况下重发该请求；不过，该 415 响应可能构成降级攻击。

如果用户代理在请求中发送了 S/MIME 消息体，但收到的响应含有未加密保护的消息体，则 UAC SHOULD 通知其用户该会话无法被保护。然而，如果支持 S/MIME 的用户代理收到带有未保护消息体的请求，它 SHOULD NOT 以受保护的消息体作答；但若它期望来自发送方的 S/MIME（例如因为发送方的 From 头字段值对应于其密钥链上的某个身份），则 UAS SHOULD 通知其用户该会话无法被保护。

上文中有若干情形要求在某项异常的证书管理事件发生时通知用户。用户可能会问在这种情况下应当怎么做。首先也是最重要的，证书的意外变化、或在本应安全时却缺乏安全保护，都是值得警惕的理由，但并不必然是正在遭受攻击的迹象。用户可以中止任何连接尝试，或拒绝其收到的连接请求；用电话术语说，他们可以挂断并回呼。用户可能希望寻求另一种方式联系对方，并确认其密钥确已合法变更。请注意，用户有时是被迫更换其证书的，例如当他们怀疑其私钥的机密性已受损时。当他们的私钥不再保密时，用户必须合法地生成新密钥，并与任何持有其旧密钥的用户重新建立信任。

最后，如果在一次对话过程中 UA 在某个 CMS SignedData 消息中收到的证书与对话期间先前交换的证书不对应，则 UA MUST 通知其用户这一变化，最好用表明这可能是安全遭到破坏的措辞。

<a id="sec-23.3"></a>

### 23.3 保护 MIME 体

SIP 关心的安全 MIME 体有两类：这些消息体的使用应遵循 S/MIME 规范 [24]，并有以下少量变化。

- "multipart/signed" MUST 只与 CMS 分离签名（detached signature）一起使用。

这允许与不遵循 S/MIME 的接收方保持向后兼容。

- S/MIME 体 SHOULD 含有一个 Content-Disposition 头字段，且 "handling" 参数的值 SHOULD 为 "required"。

- 如果 UAC 在其密钥环上没有与其希望发送请求的地址记录相关联的证书，它就无法发送加密的 "application/pkcs7-mime" MIME 消息。UAC MAY 发送诸如带有 CMS 分离签名的 OPTIONS 消息之类的初始请求，以索取远端的证书（该签名 SHOULD 是针对第 23.4 节所述类型的 "message/sip" 体的）。

请注意，未来关于 S/MIME 的标准化工作可能定义非证书基础的密钥。

- S/MIME 体的发送方 SHOULD 使用 "SMIMECapabilities" 属性（见 [24] 第 2.5.2 节）来表达其对进一步通信的能力与偏好。特别注意，发送方 MAY 使用 "preferSignedData" 能力来鼓励接收方以 CMS SignedData 消息响应（例如，在如上所述发送 OPTIONS 请求时）。

- S/MIME 实现 MUST 至少支持 SHA1 作为数字签名算法、3DES 作为加密算法。所有其他签名和加密算法 MAY 被支持。实现可以通过 "SMIMECapabilities" 属性协商对这些算法的支持。

<a id="upd-RFC3853-3"></a>

> **【更新块 RFC3853-3】**
>
> - **依据**：RFC 3853 §3
> - **对象**：RFC 3261 §23.3 第5个 bullet
> - **类型**：替换 (S/MIME 密码套件要求)
> - **说明**：强制算法由 SHA1/3DES 改为 RSA 签名+SHA1 摘要+AES 加密 (128 位必选)。
>
> ---
>
> **[替换 §23.3 第5个 bullet]**
>
> 原文:
>
> ```text
> o  S/MIME implementations MUST at a minimum support SHA1 as a digital
>    signature algorithm, and 3DES as an encryption algorithm.  All
>    other signature and encryption algorithms MAY be supported.
>    Implementations can negotiate support for these algorithms with
>    the "SMIMECapabilities" attribute.
> ```
>
> 更新为:
>
> ```text
> S/MIME implementations MUST at a minimum support RSA as a digital
> signature algorithm and SHA1 as a digest algorithm [5], and AES as an
> encryption algorithm (as specified in [4]).  For key transport, S/MIME
> implementations MUST support RSA key transport as specified in
> Section 4.2.1 of [5].  S/MIME implementations of AES MUST support
> 128-bit AES keys, and SHOULD support 192 and 256-bit keys.  Note that
> the S/MIME specification [8] mandates support for 3DES as an
> encryption algorithm, DH for key encryption and DSS as a signature
> algorithm.  In the SIP profile of S/MIME, support for 3DES, DH and
> DSS is RECOMMENDED but not required.  All other signature and
> encryption algorithms MAY be supported.  Implementations can
> negotiate support for algorithms with the "SMIMECapabilities"
> attribute.
> ```
>
> [补充] Since SIP is 8-bit clean, all implementations MUST use 8-bit binary Content-Transfer-Encoding for S/MIME in SIP.  Implementations MAY also be able to receive base-64 Content-Transfer-Encoding.

- SIP 消息中的每个 S/MIME 体 SHOULD 只用一个证书签名。如果 UA 收到含多个签名的消息，则最外层签名应被视为该消息体的单个证书。SHOULD NOT 使用并行签名。

以下是一个 SIP 消息内加密的 S/MIME SDP 消息体的示例：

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
```

```text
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

<a id="sec-23.4"></a>

### 23.4 使用 S/MIME 的 SIP 头部隐私与完整性：SIP 隧道化

作为为 SIP 头字段提供某种程度的端到端认证、完整性或机密性的手段，S/MIME 可以把整个 SIP 消息封装在类型为 "message/sip" 的 MIME 体之中，然后以与典型 SIP 消息体相同的方式对这些消息体应用 MIME 安全。这些被封装的 SIP 请求和响应不构成单独的对话或事务；它们是"外层"消息的副本，用于验证完整性或提供附加信息。

如果 UAS 收到含有隧道化 "message/sip" S/MIME 消息体的请求，它 SHOULD 在响应中包含一个具有相同 smime-type 的隧道化 "message/sip" 体。

任何传统的 MIME 体（如 SDP）SHOULD 被附加到"内层"消息上，以便它们也能受益于 S/MIME 安全。请注意，如果请求中还需要传输任何未受保护的 MIME 类型，"message/sip" 体可以作为 MIME "multipart/mixed" 体的一部分被发送。

<a id="sec-23.4.1"></a>

#### 23.4.1 SIP 头部的完整性与机密性属性

当使用 S/MIME 完整性或机密性机制时，"内层"消息中的值与"外层"消息中的值之间可能存在差异。本节给出针对本文档所述所有头字段处理此类差异的规则。

请注意，为宽松的时间戳目的，所有隧道化 "message/sip" 的 SIP 消息 SHOULD 在"内层"和"外层"头部中都含有一个 Date 头。

<a id="sec-23.4.1.1"></a>

##### 23.4.1.1 完整性

每当执行完整性检查时，应根据第 20 节所述 SIP 的比较规则，把被签名消息体中的头字段值与"外层"消息中的头字段值相匹配来确定该头字段的完整性。

可被代理服务器合法修改的头字段有：Request-URI、Via、Record-Route、Route、Max-Forwards 和 Proxy-Authorization。如果这些头字段在端到端上不完整，实现 SHOULD NOT 认为这是安全遭到破坏。对本文档中定义的其他任何头字段的更改均构成完整性违规；MUST 就此差异通知用户。

<a id="sec-23.4.1.2"></a>

##### 23.4.1.2 机密性

当消息被加密时，头字段可以被包含在加密体中，而不出现在"外层"消息中。

某些头字段必须始终具有明文版本，因为它们是请求和响应中的必需头字段——这些包括：

To、From、Call-ID、CSeq、Contact。尽管为 Call-ID、CSeq 或 Contact 提供加密替代项可能并无用处，但为"外层" To 或 From 中的信息提供替代项是被允许的。请注意，加密体中的值不用于标识事务或对话——它们仅供参考。如果加密体中的 From 头字段与"外层"消息中的值不同，则 SHOULD 把加密体内的值显示给用户，但 MUST NOT 在任何未来消息的"外层"头字段中使用它。

用户代理主要希望加密具有端到端语义的头字段，包括：Subject、Reply-To、Organization、Accept、Accept-Encoding、Accept-Language、Alert-Info、Error-Info、Authentication-Info、Expires、In-Reply-To、Require、Supported、Unsupported、Retry-After、User-Agent、Server 和 Warning。如果这些头字段中的任何一个存在于加密体中，则它们应被使用，而不是任何"外层"头字段，无论这是否涉及向用户显示头字段值或在 UA 中设置内部状态。然而，它们 SHOULD NOT 在任何未来消息的"外层"头部中被使用。

如果存在 Date 头字段，它在"内层"和"外层"头部中 MUST 始终相同。

由于 MIME 体被附加到"内层"消息上，实现通常会加密 MIME 特定的头字段，包括：MIME-Version、Content-Type、Content-Length、Content-Language、Content-Encoding 和 Content-Disposition。"外层"消息将具有针对 S/MIME 体的适当 MIME 头字段。这些头字段（以及它们所引导的任何 MIME 体）应被当作在 SIP 消息中收到的普通 MIME 头字段和消息体来处理。

加密以下头字段并无特别用处：Min-Expires、Timestamp、Authorization、Priority 和 WWW-Authenticate。这一类别还包括可被代理服务器更改的那些头字段（在上一节中描述）。如果这些头字段未包含在"外层"消息中，UA SHOULD 绝不在"内层"消息中包含它们。在加密体中收到这些头字段中任何一个的 UA SHOULD 忽略加密的值。

请注意，SIP 扩展可以定义额外的头字段；这些扩展的作者应描述此类头字段的完整性与机密性属性。如果某个 SIP UA 遇到具有完整性违规的未知头字段，它 MUST 忽略该头字段。

<a id="sec-23.4.2"></a>

#### 23.4.2 隧道化完整性与认证

在 S/MIME 体内隧道化 SIP 消息，可以为 SIP 头字段提供完整性，只要发送方希望保护的这些头字段被复制到一个用 CMS 分离签名签名的 "message/sip" MIME 体中。

只要该 "message/sip" 体至少含有基本的对话标识符（To、From、Call-ID、CSeq），签名的 MIME 体就可以提供有限的认证。至少，如果用于签名该消息体的证书对接收方是未知的且无法被验证，则该签名可用于确认对话中较晚的某个请求是由发起该对话的同一证书持有者所传输的。如果签名 MIME 体的接收方有更强的理由信任该证书（他们能够验证它、从受信任的仓库获取了它，或曾频繁使用它），则该签名可以被视为对该证书主体身份的更强断言。

为消除关于整个头字段的新增或缺失的可能混淆，发送方 SHOULD 在签名体中复制请求中的所有头字段。任何需要完整性保护的消息体 MUST 被附加到"内层"消息上。

如果带有签名消息体的消息中存在 Date 头，则接收方 SHOULD 在适用时把头字段值与其自身内部时钟进行比较。如果检测到显著的时间差异（约一小时或更多），则用户代理 SHOULD 提醒用户这一异常，并指出这是潜在的安全破坏。

如果消息的接收方检测到消息中的完整性违规，则如果该消息是请求，MAY 以 403（Forbidden）响应拒绝它，或者 MAY 终止任何现有对话。UA SHOULD 就此情形通知用户并请求关于如何继续的明确指导。

以下是隧道化 "message/sip" 体用法的一个示例：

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

--boundary42 Content-Type: message/sip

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

```abnf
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

ghyHhHUujhJhjH77n8HHGTrfvbnj756tbB9HG4VQpfyF467GhIGfHfYT6 4VQpfyF467GhIGfHfYT6jH77n8HHGghyHhHUujhJh756tbB9HGTrfvbnj n8HHGTrfvhJhjH776tbB9HG4VQbnj7567GhIGfHfYT6ghyHhHUujpfyF4 7GhIGfHfYT64VQbnj756

--boundary42-

<a id="sec-23.4.3"></a>

#### 23.4.3 隧道化加密

把 "message/sip" MIME 体加密在 CMS EnvelopedData 消息 S/MIME 体内也可能是有用的；但在实践中，大多数头字段对网络至少有一些用处。使用 S/MIME 加密的一般目的是保护 SDP 之类的消息体，而不是消息头。某些信息性头字段（如 Subject 或 Organization）或许值得端到端安全保护。未来 SIP 应用所定义的头也可能需要混淆。

加密头字段的另一个可能应用是选择性匿名。可以构造这样一个请求：其 From 头字段不含任何个人信息（例如 sip:anonymous@anonymizer.invalid）。然而，含有发起方真实地址记录的第二个 From 头字段可以被加密在 "message/sip" MIME 体内，因而只对对话的端点可见。

请注意，如果该机制用于匿名，则 From 头字段将不再能被消息接收方用作其证书密钥链的索引，以检索与发送方关联的适当 S/MIME 密钥。必须首先解密该消息，并且 MUST 使用"内层" From 头字段作为索引。

为提供端到端完整性，加密的 "message/sip" MIME 体 SHOULD 由发送方签名。这产生一个 "multipart/signed" MIME 体，其中含有一个加密体和一个签名，两者类型均为 "application/pkcs7-mime"。

在以下加密并签名的消息示例中，被星号（"\*"）框起的文本是加密的：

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

<a id="sec-24"></a>

## 24 示例

在以下示例中，为简洁起见，我们常常省略消息体以及相应的 Content-Length 和 Content-Type 头字段。

<a id="sec-24.1"></a>

### 24.1 注册

Bob 在启动时注册。消息流如图 9 所示。请注意，为简单起见，未显示注册通常所需的认证。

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

F1 REGISTER Bob -&gt; Registrar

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

该注册在两小时后过期。注册服务器以 200 OK 响应：

F2 200 OK Registrar -&gt; Bob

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

<a id="sec-24.2"></a>

### 24.2 会话建立

本示例含有第 4 节中示例会话建立的完整细节。消息流如图 1 所示。请注意，这些流程显示的是最小必需的头部字段集合——某些其他头字段（如 Allow 和 Supported）通常也会出现。

```text
F1 INVITE Alice -> atlanta.com proxy
```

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

```text
(Alice's SDP not shown)
```

```text
F2 100 Trying atlanta.com proxy -> Alice
```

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

```text
F3 INVITE atlanta.com proxy -> biloxi.com proxy
```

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

```text
(Alice's SDP not shown)
```

```text
F4 100 Trying biloxi.com proxy -> atlanta.com proxy
```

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

```text
F5 INVITE biloxi.com proxy -> Bob
```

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

```text
(Alice's SDP not shown)
```

```text
F6 180 Ringing Bob -> biloxi.com proxy
```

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

```text
F7 180 Ringing biloxi.com proxy -> atlanta.com proxy
```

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

```text
F8 180 Ringing atlanta.com proxy -> Alice
```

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

```text
F9 200 OK Bob -> biloxi.com proxy
```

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

```text
(Bob's SDP not shown)
```

```text
F10 200 OK biloxi.com proxy -> atlanta.com proxy
```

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

```text
(Bob's SDP not shown)
```

```text
F11 200 OK atlanta.com proxy -> Alice
```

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

```text
(Bob's SDP not shown)
```

```text
F12 ACK Alice -> Bob
```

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

Bob 先挂断。请注意，Bob 的 SIP 电话维护其自己的 CSeq 编号空间，在本示例中从 231 开始。由于是 Bob 发出请求，To 和 From 的 URI 及 tag 已互换。

```text
F13 BYE Bob -> Alice
```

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

```text
F14 200 OK Alice -> Bob
```

```text
SIP/2.0 200 OK
Via: SIP/2.0/UDP 192.0.2.4;branch=z9hG4bKnashds10
From: Bob <sip:bob@biloxi.com>;tag=a6c85cf
To: Alice <sip:alice@atlanta.com>;tag=1928301774
Call-ID: a84b4c76e66710
CSeq: 231 BYE
Content-Length: 0
```

SIP 呼叫流程文档 [40] 含有 SIP 消息的更多示例。

<a id="sec-25"></a>

## 25 SIP 协议的扩充 BNF

本文档中规定的所有机制都以散文和 RFC 2234 [10] 中定义的扩充巴科斯-瑙尔范式（BNF）两种方式描述。RFC 2234 第 6.1 节定义了一组核心规则，本规范使用了它们，故此处不再重复。实现者需要熟悉 RFC 2234 的记法与内容才能理解本规范。某些基本规则使用大写，如 SP、LWS、HTAB、CRLF、DIGIT、ALPHA 等。在定义中使用尖括号以澄清规则名的用法。

方括号的使用在语法上是冗余的。它作为语义提示，表明该特定参数的使用是可选的。

<a id="sec-25.1"></a>

### 25.1 基本规则

以下规则贯穿本规范用于描述基本的解析构造。US-ASCII 编码字符集由 ANSI X3.4-1986 定义。

```abnf
alphanum  =  ALPHA / DIGIT
```

若干规则取自 RFC 2396 [5]，但经过更新以使其符合 RFC 2234 [10]。这些包括：

```abnf
reserved    =  ";" / "/" / "?" / ":" / "@" / "&" / "=" / "+"
               / "$" / ","
unreserved  =  alphanum / mark
mark        =  "-" / "_" / "." / "!" / "~" / "*" / "'"
               / "(" / ")"
escaped     =  "%" HEXDIG HEXDIG
```

如果续行以空格或水平制表符开头，SIP 头字段值可以折叠为多行。所有线性空白（包括折叠）与 SP 具有相同语义。在解释字段值或把消息向下游转发之前，接收方 MAY 把任何线性空白替换为单个 SP。这意在使其行为与 RFC 2616 [8] 所述的 HTTP/1.1 完全一致。当线性空白是可选的时——一般在 token 与分隔符之间——使用 SWS 构造。

```abnf
LWS  =  [*WSP CRLF] 1*WSP ; linear whitespace
SWS  =  [LWS] ; sep whitespace
```

为把头名与值的其余部分分隔开，使用一个冒号；依据上述规则，冒号之前允许空白但不允许换行，冒号之后允许空白包括换行。HCOLON 定义了该构造。

```abnf
HCOLON  =  *( SP / HTAB ) ":" SWS
```

TEXT-UTF8 规则仅用于描述性的字段内容和值，这些内容不打算被消息解析器解释。\*TEXT-UTF8 的词中含有来自 UTF-8 字符集（RFC 2279 [7]）的字符。TEXT-UTF8-TRIM 规则用于非带引号字符串的描述性字段内容，其中前导和尾随 LWS 不具意义。在这一点上，SIP 与使用 ISO 8859-1 字符集的 HTTP 不同。

```abnf
TEXT-UTF8-TRIM  =  1*TEXT-UTF8char *(*LWS TEXT-UTF8char)
TEXT-UTF8char   =  %x21-7E / UTF8-NONASCII
UTF8-NONASCII   =  %xC0-DF 1UTF8-CONT
                /  %xE0-EF 2UTF8-CONT
                /  %xF0-F7 3UTF8-CONT
                /  %xF8-Fb 4UTF8-CONT
                /  %xFC-FD 5UTF8-CONT
UTF8-CONT       =  %x80-BF
```

在 TEXT-UTF8-TRIM 的定义中，CRLF 仅作为头字段延续的一部分被允许。预期在解释 TEXT-UTF8-TRIM 值之前，折叠 LWS 将被替换为单个 SP。

十六进制数字字符用于若干协议元素中。某些元素（认证）强制十六进制字母为小写。

```abnf
LHEX  =  DIGIT / %x61-66 ;lowercase a-f
```

许多 SIP 头字段值由以 LWS 或特殊字符分隔的 word 组成。除非另有说明，token 不区分大小写。这些特殊字符若要在参数值内使用，MUST 位于带引号的字符串中。Call-ID 中使用了 word 构造，以便允许使用大多数分隔符。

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

当使用 token 或在元素之间使用分隔符时，这些字符之前或之后通常允许空白：

```abnf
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

在某些 SIP 头字段中，可以通过用圆括号把注释文本括起来而包含注释。注释只允许出现在把 "comment" 作为其字段值定义一部分的字段中。在所有其他字段中，圆括号被视为字段值的一部分。

```abnf
comment  =  LPAREN *(ctext / quoted-pair / comment) RPAREN
ctext    =  %x21-27 / %x2A-5B / %x5D-7E / UTF8-NONASCII
            / LWS
```

ctext 包括除左、右圆括号和反斜杠之外的所有字符。若用双引号括起，一串文本就被解析为单个 word。在带引号的字符串中，引号（"）和反斜杠（\\）需要被转义。

```abnf
quoted-string  =  SWS DQUOTE *(qdtext / quoted-pair ) DQUOTE
qdtext         =  LWS / %x21 / %x23-5B / %x5D-7E
                  / UTF8-NONASCII
```

反斜杠字符（"\\"）MAY 仅作为单字符引用机制在 quoted-string 和 comment 构造内使用。与 HTTP/1.1 不同，字符 CR 和 LF 不能用该机制转义，以避免与行折叠和头部分隔相冲突。

```abnf
quoted-pair  =  "\" (%x00-09 / %x0B-0C
                / %x0E-7F)
```

```abnf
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

```abnf
IPv4address    =  1*3DIGIT "." 1*3DIGIT "." 1*3DIGIT "." 1*3DIGIT
IPv6reference  =  "[" IPv6address "]"
IPv6address    =  hexpart [ ":" IPv4address ]
hexpart        =  hexseq / hexseq "::" [ hexseq ] / "::" [ hexseq ]
hexseq         =  hex4 *( ":" hex4)
hex4           =  1*4HEXDIG
```

<a id="upd-RFC5954-4-1"></a>

> **【更新块 RFC5954-4.1】**
>
> - **依据**：RFC 5954 §4.1
> - **对象**：RFC 3261 §25 ABNF (IPv4address / IPv6address)
> - **类型**：替换 (IPv6 ABNF 引用 RFC 3986)
> - **说明**：RFC 3261 的 IPv6address/IPv4address 规则有歧义，改用 RFC 3986 规则；hexpart/hexseq/hex4 作废。
>
> ---
>
> **[替换 §25 中以下规则]**
>
> RFC 3261 原规则 (不得再使用):
>
> ```text
> IPv4address    =  1*3DIGIT "." 1*3DIGIT "." 1*3DIGIT "." 1*3DIGIT
> IPv6reference  =  "[" IPv6address "]"
> IPv6address    =  hexpart [ ":" IPv4address ]
> hexpart        =  hexseq / hexseq "::" [ hexseq ] / "::" [ hexseq ]
> hexseq         =  hex4 *( ":" hex4)
> hex4           =  1*4HEXDIG
> ```
>
> 改用 RFC 3986 (Appendix A) 的规则:
>
> ```text
> IPv6address   =                             6( h16 ":" ) ls32
>               /                       "::" 5( h16 ":" ) ls32
>               / [               h16 ] "::" 4( h16 ":" ) ls32
>               / [ *1( h16 ":" ) h16 ] "::" 3( h16 ":" ) ls32
>               / [ *2( h16 ":" ) h16 ] "::" 2( h16 ":" ) ls32
>               / [ *3( h16 ":" ) h16 ] "::"    h16 ":"   ls32
>               / [ *4( h16 ":" ) h16 ] "::"              ls32
>               / [ *5( h16 ":" ) h16 ] "::"              h16
>               / [ *6( h16 ":" ) h16 ] "::"
> h16           = 1*4HEXDIG
> ls32          = ( h16 ":" h16 ) / IPv4address
> IPv4address   = dec-octet "." dec-octet "." dec-octet "." dec-octet
> dec-octet     = DIGIT                 ; 0-9
>               / %x31-39 DIGIT         ; 10-99
>               / "1" 2DIGIT            ; 100-199
>               / "2" %x30-34 DIGIT     ; 200-249
>               / "25" %x30-35          ; 250-255
> ```
>
> [要求] §25 中的 `<IPv6address>` 与 `<IPv4address>` 规则 MUST NOT 再使用，改用 RFC 3986 的同名规则；`<hexpart>`、`<hexseq>`、`<hex4>` 已作废 MUST NOT 使用。副作用：形如 sip:bob@444.555.666.777 的语法有效但语义无效的 URI 不再合法。

```abnf
port           =  1*DIGIT
```

telephone-subscriber 的 BNF 可在 RFC 2806 [9] 中找到。但请注意，其中允许的、但 SIP URI 的 user 部分不允许的任何字符，MUST 被转义。

```abnf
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

```abnf
headers         =  "?" header *( "&" header )
header          =  hname "=" hvalue
hname           =  1*( hnv-unreserved / unreserved / escaped )
hvalue          =  *( hnv-unreserved / unreserved / escaped )
hnv-unreserved  =  "[" / "]" / "/" / "?" / ":" / "+" / "$"
```

```abnf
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

```abnf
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

```abnf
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

```abnf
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

```abnf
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

```abnf
Accept-Encoding  =  "Accept-Encoding" HCOLON
                     [ encoding *(COMMA encoding) ]
encoding         =  codings *(SEMI accept-param)
codings          =  content-coding / "*"
content-coding   =  token
```

```abnf
Accept-Language  =  "Accept-Language" HCOLON
                     [ language *(COMMA language) ]
language         =  language-range *(SEMI accept-param)
language-range   =  ( ( 1*8ALPHA *( "-" 1*8ALPHA ) ) / "*" )
```

```abnf
Alert-Info   =  "Alert-Info" HCOLON alert-param *(COMMA alert-param)
alert-param  =  LAQUOT absoluteURI RAQUOT *( SEMI generic-param )
```

```abnf
Allow  =  "Allow" HCOLON [Method *(COMMA Method)]
```

```abnf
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

```abnf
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

```abnf
Authentication-Info  =  "Authentication-Info" HCOLON ainfo
                        *(COMMA ainfo)
ainfo                =  nextnonce / message-qop
                         / response-auth / cnonce
                         / nonce-count
nextnonce            =  "nextnonce" EQUAL nonce-value
response-auth        =  "rspauth" EQUAL response-digest
response-digest      =  LDQUOT *LHEX RDQUOT
```

```abnf
Call-ID  =  ( "Call-ID" / "i" ) HCOLON callid
callid   =  word [ "@" word ]
```

```abnf
Call-Info   =  "Call-Info" HCOLON info *(COMMA info)
info        =  LAQUOT absoluteURI RAQUOT *( SEMI info-param)
info-param  =  ( "purpose" EQUAL ( "icon" / "info"
               / "card" / token ) ) / generic-param
```

```abnf
Contact        =  ("Contact" / "m" ) HCOLON
                  ( STAR / (contact-param *(COMMA contact-param)))
contact-param  =  (name-addr / addr-spec) *(SEMI contact-params)
name-addr      =  [ display-name ] LAQUOT addr-spec RAQUOT
addr-spec      =  SIP-URI / SIPS-URI / absoluteURI
display-name   =  *(token LWS)/ quoted-string
```

```abnf
contact-params     =  c-p-q / c-p-expires
                      / contact-extension
c-p-q              =  "q" EQUAL qvalue
c-p-expires        =  "expires" EQUAL delta-seconds
contact-extension  =  generic-param
delta-seconds      =  1*DIGIT
```

```abnf
Content-Disposition   =  "Content-Disposition" HCOLON
                         disp-type *( SEMI disp-param )
disp-type             =  "render" / "session" / "icon" / "alert"
                         / disp-extension-token
```

```abnf
disp-param            =  handling-param / generic-param
handling-param        =  "handling" EQUAL
                         ( "optional" / "required"
                         / other-handling )
other-handling        =  token
disp-extension-token  =  token
```

```abnf
Content-Encoding  =  ( "Content-Encoding" / "e" ) HCOLON
                     content-coding *(COMMA content-coding)
```

```abnf
Content-Language  =  "Content-Language" HCOLON
                     language-tag *(COMMA language-tag)
language-tag      =  primary-tag *( "-" subtag )
primary-tag       =  1*8ALPHA
subtag            =  1*8ALPHA
```

```abnf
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

```abnf
CSeq  =  "CSeq" HCOLON 1*DIGIT LWS Method
```

```abnf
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

```abnf
Error-Info  =  "Error-Info" HCOLON error-uri *(COMMA error-uri)
```

```abnf
error-uri   =  LAQUOT absoluteURI RAQUOT *( SEMI generic-param )
```

```abnf
Expires     =  "Expires" HCOLON delta-seconds
From        =  ( "From" / "f" ) HCOLON from-spec
from-spec   =  ( name-addr / addr-spec )
               *( SEMI from-param )
from-param  =  tag-param / generic-param
tag-param   =  "tag" EQUAL token
```

```abnf
In-Reply-To  =  "In-Reply-To" HCOLON callid *(COMMA callid)
```

```abnf
Max-Forwards  =  "Max-Forwards" HCOLON 1*DIGIT
```

```abnf
MIME-Version  =  "MIME-Version" HCOLON 1*DIGIT "." 1*DIGIT
```

```abnf
Min-Expires  =  "Min-Expires" HCOLON delta-seconds
```

```abnf
Organization  =  "Organization" HCOLON [TEXT-UTF8-TRIM]
```

```abnf
Priority        =  "Priority" HCOLON priority-value
priority-value  =  "emergency" / "urgent" / "normal"
                   / "non-urgent" / other-priority
other-priority  =  token
```

```abnf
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

```abnf
Proxy-Authorization  =  "Proxy-Authorization" HCOLON credentials
```

```abnf
Proxy-Require  =  "Proxy-Require" HCOLON option-tag
                  *(COMMA option-tag)
option-tag     =  token
```

```abnf
Record-Route  =  "Record-Route" HCOLON rec-route *(COMMA rec-route)
rec-route     =  name-addr *( SEMI rr-param )
rr-param      =  generic-param
```

```abnf
Reply-To      =  "Reply-To" HCOLON rplyto-spec
rplyto-spec   =  ( name-addr / addr-spec )
                 *( SEMI rplyto-param )
rplyto-param  =  generic-param
Require       =  "Require" HCOLON option-tag *(COMMA option-tag)
```

```abnf
Retry-After  =  "Retry-After" HCOLON delta-seconds
                [ comment ] *( SEMI retry-param )
```

```abnf
retry-param  =  ("duration" EQUAL delta-seconds)
                / generic-param
```

```abnf
Route        =  "Route" HCOLON route-param *(COMMA route-param)
route-param  =  name-addr *( SEMI rr-param )
```

```abnf
Server           =  "Server" HCOLON server-val *(LWS server-val)
server-val       =  product / comment
product          =  token [SLASH product-version]
product-version  =  token
```

```abnf
Subject  =  ( "Subject" / "s" ) HCOLON [TEXT-UTF8-TRIM]
```

```abnf
Supported  =  ( "Supported" / "k" ) HCOLON
              [option-tag *(COMMA option-tag)]
```

```abnf
Timestamp  =  "Timestamp" HCOLON 1*(DIGIT)
               [ "." *(DIGIT) ] [ LWS delay ]
delay      =  *(DIGIT) [ "." *(DIGIT) ]
```

```abnf
To        =  ( "To" / "t" ) HCOLON ( name-addr
             / addr-spec ) *( SEMI to-param )
to-param  =  tag-param / generic-param
```

```abnf
Unsupported  =  "Unsupported" HCOLON option-tag *(COMMA option-tag)
User-Agent  =  "User-Agent" HCOLON server-val *(LWS server-val)
```

```abnf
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

```abnf
Warning        =  "Warning" HCOLON warning-value *(COMMA warning-value)
warning-value  =  warn-code SP warn-agent SP warn-text
warn-code      =  3DIGIT
warn-agent     =  hostport / pseudonym
                  ;  the name or pseudonym of the server adding
                  ;  the Warning header, for use in debugging
warn-text      =  quoted-string
pseudonym      =  token
```

```abnf
WWW-Authenticate  =  "WWW-Authenticate" HCOLON challenge
```

```abnf
extension-header  =  header-name HCOLON header-value
header-name       =  token
header-value      =  *(TEXT-UTF8char / UTF8-CONT / LWS)
message-body  =  *OCTET
```

```text
26 Security Considerations: Threat Model and Security Usage
   Recommendations
```

SIP 不是一种容易保护安全的协议。它对中间体的使用、其多方面的信任关系、其预期在完全互不信任的网元之间使用、以及其用户到用户的运行方式，都使安全问题远非简单。需要的是今天即可部署、无需广泛协调、适用于多种环境和用法中的安全方案。为满足这些多样的需求，将需要若干种适用于 SIP 不同方面和用法的不同机制。

请注意，SIP 信令自身的安全性与配合 SIP 使用的协议（如 RTP）的安全性无关，也与 SIP 可能携带的任何特定消息体的安全含义无关（尽管 MIME 安全在保护 SIP 安全方面起着实质作用）。与某个会话关联的任何媒体都可以独立于任何关联的 SIP 信令而被端到端加密。媒体加密不在本文档范围之内。

接下来的讨论首先考察一组经典威胁模型，它们大体上指明了 SIP 的安全需求。然后详细说明应对这些威胁所需的一组安全服务，接着解释可用于提供这些服务的若干安全机制。随后列举对 SIP 实现者的要求，以及在哪些示例性部署中这些安全机制可用于提高 SIP 的安全性。最后以若干关于隐私的说明结束本节。

<a id="sec-26.1"></a>

### 26.1 攻击与威胁模型

本节详述一些在大多数 SIP 部署中都常见的威胁。选择这些威胁，是为了具体说明 SIP 所需的各种安全服务。

以下示例绝非针对 SIP 的威胁的穷尽列举；相反，它们是“经典”威胁，用以说明对某些特定安全服务的需求，这些服务有可能预防整类威胁。

这些攻击假定存在这样一种环境：攻击者能够读取网络上的任何数据包——预期 SIP 将经常在公共 Internet 上使用。网络上的攻击者可能（例如在某个已被攻破的中间体处）修改数据包。攻击者可能希望窃取服务、窃听通信或破坏会话。

<a id="sec-26.1.1"></a>

#### 26.1.1 注册劫持

SIP 注册机制允许用户代理向注册服务器表明自身是某个用户（由地址记录指定）所在位置的设备。注册服务器评估 REGISTER 消息 From 头字段中所声称的身份，以判定该请求是否可以修改与 To 头字段中地址记录相关联的联系地址。虽然这两个字段常常相同，但在许多合法部署中，第三方可以代表用户注册联系地址。

然而，SIP 请求的 From 头字段可以被 UA 的所有者任意修改，这就为恶意注册打开了大门。攻击者若成功冒充有权更改与某地址记录关联的联系地址的一方，就可能例如取消该 URI 的所有现有联系地址的注册，然后把其自己的设备注册为适当的联系地址，从而把所有针对该用户的请求引导到攻击者的设备上。

该威胁属于一类威胁，它们依赖于请求发起方缺乏密码学保证。任何代表有价值服务的 SIP UAS（例如把 SIP 请求与传统电话呼叫互通的网关）都可能希望通过认证其收到的请求来控制对其资源的访问。即使是终端用户 UA（例如 SIP 电话）也有兴趣确定请求发起方的身份。

该威胁表明需要能够使 SIP 实体对请求发起方进行认证的安全服务。

<a id="sec-26.1.2"></a>

#### 26.1.2 冒充服务器

请求所发往的域一般在 Request-URI 中指定。UA 通常直接联系该域中的服务器以交付请求。然而，始终存在攻击者冒充远端服务器、从而由其他方截获 UA 请求的可能性。

例如，考虑这样一个情形：某个域 chicago.com 上的重定向服务器冒充另一个域 biloxi.com 上的重定向服务器。用户代理向 biloxi.com 发送请求，但 chicago.com 上的重定向服务器以一个伪造的响应作答，该响应带有适合作为来自 biloxi.com 的响应的 SIP 头字段。重定向响应中伪造的联系地址可能把发起方 UA 引导到不适当或不安全的资源，或者仅仅使针对 biloxi.com 的请求无法成功。

这类威胁包含的情形极多，其中许多是关键的。作为注册劫持威胁的反面，考虑这样一个情形：发往 biloxi.com 的注册被 chicago.com 截获，后者以伪造的 301（Moved Permanently）响应回复该被截获的注册。该响应可能看起来来自 biloxi.com，却把 chicago.com 指定为适当的注册服务器。此后发起方 UA 的所有 REGISTER 请求都将发往 chicago.com。

防范该威胁需要一种手段，使 UA 能够认证它们向其发送请求的服务器。

<a id="sec-26.1.3"></a>

#### 26.1.3 篡改消息体

理所当然地，SIP UA 通过受信任的代理服务器路由请求。无论该信任如何建立（代理的认证在本节别处讨论），UA 都可能信任某个代理服务器去路由请求，但不信任它去查看或可能修改该请求中所含的消息体。

考虑一个使用 SIP 消息体来为媒体会话传达会话加密密钥的 UA。尽管它信任其所联系域上的代理服务器能够正确交付信令，但它可能不希望该域的管理员有能力解密任何后续的媒体会话。更糟的是，如果该代理服务器积极作恶，它就可以充当中间人，或者可能更改发起方 UA 所请求的安全特性，从而修改会话密钥。

这类威胁不仅适用于会话密钥，也适用于在 SIP 中端到端携带的几乎所有可想象的内容形式。这些可能包括应呈现给用户的 MIME 体、SDP，或封装的电话信号等。攻击者可能试图修改 SDP 体，例如为了把 RTP 媒体流指向一个窃听设备，以便窃听后续的语音通信。

还请注意，SIP 中有些头字段具有端到端意义，例如 Subject。UA 可能希望保护这些头字段以及消息体（例如，恶意中间体更改 Subject 头字段可能使某个重要请求看起来像是垃圾邮件）。然而，由于许多头字段在请求被路由时会被代理服务器合法地检查或修改，因此并非所有头字段都应被端到端保护。

出于这些原因，UA 可能希望端到端地保护 SIP 消息体，并在某些有限情形下保护头字段。消息体所需的安全服务包括机密性、完整性和认证。这些端到端服务应独立于用于保护与代理服务器之类中间体交互的手段。

<a id="sec-26.1.4"></a>

#### 26.1.4 拆除会话

一旦通过初始消息建立了一个对话，就可以发送后续请求来修改对话和/或会话的状态。会话中的各主体能够确信此类请求不是由攻击者伪造的，这一点至关重要。

考虑这样一个情形：某个第三方攻击者捕获两个当事方共享的对话中的一些初始消息，以获知该会话的参数（To tag、From tag 等），然后向该会话中插入一个 BYE 请求。攻击者可以选择伪造该请求，使其看起来来自任一参与者。一旦该 BYE 被其目标收到，该会话就会被提前拆除。

类似的中期威胁还包括传输伪造的 re-INVITE，它们会更改会话（可能降低会话安全性，或作为窃听攻击的一部分重定向媒体流）。

对该威胁最有效的对策是对 BYE 的发送方进行认证。在此情形下，接收方只需知道该 BYE 来自与其建立相应对话的同一方（而不是确定发送方的绝对身份）。此外，如果攻击者因机密性而无法获知会话的参数，则无法伪造该 BYE。然而，某些中间体（如代理服务器）在会话建立时需要检查这些参数。

<a id="sec-26.1.5"></a>

#### 26.1.5 拒绝服务与放大

拒绝服务攻击着眼于使某个特定网元不可用，通常是通过把过量的网络流量导向其接口。分布式拒绝服务攻击允许一个网络用户使多个网络主机向目标主机泛洪大量网络流量。

在许多体系结构中，SIP 代理服务器面向公共 Internet，以接受来自世界各地 IP 端点的请求。SIP 制造了许多潜在的分布式拒绝服务攻击机会，必须由 SIP 系统的实现者和运营者识别并加以应对。

攻击者可以构造含有伪造源 IP 地址的虚假请求，以及相应的 Via 头字段，把某个目标主机标识为请求的发起方，然后把这个请求发送给大量 SIP 网元，从而利用无辜的 SIP UA 或代理产生针对该目标的拒绝服务流量。

类似地，攻击者可能在请求中使用标识目标主机的伪造 Route 头字段值，然后把此类消息发送给分叉代理，这些代理会放大并发往该目标的消息。

当攻击者确信由该请求发起的 SIP 对话将导致大量反方向发起的事务时，Record-Route 也可以被用于类似的目的。

如果 REGISTER 请求未被注册服务器正确地认证与授权，就会打开许多拒绝服务攻击的途径。攻击者可以取消某个管理域中部分或所有用户的注册，从而使这些用户无法被邀请参加新会话。攻击者还可以为某个给定的地址记录注册大量都指向同一主机的联系地址，以便把注册服务器及任何关联的代理服务器用作拒绝服务攻击中的放大器。攻击者还可能试图通过注册数量巨大的绑定来耗尽注册服务器的可用内存和磁盘资源。

使用多播传输 SIP 请求可能大大增加拒绝服务攻击的可能性。

这些问题表明，普遍需要定义能够把拒绝服务风险降到最低的体系结构，并且在提出安全机制建议时需要顾及这一类攻击。

<a id="sec-26.2"></a>

### 26.2 安全机制

从上述威胁我们可以看出，SIP 协议所需的基本安全服务是：保持消息的机密性与完整性、防止重放攻击或消息欺骗、为会话参与者提供认证与隐私，以及防止拒绝服务攻击。SIP 消息中的消息体则另行需要机密性、完整性与认证这些安全服务。

SIP 并不定义 SIP 特有的新安全机制，而是尽可能复用来自 HTTP 和 SMTP 领域的现有安全模型。

对消息完全加密提供了保持信令机密性的最佳手段——它还可以保证消息不被任何恶意中间体修改。然而，SIP 请求和响应无法天真地在端到端上整体加密，因为像 Request-URI、Route 和 Via 这样的消息字段在大多数网络体系结构中需要对代理可见，以便 SIP 请求被正确路由。请注意，代理服务器还需要修改消息的某些特征（例如添加 Via 头字段值）才能使 SIP 正常工作。因此，代理服务器必须在某种程度上被 SIP UA 所信任。为此，推荐对 SIP 采用低层安全机制，它逐跳地加密线路上的整个 SIP 请求或响应，并允许端点验证它们向其发送请求的代理服务器的身份。

SIP 实体也有以安全方式相互标识的需要。当某个 SIP 端点向对端 UA 或代理服务器声明其用户的身份时，该身份应以某种方式可被验证。SIP 中提供了一种密码学认证机制来满足这一要求。

用于 SIP 消息体的独立安全机制提供了一种端到端相互认证的替代手段，并且还限制了用户代理必须信任中间体的程度。

<a id="sec-26.2.1"></a>

#### 26.2.1 传输层与网络层安全

传输层或网络层安全对信令流量加密，保证消息的机密性与完整性。

通常，证书被用于建立低层安全，而在许多体系结构中，这些证书还可用于提供认证的手段。

在传输层和网络层提供安全的两种常见方案分别是 TLS [25] 和 IPSec [26]。

IPSec 是一组网络层协议工具，它们合起来可用作传统 IP（Internet Protocol）的安全替代。IPSec 最常用于这样一些体系结构中：一组主机或管理域之间已存在信任关系。IPSec 通常在主机内实现于操作系统层面，或者实现在安全网关上，由后者为其从某个特定接口收到的所有流量提供机密性与完整性（如在 VPN 体系结构中）。IPSec 也可以逐跳使用。

在许多体系结构中，IPSec 不要求与 SIP 应用集成；IPSec 或许最适合于那些把安全直接添加到 SIP 主机上会很困难的部署。与其第一跳代理服务器已有预共享密钥关系的 UA 也是使用 IPSec 的合适候选。任何面向 SIP 的 IPSec 部署都需要一个 IPSec 配置文件，描述为保护 SIP 所需的协议工具。本文档未给出此类配置文件。

TLS 在面向连接的协议（就本文档而言，即 TCP）之上提供传输层安全；可以把 "tls"（表示承载于 TCP 之上的 TLS）指定为 Via 头字段值或 SIP-URI 内所期望的传输协议。TLS 最适合于这样一些体系结构：主机之间需要逐跳安全，但不存在先前的信任关联。例如，Alice 信任其本地代理服务器，该服务器在证书交换之后决定信任 Bob 的本地代理服务器，而 Bob 信任后者，于是 Bob 与 Alice 之间可以安全地通信。

TLS 必须与 SIP 应用紧密耦合。请注意，传输机制在 SIP 中是逐跳指定的，因此通过 TLS 向代理服务器发送请求的 UA 无法保证 TLS 会在端到端上被使用。

当 TLS 用于 SIP 应用时，实现者 MUST 至少支持 TLS\_RSA\_WITH\_AES\_128\_CBC\_SHA 密码套件 [6]。为向后兼容，代理服务器、重定向服务器和注册服务器 SHOULD 支持 TLS\_RSA\_WITH\_3DES\_EDE\_CBC\_SHA。实现者 MAY 还支持任何其他密码套件。

<a id="upd-RFC8996-1-1-4-5"></a>

> **【更新块 RFC8996-1.1/4/5】**
>
> - **依据**：RFC 8996 §1.1, §4, §5
> - **对象**：RFC 3261 §26.2.1 传输与网络层安全
> - **类型**：补充 (TLS 版本要求更新)
> - **说明**：TLS 1.0/1.1、DTLS 1.0 弃用：TLS MUST NOT 使用 1.0/1.1，最低 TLS 1.2；禁止回退。
>
> ---
>
> [补充] RFC 8996 更新了本规范中对 TLS 1.0 (RFC 2246) 的规范性引用：
> - TLS 1.0 MUST NOT be used；不得协商 TLS 1.0 (任何版本均不得回退到 1.0)。
> - TLS 1.1 MUST NOT be used；不得协商 TLS 1.1。
> - 最低协议版本提升为 TLS 1.2，推荐 TLS 1.3 (RFC 8446)；DTLS 最低 1.2。
> - 收到协议版本 {03,01} 或 {03,02} 的 Hello 消息须以 protocol\_version alert 响应并关闭连接 (RFC 8996 §4、§5)。
> - 本文档中涉及 (D)TLS 1.0/1.1 的引用、密码套件建议与兼容性说明均按此更新。

<a id="sec-26.2.2"></a>

#### 26.2.2 SIPS URI 方案

SIPS URI 方案遵循 SIP URI 的语法（在第 19 节中描述），只是方案字符串为 "sips" 而非 "sip"。然而，SIPS 的语义与 SIP URI 非常不同。SIPS 允许资源规定它们应以安全方式被访问。

SIPS URI 可以用作某个特定用户的地址记录——即该用户被规范地知晓的 URI（在其名片上、在其请求的 From 头字段中、在 REGISTER 请求的 To 头字段中）。当用作请求的 Request-URI 时，SIPS 方案表明：该请求被转发的每一跳，直到该请求到达对 Request-URI 的域部分负责的 SIP 网元为止，都必须以 TLS 保护；一旦它到达该域，就按照本地安全与路由策略处理，很可能对到 UAS 的任何最后一跳使用 TLS。当被请求的发起方使用时（如果他们采用 SIPS URI 作为目标的地址记录，就会是这种情况），SIPS 规定到目标域的整条请求路径都如此保护。

<a id="upd-RFC5630-26-2-2"></a>

> **【更新块 RFC5630-26.2.2】**
>
> - **依据**：RFC 5630 附录 A
> - **对象**：RFC 3261 §26.2.2 第2段
> - **类型**：改写 (SIPS 逐跳语义)
> - **说明**：SIPS 在每一跳均要求 TLS，直到到达 Request-URI 所标识的资源。
>
> ---
>
> **[改写 §26.2.2 第2段为]**
>
> ```text
> (...)  When used as the Request-URI of a request, the SIPS scheme
> signifies that each hop over which the request is forwarded, until
> the request reaches the resource identified by the Request-URI, is
> secured with TLS.  When used by the originator of a request (as
> would be the case if they employed a SIPS URI as the address-of-
> record of the target), SIPS dictates that the entire request path
> to the target domain be so secured.
> ```

除 Request-URI 之外，SIPS 方案还适用于 SIP 中 SIP URI 的许多其他使用方式，包括地址记录、联系地址（Contact 头的内容，包括 REGISTER 方法中的），以及 Route 头。在每一情形下，SIPS URI 方案都允许这些现有字段指定安全资源。在这些上下文中对 SIPS URI 解引用的方式各有其自己的安全属性，[4] 中对此有详细说明。

特别地，使用 SIPS 意味着 SHOULD 采用双向 TLS 认证，也 SHOULD 采用密码套件 TLS\_RSA\_WITH\_AES\_128\_CBC\_SHA。在认证过程中收到的证书 SHOULD 用客户端所持有的根证书进行验证；证书验证失败 SHOULD 导致请求失败。

请注意，在 SIPS URI 方案中，传输独立于 TLS，因此 "sips:alice@atlanta.com;transport=tcp" 和 "sips:alice@atlanta.com;transport=sctp" 都是合法的（尽管注意 UDP 不是 SIPS 的合法传输）。因此 "transport=tls" 的使用已被废弃，部分原因是它特定于请求的单个跳。这是自 RFC 2543 以来的变化。

把 SIPS URI 作为地址记录分发的用户可以选择运行拒绝通过不安全传输到达的请求的设备。

<a id="sec-26.2.3"></a>

#### 26.2.3 HTTP 认证

SIP 提供一种基于 HTTP 认证的挑战能力，它依赖于 401 和 407 响应码以及用于携带挑战和凭据的头字段。无需重大修改，在 SIP 中复用 HTTP Digest 认证方案即可实现重放保护和单向认证。

Digest 认证在 SIP 中的用法详见第 22 节。

<a id="sec-26.2.4"></a>

#### 26.2.4 S/MIME

如上文所讨论，为机密性目的而端到端加密整个 SIP 消息并不适当，因为网络中间体（如代理服务器）需要查看某些头字段才能正确路由消息，而如果把这些中间体排除在安全关联之外，SIP 消息本质上将无法路由。

然而，S/MIME 允许 SIP UA 加密 SIP 内的 MIME 体，从而在不影响消息头的情况下端到端地保护这些消息体。S/MIME 可以为消息体提供端到端的机密性与完整性，以及相互认证。也可以通过 SIP 消息隧道化使用 S/MIME 为 SIP 头字段提供某种形式的完整性与机密性。

S/MIME 在 SIP 中的用法详见第 23 节。

<a id="sec-26.3"></a>

### 26.3 实现安全机制

<a id="sec-26.3.1"></a>

#### 26.3.1 对 SIP 实现者的要求

代理服务器、重定向服务器和注册服务器 MUST 实现 TLS，并且 MUST 支持双向认证和单向认证。强烈推荐（RECOMMENDED）UA 具备发起 TLS 的能力；UA MAY 也具备作为 TLS 服务器的能力。代理服务器、重定向服务器和注册服务器 SHOULD 拥有一个站点证书，其

<a id="upd-RFC5922-A-2-1"></a>

> **【更新块 RFC5922-A.2.1】**
>
> - **依据**：RFC 5922 附录 A.2.1
> - **对象**：RFC 3261 §26.3.1 证书主题要求
> - **类型**：替换 (句子)
> - **说明**：服务器证书主题应包含其所负责的 SIP 域名称，而非仅规范主机名。
>
> ---
>
> **[替换 §26.3.1 中的句子]**
>
> 原文:
>
> ```text
> Proxy servers, redirect servers, and registrars SHOULD possess a
> site certificate whose subject corresponds to their canonical
> hostname.
> ```
>
> 更新为:
>
> ```text
> Proxy servers, redirect servers, registrars, and any other server
> that is authoritative for some SIP purpose in a given domain SHOULD
> possess a certificate whose subjects include the name of that SIP
> domain.
> ```

<a id="upd-RFC5922-7"></a>

> **【更新块 RFC5922-7】**
>
> - **依据**：RFC 5922 §4-§7
> - **对象**：RFC 3261 §26.3.1 之后 (域名证书认证)
> - **类型**：补充 (TLS 域名证书认证规则)
> - **说明**：从证书提取 SIP 域身份(仅 subjectAltName 的 URI/DNS，CN 仅回退)、按 DNS 名整串比较、禁止通配符/后缀匹配。
>
> ---
>
> [补充：RFC 5922 的 TLS 域名证书认证规则 (应作为新的子节并入安全考虑)] 1) 身份提取 (§7.1)：从证书 subjectAltName 中仅接受两类 SIP 域身份：
> - URI：scheme 不是 "sip" 则不接受；含 userpart ('@') 则不接受 (标识用户而非域)；不含 userinfo 的 sip URI 取其 host 部分为域身份。
> - DNS：仅当不存在上述 sip URI 身份时，才接受 DNS 名。
> - 仅当证书中不含 subjectAltName 时，才 MAY 检查 Subject CN；CN 为合法DNS 名时可作为向后兼容的身份。
>
> 2) 身份比较 (§7.2)：仅比较 DNS 名部分，忽略 scheme/参数；按 DNS 大小写不敏感比较，并按 RFC 5280 §7.2 处理 IDN；必须整串匹配：
> - MUST NOT 后缀匹配 (foo.example.com ≠ example.com)；
> - MUST NOT 通配符匹配 (\*.example.com 仅匹配字面 "\*.example.com")。
>
> 3) 客户端 (§7.3)：用 SIP AOS 的域部分 (经 RFC 3263 解析得到的原始域) 与服务器证书中的 SIP 域身份比较；无匹配则服务器未认证，客户端 MUST 立即关闭连接。4) 服务端 (§7.4)：被动接受 TLS 连接，从客户端证书提取域身份集合，按本地策略 (如白名单) 做授权；客户端未出示证书则 MUST NOT 视为已认证。5) 代理 (§7.5)、注册商 (§7.6)、重定向服务器 (§7.7) 分别按 UAC/UAS 规则执行；虚拟主机 (多域共用证书/SNI) 见 §7.8。6) §8.1：SHOULD NOT 以一条消息的 Digest 认证结果推断同一连接/对端上其他消息的认证；连接对端的域认证应使用 TLS + 上述证书规则。

主体对应于它们的规范主机名。UA MAY 拥有自己的证书以用于 TLS 的双向认证，但本文档未对其使用作出规定。所有支持 TLS 的 SIP 网元 MUST 具有验证在 TLS 协商期间收到的证书的机制；这要求持有一个或多个由证书颁发机构签发的根证书（最好是与为网页浏览器签发根证书的机构相当的知名站点证书分发者）。

所有支持 TLS 的 SIP 网元 MUST 还支持 SIPS URI 方案。

代理服务器、重定向服务器、注册服务器和 UA MAY 也实现 IPSec 或其他较低层安全协议。

当 UA 尝试联系代理服务器、重定向服务器或注册服务器时，UAC SHOULD 发起一个 TLS 连接并在其上发送 SIP 消息。在某些体系结构中，UAS MAY 也通过此类 TLS 连接接收请求。

代理服务器、重定向服务器、注册服务器和 UA MUST 实现 Digest 授权，涵盖第 22 节中要求的各个方面。代理服务器、重定向服务器和注册服务器 SHOULD 配置至少一个 Digest realm，并且给定服务器所支持的至少一个 "realm" 字符串 SHOULD 对应于该服务器的主机名或域名。

UA MAY 支持如第 23 节所述的对 MIME 体的签名与加密，以及用 S/MIME 传递凭据。如果 UA 持有一个或多个证书颁发机构的根证书以验证 TLS 或 IPSec 的证书，则它 SHOULD 视情况能够复用这些根证书来验证 S/MIME 证书。UA MAY 持有专门用于验证 S/MIME 证书的根证书。

请注意，预期随着 S/MIME 实现的出现以及问题空间被更好地理解，未来的安全扩展可能提升与 S/MIME 相关的规范强度。

<a id="sec-26.3.2"></a>

#### 26.3.2 安全解决方案

这些安全机制协同运行的运作方式可以在某种程度上沿用现有的 web 与电子邮件安全模型。从高层次看，UA 用 Digest 用户名和口令向服务器（代理服务器、重定向服务器和注册服务器）认证自身；服务器用 TLS 交付的站点证书向一跳远的 UA、或向一跳远的另一台服务器认证自身（反之亦然）。

在对等层面，UA 通常信任网络来相互认证；然而，当网络不提供认证、或者网络本身不被信任时，S/MIME 也可以用于提供直接认证。

以下是说明性示例，其中各种 UA 和服务器使用这些安全机制来防范第 26.1 节所述的各种威胁。尽管实现者和网络管理员 MAY 遵循本节其余部分给出的规范性指南，但这些示例只是作为示例性实现提供。

<a id="sec-26.3.2.1"></a>

##### 26.3.2.1 注册

当 UA 上线并向其本地管理域注册时，它 SHOULD 与其注册服务器建立 TLS 连接（第 10 节描述了 UA 如何到达其注册服务器）。注册服务器 SHOULD 向 UA 提供证书，且该证书所标识的站点 MUST 与 UA 打算注册的域相对应；例如，如果 UA 打算注册地址记录 'alice@atlanta.com'，则该站点证书必须标识 atlanta.com 域内的某个主机（如 sip.atlanta.com）。当 UA 收到 TLS Certificate 消息时，它 SHOULD 验证该证书并检查该证书所标识的站点。如果该证书无效、已被吊销，或者它没有标识适当的一方，则 UA MUST NOT 发送 REGISTER 消息，也不得继续进行注册。

当注册服务器提供了一个有效证书时，UA 就知道该注册服务器不是可能重定向 UA、窃取口令或尝试任何类似攻击的攻击者。

然后 UA 创建一个 REGISTER 请求，其 SHOULD 寻址到与从注册服务器收到的站点证书相对应的 Request-URI。当 UA 通过现有 TLS 连接发送该 REGISTER 请求时，注册服务器 SHOULD 以 401（Proxy Authentication Required）响应对该请求发起挑战。该响应的 Proxy-Authenticate 头字段中的 "realm" 参数 SHOULD 与站点证书此前给出的域相对应。当 UAC 收到该挑战时，它 SHOULD 提示用户提供凭据，或从与挑战中 "realm" 参数相对应的密钥环中取用适当的凭据。该凭据的用户名 SHOULD 与 REGISTER 请求的 To 头字段中 URI 的 "userinfo" 部分相对应。一旦 Digest 凭据被插入适当的 Proxy-Authorization 头字段，就应把该 REGISTER 重新提交给注册服务器。

由于注册服务器要求用户代理认证自身，攻击者将很难为该用户的地址记录伪造 REGISTER 请求。还请注意，由于 REGISTER 是经机密的 TLS 连接发送的，攻击者将无法截获该 REGISTER 以记录凭据用于任何可能的重放攻击。

一旦注册被注册服务器接受，只要该注册服务器同时也充当向该管理域内用户发送请求的代理服务器，UA SHOULD 保持这条 TLS 连接打开。该现有 TLS 连接将被复用以把进入的请求交付给刚刚完成注册的 UA。

由于 UA 已经认证了 TLS 连接另一侧的服务器，因此通过该连接到达的所有请求都已知经过了该代理服务器——攻击者无法创建看起来像是通过该代理服务器发送的伪造请求。

<a id="sec-26.3.2.2"></a>

##### 26.3.2.2 域间请求

现在假设 Alice 的 UA 希望与某个远程管理域中的用户发起会话，即 "bob@biloxi.com"。我们还假设其本地管理域（atlanta.com）有一个本地出站代理。

处理某个管理域入站请求的代理服务器 MAY 也充当本地出站代理；为简便起见，我们假定 atlanta.com 就是这种情况（否则此时用户代理将向一台独立服务器发起新的 TLS 连接）。假定客户端已完成上一节所述的注册过程，则当它向另一个用户发送 INVITE 请求时，它 SHOULD 复用与该本地代理服务器的 TLS 连接。UA SHOULD 在 INVITE 中复用缓存的凭据，以免不必要地提示用户。

当本地出站代理服务器已验证 UA 在 INVITE 中提交的凭据时，它 SHOULD 检查 Request-URI 以确定该消息应如何路由（见 [4]）。如果 Request-URI 的 "domainname" 部分是本地域（atlanta.com）而非 biloxi.com，则代理服务器会查询其位置服务以确定如何最好地到达被请求的用户。

如果 "alice@atlanta.com" 试图联系的是 "alex@atlanta.com"，则本地代理会把该请求代理到 Alex 注册时与注册服务器建立的 TLS 连接上。由于 Alex 会经其已认证的信道收到该请求，他就可以确信 Alice 的请求已获本地管理域代理服务器的授权。

然而，在本情形中 Request-URI 指定的是一个远程域。因此 atlanta.com 上的本地出站代理服务器 SHOULD 与 biloxi.com 上的远程代理服务器建立 TLS 连接。由于该 TLS 连接的两个参与者都是持有站点证书的服务器，因此 SHOULD 进行双向 TLS 认证。连接的每一方都 SHOULD 验证并检查对方的证书，记下证书中出现的域名，以便与 SIP 消息的头字段进行比较。例如，atlanta.com 代理服务器在这一阶段 SHOULD 验证从远端收到的证书是否与 biloxi.com 域相对应。一旦完成这一点且 TLS 协商完成，从而在两代理之间形成安全信道，atlanta.com 代理就可以把该 INVITE 请求转发给 biloxi.com。

biloxi.com 上的代理服务器则应依次检查 atlanta.com 上代理服务器的证书，并把该证书所声称的域与 INVITE 请求 From 头字段的 "domainname" 部分进行比较。biloxi 代理 MAY 有一条严格的安全策略，要求它拒绝来自并非其管理域的代理的请求。

可以设立此类安全策略，以防止出现 SIP 中相当于 SMTP“开放中继”的情形——后者常被利用来散发垃圾邮件。

然而，这一策略只保证该请求来自它所声称的域；它并不能使 biloxi.com 确定 atlanta.com 是如何认证 Alice 的。只有 biloxi.com 以某种其他方式知晓 atlanta.com 的认证策略，它才可能确认 Alice 是如何证明其身份的。随后 biloxi.com 可能设立一条更严格的策略，禁止来自在管理上未知与 biloxi.com 共享共同认证策略的域的请求。

一旦该 INVITE 获得 biloxi 代理的认可，该代理服务器 SHOULD 找出与该请求所针对的用户（本情形中为 "bob@biloxi.com"）相关联的现有 TLS 信道（若有）。该 INVITE 应经此信道被代理给 Bob。由于该请求是通过此前已被认证为 biloxi 代理的 TLS 连接收到的，Bob 知道该 From 头字段未被篡改，并且知道 atlanta.com 已对 Alice 作过验证——尽管并不必然知道是否应当信任 Alice 的身份。

在转发该请求之前，两个代理服务器都 SHOULD 向该请求添加一个 Record-Route 头字段，以便该对话中今后所有请求都经过这些代理服务器。这样代理服务器就可以在该对话的整个存续期内继续提供安全服务。如果这些代理服务器不把自身加入 Record-Route，则今后的消息将在 Alice 与 Bob 之间直接端到端传递，而没有任何安全服务（除非双方商定某种独立的端到端安全，如 S/MIME）。在这一点上，SIP 梯形模型能够提供一种良好的结构：各站点代理之间约定的惯例可以为 Alice 与 Bob 之间提供相当安全的信道。

例如，以此体系结构为猎物的攻击者将无法伪造一个 BYE 请求并把它插入 Bob 与 Alice 之间的信令流中，因为攻击者无法确定该会话的参数，并且也因为完整性机制可传递地保护 Alice 与 Bob 之间的流量。

<a id="sec-26.3.2.3"></a>

##### 26.3.2.3 对等请求

另一方面，考虑一个声明身份为 "carol@chicago.com"、没有本地出站代理的 UA。当 Carol 希望向 "bob@biloxi.com" 发送 INVITE 时，她的 UA SHOULD 直接与 biloxi 代理发起 TLS 连接（使用 [4] 中所述的机制来确定如何最好地到达给定的 Request-URI）。当她的 UA 从 biloxi 代理收到证书时，SHOULD 在像通常那样验证它之后，才经该 TLS 连接传送她的 INVITE。然而，Carol 无法向 biloxi 代理证明其身份，但她在该 INVITE 中的 "message/sip" 体上确实带有一个 CMS 分离签名。在这种情况下，Carol 不太可能在 biloxi.com 域中拥有任何凭据，因为她与 biloxi.com 没有正式关联。biloxi 代理也可能有一条严格策略，使其甚至不必对 From 头字段 "domainname" 部分不含 biloxi.com 的请求发起挑战——它把这些用户视为未认证的。

biloxi 代理对 Bob 有一条策略：所有未认证的请求都应当被重定向到针对 'bob@biloxi.com' 注册的适当联系地址，即 `<sip:bob@192.0.2.4>`。Carol 通过她与 biloxi 代理建立的 TLS 连接收到该重定向响应，因此她信任该联系地址的真实性。

随后 Carol SHOULD 与所指定的地址建立 TCP 连接，并发送一个新的 INVITE，其 Request-URI 含有收到的联系地址（在准备该请求时重新计算消息体中的签名）。Bob 在一个不安全的接口上收到该 INVITE，但他的 UA 检查了该请求，并且在本情形中识别出该请求的 From 头字段，随后把本地缓存的证书与此 INVITE 消息体签名中提交的证书相匹配。他以类似的方式作答，向 Carol 认证自身，于是一个安全的对话开始。

有时管理域中的防火墙或 NAT 可能阻止建立到某个 UA 的直接 TCP 连接。在这些情形下，代理服务器也可能以不涉及信任问题的方式向 UA 中继请求（例如，放弃现有 TLS 连接而通过明文 TCP 转发该请求），具体由本地策略决定。

<a id="sec-26.3.2.4"></a>

##### 26.3.2.4 DoS 防护

为把采用这些安全解决方案的体系结构遭受拒绝服务攻击的风险降到最低，实现者应当注意以下指南。

当运行 SIP 代理服务器的主机从公共 Internet 可路由时，SHOULD 把它部署在一个具有防御性运营策略的管理域中（阻止源路由流量，最好过滤 ping 流量）。TLS 和 IPSec 也都可以利用管理域边缘的堡垒主机参与安全关联，以汇聚安全隧道与套接字。这些堡垒主机还可以承受拒绝服务攻击的主要冲击，确保管理域内的 SIP 主机不被多余的消息所拖累。

无论部署何种安全解决方案，针对代理服务器的消息泛洪都可能锁死代理服务器的资源，并阻止想传的流量到达其目的地。在代理服务器上处理一个 SIP 事务伴随着计算开销，而对于有状态代理服务器，该开销大于无状态代理服务器。因此，有状态代理比无状态代理服务器更容易受到泛洪影响。

UA 和代理服务器 SHOULD 只以一个 401（Unauthorized）或 407（Proxy Authentication Required）对待有疑问的请求发起挑战，放弃通常的响应重传算法，从而对未认证的请求表现为无状态。

重传 401（Unauthorized）或 407（Proxy Authentication Required）状态响应会放大这样一个问题：攻击者利用伪造的头字段值（例如 Via）把流量导向第三方。

总之，通过 TLS 等机制对代理服务器进行双向认证，可显著降低恶意中间体引入可致拒绝服务的伪造请求或响应的可能性。相应地，这也使攻击者更难以把无辜的 SIP 节点变成放大攻击的代理。

<a id="sec-26.4"></a>

### 26.4 局限性

尽管这些安全机制在审慎应用时能够挫败许多威胁，但实现者和网络运营者必须理解这些机制在范围上的局限性。

<a id="sec-26.4.1"></a>

#### 26.4.1 HTTP Digest

在 SIP 中使用 HTTP Digest 的主要局限之一是，Digest 中的完整性机制对 SIP 效果不佳。具体而言，它们为消息的 Request-URI 和方法提供保护，但不为 UA 最希望保护的任何头字段提供保护。

RFC 2617 中所描述的现成重放保护机制对 SIP 也有一些局限。例如，next-nonce 机制不支持流水线请求。应使用 nonce-count 机制进行重放保护。

HTTP Digest 的另一个局限是 realm 的范围。当用户希望向与其已有预先关联的资源——例如用户是其客户的服务提供商——认证自身时，Digest 很有价值（这是相当常见的情形，因此 Digest 提供了极其有用的功能）。相比之下，TLS 的范围是跨域或跨 realm 的，因为证书通常是全局可验证的，因此 UA 可以在没有任何预先关联的情况下认证服务器。

<a id="sec-26.4.2"></a>

#### 26.4.2 S/MIME

S/MIME 机制最大的尚未解决的缺陷是缺少面向终端用户的普及的公钥基础设施。如果使用自签名证书（或对话中某一参与者无法验证的证书），则第 23.2 节所述基于 SIP 的密钥交换机制容易受到中间人攻击，攻击者据此有可能查看并修改 S/MIME 消息体。攻击者需要截获对话双方之间的首次密钥交换，移除请求和响应中现有的 CMS 分离签名，并插入一个不同的 CMS 分离签名，其中含有攻击者提供的证书（但看起来像是针对正确的地址记录的证书）。双方都会以为已经与对方交换了密钥，实际上各自持有的是攻击者的公钥。

需要重点指出的是，攻击者只能在两方之间首次密钥交换时利用该脆弱性——在此后的场合，密钥的更改会被 UA 察觉。而且随着时间推移（可能经过数天、数周或数年），攻击者要保持位于两方之间所有未来对话的路径上也会很困难。

SSH 在首次密钥交换时也容易受到同样的中间人攻击；然而，人们普遍承认，尽管 SSH 并不完美，它确实改善了连接的安全性。密钥指纹的使用可以为 SIP 提供一些帮助，正如它对 SSH 那样。例如，如果两方使用 SIP 建立一个语音通信会话，各方可以读出其从对方收到的密钥的指纹，将其与原始的进行比对。中间人要做到模仿参与者的声音，肯定比模仿他们的信令更困难（这正是基于 Clipper 芯片的安全电话所采用的做法）。

S/MIME 机制允许 UA 在其密钥环上持有目标地址记录的证书时，无需前言即发送加密的请求。然而，为某个地址记录注册的任何特定设备可能并不持有该设备当前用户此前所使用的证书，因而可能无法正确处理加密的请求，这可能导致一些本可避免的错误信令。当加密请求被分叉时，这种情况尤其可能发生。

与 S/MIME 关联的密钥在与特定用户（某个地址记录）关联时，比与设备（某个 UA）关联时更有用。当用户在设备之间移动时，可能很难在 UA 之间安全地传送私钥；设备如何获得此类密钥不在本文档范围之内。

S/MIME 机制另一个更为平常的困难是它可能导致非常大的消息，特别是当使用第 23.4 节所述的 SIP 隧道化机制时。因此，推荐（RECOMMENDED）在采用 S/MIME 隧道化时使用 TCP 作为传输协议。

<a id="sec-26.4.3"></a>

#### 26.4.3 TLS

关于 TLS 最常被提出的关切是它不能在 UDP 上运行；TLS 要求面向连接的底层传输协议，就本文档而言即 TCP。

本地出站代理服务器和/或注册服务器要与众多 UA 维持许多并发的长连接 TLS 连接，也可能十分困难。这引入了一些真实存在的可扩展性顾虑，特别是对于强密码套件。维持长连接 TLS 连接的冗余——尤其是当某个 UA 独自负责建立这些连接时——也可能很麻烦。

TLS 只允许 SIP 实体认证与其相邻的服务器；TLS 提供严格的逐跳安全。无论是 TLS 还是本文档中规定的任何其他机制，都不允许客户端认证其无法与之建立直接 TCP 连接的代理服务器。

<a id="sec-26.4.4"></a>

#### 26.4.4 SIPS URI

实际上在请求路径的每一段都使用 TLS，要求作为终点的 UAS 可通过 TLS 到达（可能以 SIPS URI 作为联系地址注册）。这是 SIPS 的首选用法。然而，许多合法的体系结构使用 TLS 保护请求路径的一部分，而对到 UAS 的最后一跳依赖某种其他机制。因此 SIPS 无法保证 TLS 的使用将在真正的端到端上实现。请注意，由于许多 UA 不接受进入的 TLS 连接，即使那些确实支持 TLS 的 UA 也可能需要按上文 TLS 局限性一节所述维持持久 TLS 连接，才能作为 UAS 通过 TLS 接收请求。

位置服务不要求为 SIPS Request-URI 提供 SIPS 绑定。尽管位置服务通常由用户注册填充（如第 10.2.1 节所述），但各种其他协议与接口也可能为某个 AOR 提供联系地址，而这些工具可以自由地把 SIPS URI 映射为 SIP URI。当被查询绑定时，位置服务返回其联系地址，而不论其收到的请求是否带有 SIPS Request-URI。如果某个重定向服务器在访问位置服务，则由处理重定向的 Contact 头字段的实体来确定这些联系地址是否适当。

确保 TLS 被用于直到目标域的所有请求段是有些复杂的。沿途经过密码学认证的代理服务器，如果不符合规范或已被攻破，可能选择无视与 SIPS 相关的转发规则（以及第 16.6 节中的一般转发规则）。例如，此类恶意中间体可能把请求从 SIPS URI 重新指向 SIP URI，企图降低安全性。

另一方面，中间体也可能合法地把请求从 SIP URI 重新指向 SIPS URI。因此，其 Request-URI 使用 SIPS URI 方案的请求的接收方，不能仅凭该 Request-URI 就假定整个请求路径（从客户端开始）都使用了 SIPS。

为解决这些顾虑，推荐（RECOMMENDED）其 Request-URI 含有 SIP 或 SIPS URI 的请求的接收方检查 To 头字段值，以确认它是否含有 SIPS URI（不过请注意，如果该 URI 具有相同的方案但不等于 To 头字段中的 URI，并不构成安全破坏）。尽管客户端可能选择以不同方式填充请求的 Request-URI 和 To 头字段，但当使用 SIPS 时，这种差异可以被解释为可能的安全违规，该请求因此可以被其接收方拒绝。接收方还 MAY 检查 Via 头链，以复核直到到达本地管理域为止的整条请求路径是否都使用了 TLS。发起方 UAC 也可以使用 S/MIME 来帮助确保 To 头字段的原始形式被端到端携带。

如果 UAS 有理由相信 Request-URI 的方案在传输途中被不当修改，则 UA SHOULD 通知其用户存在潜在的安全破坏。

作为防止降级攻击的进一步措施，仅接受 SIPS 请求的实体 MAY 也拒绝在不安全端口上的连接。

终端用户无疑会辨别 SIPS 与 SIP URI 的差异，并且他们可能因受到刺激而手动编辑它们。这既可能有益于安全，也可能降低安全性。例如，如果攻击者破坏了 DNS 缓存，插入一条实际上移除了某个代理服务器所有 SIPS 记录的伪造记录集，那么任何经过该代理服务器的 SIPS 请求都可能失败。然而，当用户看到对某个 SIPS AOR 的反复呼叫都在失败时，他们可能在某些设备上手动把方案从 SIPS 改为 SIP 并重试。当然，对此有一些防护措施（如果目标 UA 确实偏执，它可以拒绝所有非 SIPS 请求），但这是一个值得注意的局限。从好的一面看，用户也可能猜到即使只获得一个 SIP URI，'SIPS' 也会是有效的。

<a id="sec-26.5"></a>

### 26.5 隐私

SIP 消息经常含有关于其发送方的敏感信息——不仅是他们说了什么，还有他们与谁通信、何时通信、通信多久，以及他们从哪里参与会话。许多应用及其用户要求把此类私人信息对任何无需知晓的各方隐藏起来。

请注意，还有不那么直接的方式也可能泄露私人信息。如果某个用户或服务选择在一个可由其姓名与组织归属猜测到的地址（这描述了大多数地址记录）上可达，则通过使用未列入名录的“电话号码”来确保隐私的传统方法就失效了。用户位置服务可能通过把被叫方的具体行踪泄露给主叫方而侵犯会话邀请接收方的隐私；因此，实现 SHOULD 能够按用户限制向特定类别的呼叫者提供何种位置与可用性信息。这属于一整类问题，预期将在持续的 SIP 工作中进一步研究。

在某些情形下，用户可能希望隐藏传达身份的头字段中的个人信息。这不仅适用于表示请求发起方的 From 及相关头，也适用于 To——向最终目的地传达一个快速拨号昵称，或一个未展开的目标组标识符可能并不适当，其中任何一个在请求被路由时都会从 Request-URI 中移除，但如果两者最初相同，则不会在 To 头字段中更改。因此，出于隐私原因，创建与 Request-URI 不同的 To 头字段 MAY 是理想的。

<a id="upd-RFC5630-26-4-4"></a>

> **【更新块 RFC5630-26.4.4】**
>
> - **依据**：RFC 5630 附录 A
> - **对象**：RFC 3261 §26.4.4 SIPS URI
> - **类型**：改写/删除 (多处)
> - **说明**：SIPS 逐跳 TLS 语义下的限制说明更新；删除第4段等。
>
> ---
>
> **[改写 §26.4.4 第1段为]**
>
> ```text
> Actually using TLS on every segment of a request path entails that
> the terminating UAS is reachable over TLS (by registering with a
> SIPS URI as a contact address).  The SIPS scheme implies transitive
> trust.  Obviously, there is nothing that prevents proxies from
> cheating.  Thus, SIPS cannot guarantee that TLS usage will be truly
> respected end-to-end on each segment of a request path.  Note that
> since many UAs will not accept incoming TLS connections, even those
> UAs that do support TLS will be required to maintain persistent TLS
> connections as described in the TLS limitations section above in
> order to receive requests over TLS as a UAS.
> ```
>
> **[§26.4.4 第3段首句改为]**
>
> ```text
> Ensuring that TLS will be used for all of the request segments up
> to the target UAS is somewhat complex.
> ```
>
> **[删除 §26.4.4 第4段]**
>
> ```text
> ("Location services are not required to provide a SIPS binding ..."
> ```
>
> 整段删除)
>
> **[§26.4.4 第5段末句改为]**
>
> ```text
> S/MIME or, preferably, RFC 4474 may also be used by the originating
> UAC to help ensure that the original form of the To header field is
> carried end-to-end.
> ```

<a id="sec-27"></a>

## 27 IANA 考量

SIP 应用中使用的所有方法名、头字段名、状态码和选项标签，都通过在 RFC 中的 IANA 考量部分给出指示的方式向 IANA 注册。

本规范指示 IANA 在 http://www.iana.org/assignments/sip-parameters 之下创建四个新的子注册表：Option Tags、Warning Codes（warn-codes）、Methods 和 Response Codes，并将它们添加到该处已有的 Header Fields 子注册表之中。

<a id="sec-27.1"></a>

### 27.1 选项标签

本规范在 http://www.iana.org/assignments/sip-parameters 之下设立 Option Tags 子注册表。

选项标签用于 Require、Supported、Proxy-Require 和 Unsupported 等头字段中，以支持 SIP 的扩展兼容机制（第 19.2 节）。选项标签本身是一个与某个特定 SIP 选项（即扩展）相关联的字符串。它向 SIP 端点标识该选项。

选项标签在标准跟踪 RFC 中发布时由 IANA 注册。该 RFC 的 IANA 考量部分必须包含以下信息，这些信息将连同出版物的 RFC 编号一起出现在 IANA 注册表中。

- 选项标签的名称。名称 MAY 为任意长度，但 SHOULD 不超过二十个字符长。名称 MUST 只由 alphanum（第 25 节）字符组成。

- 描述该扩展的说明性文本。

<a id="sec-27.2"></a>

### 27.2 警告码（Warn-Codes）

本规范在 http://www.iana.org/assignments/sip-parameters 之下设立 Warn-codes 子注册表，并以第 20.43 节中列出的警告码开始填充之。额外的警告码通过 RFC 出版注册。

警告码表的说明性文本为：

当事务的失败源于会话描述协议（SDP）（RFC 2327 [1]）问题时，警告码提供对 SIP 响应消息中状态码的补充信息。

"warn-code" 由三位数字组成。第一位数字为 "3" 表示 SIP 特有的警告。在未来规范描述 3xx 以外的警告码用法之前，只能注册 3xx 警告码。

警告 300 到 329 保留用于指示会话描述中关键词的问题，330 到 339 是与会话描述中所请求的基本网络服务相关的警告，370 到 379 是与会话描述中所请求的定量 QoS 参数相关的警告，390 到 399 是不属于上述任何类别的杂项警告。

<a id="upd-RFC5630-27-2"></a>

> **【更新块 RFC5630-27.2】**
>
> - **依据**：RFC 5630 附录 A
> - **对象**：RFC 3261 §27.2 Warn-Codes
> - **类型**：改写 (措辞)
> - **说明**：删除 SDP 限定语；390→380；miscellaneous warnings→miscellaneous SIP-related warnings。
>
> ---
>
> **[§27.2 三处修改]**
> - 第3段：删除短语 "when the failure of the transaction results from a Session Description Protocol (SDP) (RFC 2327 [1]) problem"。
> - 第5段："390" 替换为 "380"；"miscellaneous warnings" 替换为"miscellaneous SIP-related warnings"。

<a id="sec-27.3"></a>

### 27.3 头字段名

本节取代关于 http://www.iana.org/assignments/sip-parameters 之下 header 子注册表的 IANA 指示。

为注册新的头字段名，需要在 RFC 出版物中提供以下信息：

- 该头被注册所在的 RFC 编号；

- 被注册的头字段的名称；

- 该头字段的紧凑形式版本（若定义了的话）；

某些常见且广泛使用的头字段 MAY 被分配单字母的紧凑形式（第 7.3.3 节）。紧凑形式只能在 SIP 工作组审查之后、并经 RFC 出版才能被分配。

<a id="sec-27.4"></a>

### 27.4 方法和响应码

本规范在 http://www.iana.org/assignments/sip-parameters 之下设立 Method 和 Response-Code 子注册表，并如下开始填充它们。初始的 Methods 表为：

```text
INVITE                   [RFC3261]
ACK                      [RFC3261]
BYE                      [RFC3261]
CANCEL                   [RFC3261]
REGISTER                 [RFC3261]
OPTIONS                  [RFC3261]
INFO                     [RFC2976]
```

响应码表最初从第 21 节中填充，即标为 Informational、Success、Redirection、Client-Error、Server-Error 和 Global-Failure 的部分。该表具有以下格式：

```text
Type (e.g., Informational)
      Number    Default Reason Phrase         [RFC3261]
```

为注册新的响应码或方法，需要在 RFC 出版物中提供以下信息：

- 该方法或响应码被注册所在的 RFC 编号；

- 被注册的响应码编号或该方法名称；

- 该响应码的默认原因短语（若适用）；

<a id="sec-27.5"></a>

### 27.5 "message/sip" MIME 类型

本文档注册 "message/sip" MIME 媒体类型，以便允许 SIP 消息作为消息体在 SIP 内被隧道化，主要是为了端到端安全目的。该媒体类型由以下信息定义：

媒体类型名：message 媒体子类型名：sip 必需参数：无

可选参数：version version：所封装的 SIP 消息的 SIP-Version 编号（例如 "2.0"）。如果不存在，则版本默认为 "2.0"。编码方案：SIP 消息由 8 位头部以及其后可选的二进制 MIME 数据对象组成。因此，SIP 消息必须被当作二进制处理。在正常情况下，SIP 消息经由具备二进制能力的传输传送，不需要特殊的编码。

安全考量：见下。关于其作为与 S/MIME 协同的安全机制的动机与用法示例在第 23.4 节中给出。

<a id="sec-27.6"></a>

### 27.6 新的 Content-Disposition 参数注册

本文档还注册四个新的 Content-Disposition 头 "disposition-type"：alert、icon、session 和 render。作者请求把这些值记录在 IANA 的 Content-Dispositions 注册表中。

这些 "disposition-type" 的描述（包括动机与示例）在第 20.11 节中给出。

适合 IANA 注册表的简短描述为：

```text
alert     the body is a custom ring tone to alert the user
icon      the body is displayed as an icon to the user
render    the body should be displayed to the user
session   the body describes a communications session, for
          example, as RFC 2327 SDP body
```

<a id="sec-28"></a>

## 28 相对 RFC 2543 的变化

本 RFC 修订了 RFC 2543。它与 RFC 2543 大体上向后兼容。这里描述的变化修正了在 RFC 2543 中发现的许多错误，并提供了关于 RFC 2543 未详述情形的信息。此处协议以更清晰的分层模型呈现。

我们把差异分为两类：与 RFC 2543 相比属于实质变化、在某些情形下会影响互操作性或正确运行的功能行为；以及与 RFC 2543 不同但不构成互操作性问题潜在来源的功能行为。此外还有无数澄清，此处不作记录。

<a id="sec-28.1"></a>

### 28.1 主要功能变化

- 当 UAC 希望在呼叫被应答之前终止它时，它发送 CANCEL。如果原始 INVITE 仍然返回 2xx，则 UAC 随后发送 BYE。BYE 只能在一个已存在的呼叫腿（在本 RFC 中现在称为对话）上发送，而在 RFC 2543 中它可以在任何时候发送。

- SIP BNF 已转换为符合 RFC 2234。

- SIP URL BNF 变得更通用，允许 user 部分使用更多字符。此外，比较规则被简化，主要为不区分大小写，并且描述了在存在参数时进行比较的详细处理。最实质的变化是：带有某参数且取默认值的 URI 不匹配不含该参数的 URI。

- 移除了 Via 隐藏（Via hiding）。它有严重的信任问题，因为它依赖下一跳来执行混淆过程。相反，Via 隐藏可以作为有状态代理中的本地实现选择，因此不再被记录在规范中。

- 在 RFC 2543 中，CANCEL 和 INVITE 事务是混在一起的。现在它们被分离。当用户发送一个 INVITE 然后发送一个 CANCEL 时，该 INVITE 事务仍正常终止。UAS 需要对原始 INVITE 请求以 487 响应作答。

- 类似地，CANCEL 和 BYE 事务曾被混在一起；RFC 2543 允许 UAS 在收到 BYE 时不对 INVITE 发送响应。此处不再允许。原始 INVITE 需要一个响应。

- 在 RFC 2543 中，UA 只需支持 UDP。在本 RFC 中，UA 需要同时支持 UDP 和 TCP。

- 在 RFC 2543 中，当出现多个挑战时，分叉代理只向上传递来自下游元素的一个挑战。在本 RFC 中，代理应收集所有挑战并把它们放入被转发的响应中。

- 在 Digest 凭据中，URI 需要被加引号；这在 RFC 2617 和 RFC 2069 中并不明确，两者在这方面都不一致。

- SDP 处理已被拆分到一份单独的规范 [13] 中，并被更完整地规定为一个实际经 SIP 隧道化的正式 offer/answer 交换过程。对于基准 SIP 实现，允许在 INVITE/200 或 200/ACK 中使用 SDP；RFC 2543 曾暗示可以在单个事务中于 INVITE、200 和 ACK 中使用它，但这未被很好地规定。更复杂的 SDP 用法在扩展中被允许。

- 新增对 URI 中和 Via 头字段中 IPv6 的完全支持。Via 中对 IPv6 的支持要求其头字段参数允许方括号和冒号字符。这些字符此前是不允许的。理论上这可能导致与较旧实现的互操作问题。不过我们已观察到，大多数实现在这些参数中接受任何非控制 ASCII 字符。

- DNS SRV 过程现在记录在一份单独的规范 [4] 中。该过程同时使用 SRV 和 NAPTR 资源记录，并且不再像 RFC 2543 所述那样跨 SRV 记录合并数据。

- 环路检测已变为可选，由强制使用 Max-Forwards 所替代。RFC 2543 中的环路检测过程有一个严重的缺陷，它会把"螺旋"报告为错误情形，而实际上并非如此。本规范中对可选的环路检测过程作了更完整、更正确的规定。

- 标签（tag）的使用现在是强制的（在 RFC 2543 中是可选的），因为它们现在是对话标识的基本构造单元。

- 新增 Supported 头字段，允许客户端向服务器表明支持哪些扩展，服务器可以在响应中应用这些扩展，并在响应中用 Require 表明其使用。

- 若干头字段的 BNF 中缺少扩展参数，现已补充。

- Route 和 Record-Route 的构造处理在 RFC 2543 中规定得很不充分，而且其做法也不正确。在本规范中它已被大幅重构（并大大简化），这可以说是最大的变化。对于不使用"预置路由"（即初始请求带有一组以某种方式从 Record-Route 之外获得的 Route 头字段值）的部署，仍然提供了向后兼容。在那些情形下，新机制不具互操作性。

- 在 RFC 2543 中，消息中的行可以用 CR、LF 或 CRLF 终止。本规范只允许 CRLF。

- 在 RFC 2543 中，Route 在 CANCEL 和 ACK 中的用法未被良好定义。现在已被明确规定：如果请求带有 Route 头字段，则其 CANCEL 或针对该请求的非 2xx 响应的 ACK 需要携带相同的 Route 头字段值。针对 2xx 响应的 ACK 使用从该 2xx 响应的 Record-Route 中学到的 Route 值。

- RFC 2543 允许在单个 UDP 数据包中包含多个请求。此用法已被移除。

- 已移除 Expires 头字段和参数中绝对时间的使用。它在时间未同步的网元中造成了互操作问题，而这种情况很常见。改用相对时间。

- Via 头字段值的 branch 参数现在是所有网元必须使用的。它现在起唯一事务标识符的作用。这避免了 RFC 2543 中复杂且充满缺陷的事务标识规则。在参数值中使用一个魔法 cookie 来判定前一跳是否已使该参数全局唯一，当不存在时比较会退回到旧规则。因此互操作性得以保证。

- 在 RFC 2543 中，关闭 TCP 连接被等同于 CANCEL。对于代理之间的 TCP 连接，这几乎无法实现（而且是错误的）。此规定已被取消，从而 TCP 连接状态与 SIP 处理之间不再有耦合。

- RFC 2543 对于在一个事务正在进行时 UA 能否向对端发起新事务未作说明。现在此处作了规定。对于非 INVITE 请求是允许的，对于 INVITE 则不允许。

- PGP 已被移除。它未被充分规定，且与更完整的 PGP MIME 不兼容。它已被 S/MIME 取代。

- 新增 "sips" URI 方案用于端到端 TLS。该方案与 RFC 2543 不向后兼容。收到其 Request-URI 中使用 SIPS URI 方案的请求的现有网元很可能会拒绝该请求。这实际上是一个特性：它确保对 SIPS URI 的呼叫只有在所有路径跳都能被保护时才会被交付。

- 新增了与 TLS 相关的安全特性，这些在篇幅更大、更完整的安全考量部分中描述。

- 在 RFC 2543 中，不要求代理向上游转发 101 到 199 的临时响应。此处已改为 MUST。这一点很重要，因为许多后续特性依赖 101 到 199 所有临时响应的交付。

- RFC 2543 中关于 503 响应码几乎未作说明。此后它在表明代理中的故障或过载情形方面获得了大量使用。这需要某种特殊处理。具体而言，收到 503 应触发一次联系 DNS SRV 查找结果中下一个网元的尝试。此外，代理只在特定条件下才把 503 响应向上游转发。

- RFC 2543 定义了一个 UA 认证服务器的机制，但未作充分规定。它已被移除。取而代之的是允许采用 RFC 2617 的相互认证过程。

- UA 在收到针对初始 INVITE 的 ACK 之前不能为某个呼叫发送 BYE。这在 RFC 2543 中是允许的，但会导致潜在的竞态条件。

- UA 或代理在获得针对某个请求的临时响应之前不能为该事务发送 CANCEL。这在 RFC 2543 中是允许的，但会导致潜在的竞态条件。

- 注册中的 action 参数已被废弃。它不足以用于任何有用的服务，并且在代理中应用应用处理时会引起冲突。

- RFC 2543 对多播有许多特殊情况。例如抑制某些响应、调整定时器等。多播现在扮演的角色更为有限，并且协议运行不受使用多播而非单播的影响。由此产生的限制已被记录。

- Basic 认证已被完全移除，其使用被禁止。

- 代理收到 6xx 时不再立即转发它。相反，它们立即 CANCEL 待处理的分支。这避免了可能导致 UAC 先收到 6xx 再收到 2xx 的潜在竞态条件。除该竞态条件外的所有情形下，结果都相同——该 6xx 被向上游转发。

- RFC 2543 未处理请求合并的问题。当某个请求在代理处分叉并在稍后于某个网元处重新汇合时，就会发生这种情况。合并的处理只在 UA 处进行，并且定义了除第一个请求外拒绝其余请求的过程。

<a id="sec-28.2"></a>

### 28.2 次要功能变化

- 新增 Alert-Info、Error-Info 和 Call-Info 头字段，用于可选的向用户呈现内容。

- 新增 Content-Language、Content-Disposition 和 MIME-Version 头字段。

- 新增"对撞处理"（glare handling）机制，以处理双方同时向对方发送 re-INVITE 的情形。它使用新的 491（Request Pending）错误码。

- 新增 In-Reply-To 和 Reply-To 头字段，以支持稍后回呼未接听的呼叫或消息。

- 新增 TLS 和 SCTP 作为合法的 SIP 传输。

- 此前描述了多种用于处理呼叫期间任何时候失败的机制；现在它们大体上被统一。发送 BYE 以终止。

- RFC 2543 规定 INVITE 响应在 TCP 上重传，但又指出实际上只有 2xx 需要。那是协议分层不充分的产物。随着此处定义了更一致的传输层，这不再是必需的。只有针对 INVITE 的 2xx 响应才在 TCP 上重传。

- 客户端和服务器事务状态机现在基于超时而非重传次数来驱动。这使状态机能够针对 TCP 和 UDP 被正确规定。

- Date 头字段被用于 REGISTER 响应中，为用户的日期自动配置提供一种简单手段。

- 允许注册服务器拒绝过期时间过短的注册。为此定义了 423 响应码和 Min-Expires。

<a id="sec-29"></a>

## 29 规范性引用

[1]  Handley, M. and V. Jacobson, "SDP: Session Description Protocol", RFC 2327, April 1998.

[2]  Bradner, S., "Key words for use in RFCs to Indicate Requirement Levels", BCP 14, RFC 2119, March 1997.

[3]  Resnick, P., "Internet Message Format", RFC 2822, April 2001.

[4]  Rosenberg, J. and H. Schulzrinne, "SIP: Locating SIP Servers", RFC 3263, June 2002.

[5]  Berners-Lee, T., Fielding, R. and L. Masinter, "Uniform Resource Identifiers (URI): Generic Syntax", RFC 2396, August 1998.

[6]  Chown, P., "Advanced Encryption Standard (AES) Ciphersuites for Transport Layer Security (TLS)", RFC 3268, June 2002.

[7]  Yergeau, F., "UTF-8, a transformation format of ISO 10646", RFC 2279, January 1998.

[8]  Fielding, R., Gettys, J., Mogul, J., Frystyk, H., Masinter, L., Leach, P. and T. Berners-Lee, "Hypertext Transfer Protocol --HTTP/1.1", RFC 2616, June 1999.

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

<a id="sec-30"></a>

## 30 参考性引用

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

<a id="sec-a-table-of-timer-values"></a>

## 定时器取值表

表 4 概括了本规范所使用的各种定时器的含义与默认值。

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

<a id="upd-RFC6026-8-11"></a>

> **【更新块 RFC6026-8.11】**
>
> - **依据**：RFC 6026 §8.11
> - **对象**：RFC 3261 表4 (A Table of Timer Values)
> - **类型**：补充 (新增 Timer L、Timer M)
> - **说明**：新增 INVITE 服务器事务 Accepted 状态的 Timer L 与客户端事务 Accepted 状态的 Timer M，均 64\*T1。
>
> ---
>
> **[向 Table 4 增补两行]**
>
> Timer L  64\*T1            Section 17.2.1       Wait time for
>
> ```text
> accepted INVITE
> request retransmits
> ```
>
> Timer M  64\*T1            Section 17.1.1       Wait time for
>
> ```text
> retransmission of
> 2xx to INVITE or
> additional 2xx from
> other branches of
> a forked INVITE
> ```

```text
Table 4: Summary of timers
```

<a id="sec-acknowledgments"></a>

## 致谢

我们希望感谢 IETF MMUSIC 和 SIP 工作组的成员提出的评论与建议。提供详细评论的有：Ofir Arkin、Brian Bidulock、Jim Buller、Neil Deason、Dave Devanathan、Keith Drage、Bill Fenner、Cedric Fluckiger、Yaron Goland、John Hearty、Bernie Hoeneisen、Jo Hornsby、Phil Hoffer、Christian Huitema、Hisham Khartabil、Jean Jervis、Gadi Karmi、Peter Kjellerstedt、Anders Kristensen、Jonathan Lennox、Gethin Liddell、Allison Mankin、William Marshall、Rohan Mahy、Keith Moore、Vern Paxson、Bob Penfield、Moshe J. Sambol、Chip Sharp、Igor Slepchin、Eric Tremblay 和 Rick Workman。

Brian Rosen 提供了汇编的 BNF。

Jean Mahoney 提供了技术写作协助。

本工作除其他外基于 [41,42]。

<a id="sec-authors-addresses"></a>

## 作者地址

作者地址按编辑、撰写者、以及 RFC 2543 原作者的顺序按字母排序列出。所有列出的作者都对本文件贡献了大量文本。

Jonathan Rosenberg dynamicsoft 72 Eagle Rock Ave East Hanover, NJ 07936 USA

EMail:  jdrosen@dynamicsoft.com

Henning Schulzrinne Dept. of Computer Science Columbia University 1214 Amsterdam Avenue New York, NY 10027 USA

EMail:  schulzrinne@cs.columbia.edu

Gonzalo Camarillo Ericsson Advanced Signalling Research Lab. FIN-02420 Jorvas Finland

EMail:  Gonzalo.Camarillo@ericsson.com

Alan Johnston WorldCom 100 South 4th Street St. Louis, MO 63102 USA

EMail:  alan.johnston@wcom.com Jon Peterson NeuStar, Inc 1800 Sutter Street, Suite 570 Concord, CA 94520 USA

EMail:  jon.peterson@neustar.com

Robert Sparks dynamicsoft, Inc. 5100 Tennyson Parkway Suite 1200 Plano, Texas 75024 USA

EMail:  rsparks@dynamicsoft.com

Mark Handley International Computer Science Institute 1947 Center St, Suite 600 Berkeley, CA 94704 USA

EMail:  mjh@icir.org

Eve Schooler AT&T Labs-Research 75 Willow Road Menlo Park, CA 94025 USA

EMail: schooler@research.att.com

<a id="sec-full-copyright-statement"></a>

## 完整版权声明

Copyright (C) The Internet Society (2002).  All Rights Reserved.

本文件及其译文可以被复制并提供给他人；可以准备、复制、发布和分发对本文件作评论或以其他方式解释它、或协助其实施的衍生作品，全部或部分，不受任何形式的限制，条件是上述版权声明和本段被包含在所有此类副本和衍生作品中。然而，本文件本身不得以任何方式被修改，例如删除版权声明或对 Internet Society 或其他 Internet 组织的引用，除非是为开发 Internet 标准之目的所必需（在此情形下必须遵循 Internet 标准过程中定义的版权程序），或者是按要求将其翻译为英语之外的语言。

上述授予的有限许可为永久性的，且不会被 Internet Society 或其继承者或受让人撤销。

本文件及其所含信息以"按现状（AS IS）"为基础提供，THE INTERNET SOCIETY AND THE INTERNET ENGINEERING TASK FORCE 不承担所有明示或暗示的保证，包括但不限于对使用本文件中的信息不侵犯任何权利的任何保证，以及对适销性或特定用途适用性的任何暗示保证。

<a id="sec-acknowledgement"></a>

## 致谢（Acknowledgement）

RFC Editor 职能的经费目前由 Internet Society 提供。

---

## 附录 U（本整合版追加）：更新 RFC 引入的新 SIP 要素汇总

### 新增/扩展方法

- SUBSCRIBE, NOTIFY — RFC 3265 / RFC 6665
(UPDATE, PRACK, MESSAGE 等非本清单更新 RFC 引入，此处不列)

### 新增头字段

- Event — RFC 3265 / RFC 6665 §8.2.1 ("o")
- Allow-Events — RFC 3265 / RFC 6665 §8.2.2 ("u")
- Subscription-State — RFC 3265 / RFC 6665 §8.2.3
- Max-Breadth — RFC 5393 §5.8
- Flow-Timer — RFC 5626 §11.1
(Identity / Identity-Info 由 RFC 4474 定义，RFC 4916 用于对话中段请求)

### 新增响应码

- 202 (Accepted) 仅历史保留；MUST NOT 再由 SUBSCRIBE/NOTIFY 生成 (RFC 6665)
- 430 (Flow Failed) — RFC 5626 §11.5
- 439 (First Hop Lacks Outbound Support) — RFC 5626 §11.6
- 440 (Max-Breadth Exceeded) — RFC 5393 §6.2
- 489 (Bad Event) — RFC 3265 / RFC 6665 §8.3.2
- 493 (Undecipherable) 已有；RFC 8591 修改其延迟解密时的使用 (SHOULD/MAY)

### 新增选项标签 (option-tag)

- from-change — RFC 4916
- outbound — RFC 5626 §11.4

### 新增头字段参数 / URI 参数 / 媒体特性标签

- +sip.instance (Contact 参数 / media feature tag) — RFC 5626 §11.7
- reg-id (Contact 参数) — RFC 5626 §11.2
- ob (URI 参数, Path) — RFC 5626 §11.3
- appearance (Alert-Info 参数) — RFC 7463 §7
- alert-param 扩展 (Alert-Info ABNF) — RFC 7463 §7

### 新增/更新定时器

- Timer L = 64*T1 (INVITE 服务器事务 Accepted 状态) — RFC 6026 §8.7
- Timer M = 64*T1 (INVITE 客户端事务 Accepted 状态) — RFC 6026 §8.4

### 新增 disposition 类型

- by-reference — RFC 5621 §9.4

### 新增注册表

- SIP Priority Header Field Values — RFC 6878 §2

### 弃用/作废要点

- MD5 摘要 (仅为兼容保留, NOT RECOMMENDED) RFC 8760
- TLS 1.0 / TLS 1.1 / DTLS 1.0 — RFC 8996 (最低 TLS 1.2)
- 202 (Accepted) 的 SUBSCRIBE 用法 — RFC 6665
- 隐式订阅、对话框复用 — RFC 6665 附录 B.20/B.21
- 对 non-INVITE 的 408 与非 100 临时响应 — RFC 4320
- DNS 证书中的通配符/后缀匹配 — RFC 5922 §7.2
- 用 Digest 认证推断连接上其它消息的认证 — RFC 5922 §8.1
- RFC 3261 §16.7 的 Record-Route TLS 改写段 RFC 5630 附录 A
- 强制回射原始 To/From URI — RFC 4916
