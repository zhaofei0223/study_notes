# -*- coding: utf-8 -*-
from blk import E

EDITS_3 = [
    E("RFC5630-19.1", "RFC 5630 附录 A", "§19.1 末段 (SIPS URI 语义)",
      "改写 (§19.1 最后一段)",
      "SIPS 语义改为“UAC 到目标资源之间每一跳均使用 TLS”。",
      r"""
[更新后段落] (原文最后一段改写为)
   A SIPS URI specifies that the resource be contacted securely.  This
   means, in particular, that TLS is to be used on each hop between the
   UAC and the resource identified by the target SIPS URI.  Any
   resources described by a SIP URI (...)  ; 其余内容保留原文

[对比] 原文为 "TLS is to be used between the UAC and the domain that
      owns the URI.  From there, secure communications are used to reach
      the user..."，现改为逐跳 TLS 的表述。
""",
      "   desired to communicate with that resource securely."),

    E("RFC5954-4.2", "RFC 5954 §4.2", "§19.1.4 URI 比较规则",
      "修改 (比较规则) + 新增示例",
      "含 IP 地址文本表示的 host，按二进制等价判定；并给出等价 URI 示例。",
      r"""
[修改 §19.1.4 项目符号: "For two URIs to be equal, ..."]
原文:
   o  For two URIs to be equal, the user, password, host, and port
      components must match.
更新为:
   o  For two URIs to be equal, the user, password, host, and port
      components must match.  If the host component contains a textual
      representation of IP addresses, then the representation of those
      IP addresses may vary.  If so, the host components are considered
      to match if the different textual representations yield the same
      binary IP address.

[在 §19.1.4 示例列表中加入以下等价示例]
   The following URIs are equivalent because the underlying binary
   representation of the IP addresses are the same although their
   textual representations vary:

      sip:bob@[::ffff:192.0.2.128]
      sip:bob@[::ffff:c000:280]

      sip:bob@[2001:db8::9:1]
      sip:bob@[2001:db8::9:01]

      sip:bob@[0:0:0:0:0:FFFF:129.144.52.38]
      sip:bob@[::FFFF:129.144.52.38]

[附] RFC 5954 §5：实现 SHOULD 按 RFC 5952 生成 IPv6 地址的规范文本表示。
""",
      "         components must match."),

    E("RFC8217-3", "RFC 8217 §3", "§20 引言 (name-addr 约束)",
      "替换 (§20 引言中『The Contact, From, and To...』段)",
      "把 name-addr 约束泛化为：凡语法允许 (name-addr / addr-spec) 的头域均适用。",
      r"""
[替换 §20 引言中的段落]
原文:
   The Contact, From, and To header fields contain a URI.  If the URI
   contains a comma, question mark or semicolon, the URI MUST be
   enclosed in angle brackets (< and >).  Any URI parameters are
   contained within these brackets.  If the URI is not enclosed in
   angle brackets, any semicolon-delimited parameters are header-
   parameters, not URI parameters.

更新为:
   When constructing the value of any SIP header field whose grammar
   allows choosing between name-addr and addr-spec, such as those that
   use the form '(name-addr / addr-spec)', the addr-spec form MUST NOT
   be used if its value would contain a comma, semicolon, or question
   mark.

   When a URI appears in such a header field, any URI parameters MUST
   be contained within angle brackets (< and >).  If the URI is not
   enclosed in angle brackets, any semicolon-delimited parameters are
   header-parameters, not URI parameters.

   The header fields defined in this specification that allow this
   choice are "To", "From", "Contact", and "Reply-To".

[说明] 该约束同时适用于语法中使用 (name-addr / addr-spec) 的扩展头域
(RFC 8217 §4 更新了 RFC 3325、3515、3892、4508、5002、5318、5360、5502)。
""",
      "   not URI parameters."),

    E("RFC6665-8", "RFC 6665 §8 (取代 RFC 3265 §4)", "§20 末尾 (新增方法、头域与 ABNF)",
      "补充 (事件通知扩展要素)",
      "SUBSCRIBE/NOTIFY 方法，Event / Allow-Events / Subscription-State 头域及 ABNF。",
      r"""
[新增方法] (§8.1)
   SUBSCRIBEm        = %x53.55.42.53.43.52.49.42.45 ; SUBSCRIBE in caps
   NOTIFYm           = %x4E.4F.54.49.46.59         ; NOTIFY in caps
   extension-method  = SUBSCRIBEm / NOTIFYm / token
- SUBSCRIBE：请求在稍后时间异步通知某事件或事件集；方法名大小写敏感。
- NOTIFY：向已订阅节点通知事件发生及其细节。
- 二者均属于对话框建立/target-refresh 方法（见 §12.1 更新块）。

[新增头域] (§8.2)
   Event             =  ( "Event" / "o" ) HCOLON event-type
                        *( SEMI event-param )
   event-type        =  event-package *( "." event-template )
   event-package     =  token-nodot
   event-template    =  token-nodot
   token-nodot       =  1*( alphanum / "-" / "!" / "%" / "*"
                            / "_" / "+" / "`" / "'" / "~" )
   ; "id" 参数已弃用，仅为向后兼容保留
   event-param       =  generic-param / ( "id" EQUAL token )

   Allow-Events      =  ( "Allow-Events" / "u" ) HCOLON event-type
                        *(COMMA event-type)

   Subscription-State   = "Subscription-State" HCOLON substate-value
                          *( SEMI subexp-params )
   substate-value   = "active" / "pending" / "terminated"
                      / extension-substate
   extension-substate = token
   subexp-params    =   ("reason" EQUAL event-reason-value)
                      / ("expires" EQUAL delta-seconds)
                      / ("retry-after" EQUAL delta-seconds)
                      / generic-param
   event-reason-value   =   "deactivated"
                          / "probation"
                          / "rejected"
                          / "timeout"
                          / "giveup"
                          / "noresource"
                          / "invariant"
                          / event-reason-extension
   event-reason-extension = token

[使用约束]
- Event 仅用于 SUBSCRIBE/NOTIFY 及显式引用它的请求；MUST NOT 出现在其他请求
  或任何响应中；每个 Event 头域只允许一个 event type (§8.2.1)。
- Allow-Events 可用于任何请求或响应 (§8.2.2)。
- Subscription-State 仅用于 NOTIFY (§8.2.3)。
- 头域紧凑形式："o" = Event，"u" = Allow-Events。

[表 2/表 3 增补行] RFC 3265/6665 在 SIP 头域总表中加入：
   Allow-Events、Event、Subscription-State；方法总表中加入 SUBSCRIBE、NOTIFY。
""",
      '21 Response Codes', where="before"),

    E("RFC7462-4.1/4.2", "RFC 7462 §4.1, §4.2", "§20.4 Alert-Info",
      "替换 (首段) + 补充",
      "Alert-Info 可用于任意非 100 临时响应；代理可增删该头域或其值。",
      r"""
[替换 §20.4 第1段]
   When present in an INVITE request, the Alert-Info header field
   specifies an alternative ring tone to the User Agent Server (UAS).
   When present in a non-100 provisional response, the Alert-Info header
   field specifies an alternative ringback tone to the UAC.  A typical
   usage is for a proxy to insert this header field to provide a
   distinctive ring feature.

[补充 §4.2]
   A SIP proxy MAY add or remove an Alert-Info header field, and it MAY
   add or remove Alert-Info header field values, in a SIP request or a
   non-100 provisional response.

[说明] 原文仅允许 Alert-Info 出现在 INVITE 请求与 180 (Ringing) 响应中；
RFC 7462 将其扩展到任何非 100 的临时响应 (如 181、182、183)。
RFC 7462 另行定义了一组 urn:alert:* URN 用于告警语义。
""",
      "   to insert this header field to provide a distinctive ring feature."),

    E("RFC7463-7", "RFC 7463 §7", "§20.4 Alert-Info (appearance 参数)",
      "补充 (新增 appearance 参数)",
      "Alert-Info 增加 appearance 参数以承载共享外观号；代理可修改/删除该头域。",
      r"""
[新增 ABNF] RFC 7463 §7 对 alert-param 的扩展：
   alert-param      =  LAQUOT absoluteURI RAQUOT *( SEMI
                          (generic-param / appearance-param) )
   appearance-param = "appearance" EQUAL 1*DIGIT

[要点]
- 代理可在 INVITE 的 Alert-Info 中插入 appearance 参数以指示该对话的
  外观号；同一 Alert-Info 头域中 MUST NOT 出现多于一个 appearance 参数。
- 若无需特殊铃声，SHOULD 用 urn:alert:service:normal 指示普通振铃。
- 若 INVITE 被转发到组外，SHOULD 移除 appearance 参数。
- 示例:  Alert-Info: <urn:alert:service:normal>;appearance=1
- RFC 7463 亦承认代理可以修改或删除 Alert-Info 头域/其值 (与 RFC 7462 一致)。
""",
      "      Alert-Info: <http://www.example.com/sounds/moo.wav>"),

    E("RFC6878-2", "RFC 6878 §2", "§20.26 Priority",
      "补充 (IANA 注册表)",
      "为 Priority 头域建立取值注册表 (non-urgent/normal/urgent/emergency)，注册策略 IETF Review。",
      r"""
[补充] RFC 6878 在 "Session Initiation Protocol (SIP) Parameters" 下新增
"Priority Header Field Values" 子注册表，初始值：
   non-urgent | RFC 3261
   normal     | RFC 3261
   urgent     | RFC 3261
   emergency  | RFC 3261
注册策略为 IETF Review (RFC 5226)。该 RFC 未修改 §20.26 的规范文本，
仅将“additional values can be defined elsewhere”落到注册表管理。
""",
      "      Priority: emergency"),

    E("RFC5630-20.43", "RFC 5630 附录 A", "§20.43 Warning (第3段)",
      "改写 (措辞)",
      "警告描述对象由 session description 改为 SIP；390→380；miscellaneous warnings→miscellaneous SIP-related warnings。",
      r"""
[改写 §20.43 第3段中的措辞]
- 首句 "the session description" 替换为 "SIP"；
- 该段中的 "390" 替换为 "380"；
- "miscellaneous warnings" 替换为 "miscellaneous SIP-related warnings"。
[改写后关键句]
   These warnings describe failures induced by SIP.  ...
   380 through 399 are miscellaneous SIP-related warnings that do not
   fall into one of the above categories.
""",
      '20.44 WWW-Authenticate', where="before"),

    E("RFC6665-8.3", "RFC 6665 §8.3", "§21 响应码",
      "补充 (489 Bad Event；202 弃用)",
      "新增 489 (Bad Event)；202 (Accepted) 仅保留历史定义、不得再由 SUBSCRIBE/NOTIFY 生成。",
      r"""
[新增 489 (Bad Event) — Client-Error]
   The 489 (Bad Event) response is used to indicate that the server did
   not understand the event package specified in an "Event" header
   field.

[202 (Accepted) 的历史化 (RFC 6665 §8.3.1)]
- 202 仅为历史原因保留在 Success 类别定义中。
- 实现 MUST 将收到的 202 视为与 200 相同；MUST NOT 对 SUBSCRIBE 或
  NOTIFY 请求生成 202 响应 (用 200 等成功响应替代)。
- RFC 3265 曾规定 202 的用法；RFC 6665 已取消其特定语义。
""",
      '22 Usage of HTTP Authentication', where="before"),

    E("RFC5626-11.5/11.6", "RFC 5626 §11.5, §11.6", "§21 响应码",
      "补充 (430, 439)",
      "新增 430 (Flow Failed) 与 439 (First Hop Lacks Outbound Support)。",
      r"""
[新增 430 (Flow Failed)] — 由边缘代理/注册商在对某条流使用失败时返回，
指示该流已失败；客户端据此触发流恢复/重注册 (RFC 5626 §11.5)。
[新增 439 (First Hop Lacks Outbound Support)] — registrar 发现首跳(Path 首值)
不支持 outbound 时，对携带 reg-id 且 Supported: outbound 的 REGISTER 返回
(RFC 5626 §11.6)。
""",
      '22 Usage of HTTP Authentication', where="before"),

    E("RFC5393-6.2", "RFC 5393 §6.2", "§21 响应码",
      "补充 (440 Max-Breadth Exceeded)",
      "新增 440 (Max-Breadth Exceeded) 与 Max-Breadth 机制配套。",
      r"""
[新增 440 (Max-Breadth Exceeded)] — 当代理没有足够的 Max-Breadth 额度完成
期望的并行分叉时返回给上游 (RFC 5393 §5、§6.2)。Max-Breadth 头域 ABNF：
   Max-Breadth = "Max-Breadth" HCOLON 1*DIGIT
""",
      '22 Usage of HTTP Authentication', where="before"),

    E("RFC8760-2.3/2.4", "RFC 8760 §2.3-§2.5", "§22.2 用户到用户认证",
      "补充 (多挑战与算法选择)",
      "UAS 可按偏好给出多个(同 realm)不同算法的挑战；UAC 选最靠前的受支持项；分叉代理聚合时保持顺序。",
      r"""
[UAS 行为 (RFC 8760 §2.3)]
- UAS MAY 在 401/407 中携带多个 WWW-Authenticate/Proxy-Authenticate 头域，
  以提供最合适的可用算法。
- 若用多个头域挑战同一 realm，每个头域 MUST 使用不同的摘要算法；UAS 须按
  其偏好顺序排列 (最偏好者在最上)；UAS 不能假定 UAC 一定使用最上面的算法。

[UAC 行为 (§2.4)]
- 收到同一 realm 的多个挑战时，UAC SHOULD 使用其支持的最上面的头域
  (除非本地策略另有规定)；MUST 忽略任何不理解的挑战。
- 收到含不同 realm 的多个 WWW-Authenticate 的 401 时，SHOULD 按最上面
  头域之 realm 的凭据重试 (除非本地策略另有规定)。
- 若无法响应任何挑战，SHOULD 放弃该请求 (除非本地策略另有规定)。

[分叉 (§2.5)]
- 分叉代理须把各分支返回的所有 WWW-Authenticate/Proxy-Authenticate 值
  聚合到给 UAC 的单一响应中；对来自同一上游代理的多个头域 MUST 保持其顺序。
""",
      "   when sending an updated request."),

    E("RFC8898-2.1.1", "RFC 8898 §2.1.1", "§22.2 / §22.3 (多认证方案)",
      "补充 (同一 realm 多种认证方案)",
      "收到同一 realm 的多种 scheme 挑战时，UAC 按本地策略选择一个支持的方案提供凭据。",
      r"""
[补充] RFC 8898 在 §22 的认证框架上新增 "Bearer" 认证方案 (基于 OAuth 2.0 /
OpenID Connect)，并更新 UAC 对多挑战的响应：
   If the UAC receives a 401/407 response with multiple WWW-Authenticate/
   Proxy-Authenticate header fields, providing challenges using different
   authentication schemes for the same realm, the UAC provides credentials
   for one of the schemes that it supports, based on local policy.

[注] RFC 8760 处理的是“同一 realm、同一 Digest 方案、不同算法”的多挑战；
RFC 8898 处理“同一 realm、不同认证方案”的多挑战。详细的跨方案选择流程
当时尚未标准化，由本地策略决定。
""",
      "   =================== [结束更新块 RFC8760-2.3/2.4] ==================="),

    E("RFC8760-2.6/2.7", "RFC 8760 §2.1, §2.2, §2.6, §2.7", "§22.4 Digest 认证方案",
      "修改 (参考文档、算法、条目与 ABNF)",
      "以 RFC 7616 取代 RFC 2617；支持 SHA-256/512-256 等注册算法；qop 必发；更新 ABNF。",
      r"""
[总体] RFC 8760 更新 §22.4：
- §22.4 引用的 Digest 规范由 RFC 2617 替换为 RFC 7616 (RFC 2617 已作废)。
- 摘要算法不再限于 MD5：可使用 IANA "Hash Algorithms for HTTP Digest
  Authentication" 注册表中的任何算法；新增 SHA-256 与 SHA-512/256
  (含 -sess 变体)。MD5 仅为向后兼容保留，其使用 NOT RECOMMENDED。
- 摘要值表示：SHA-256 / SHA-512-256 的 digest 为 64 个十六进制字符
  (§2.2)。

[扩展后的 ABNF (§2.7)]
   request-digest = LDQUOT *LHEX RDQUOT
     ; 十六进制位数由所用算法的输出长度决定，最少 32；UAC 尚未收到挑战时
     ; 允许空值 (空字符串)。
   algorithm = "algorithm" EQUAL ( "MD5" / "MD5-sess" / "SHA-256" /
                "SHA-256-sess" / "SHA-512-256" / "SHA-512-256-sess" / token )

[§22.4 条目 1、7、8 的语义修改 (§2.6)]
 1. 挑战中的 URI 为 Request-URI (不再是 SIP-URI / SIPS-URI 二选一)：
       URI = Request-URI ; as defined in RFC 3261, Section 25
 2. "uri" 参数仍 MUST 加引号；digest-uri-value = Request-URI。
 3. UAS MUST 检查 Authorization/Proxy-Authorization 中的 Request-URI 是否
    对应其愿意接受转发或直接请求的用户；两者不等价时 MAY 仍接受。
 4. A2 计算：消息体为空时 H(entity-body) = <algorithm>("")；
    如 SHA-256("") = e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855。
 5. qop：UAS MUST 在 WWW-Authenticate / Proxy-Authenticate 中发送 qop 参数；
    UAC MUST 在随后的 Authorization 中发送 qop；未携带时默认值为 "auth"；
    为兼容 RFC 3261 实现，接收方可容忍缺少 qop。
 6. Authentication-Info 头域的使用继续被允许。
""",
      '23 S/MIME', where="before"),

    E("RFC8591-4.3/7.3", "RFC 8591 §4.3, §7.3", "§23.2 S/MIME 密钥交换",
      "修改/补充 (MESSAGE 场景)",
      "MESSAGE 中先签名后加密；延迟解密时可先回 2xx，密码错误证书时 SHOULD 回 493。",
      r"""
[修改 §23.2 的“先加密后签名”建议 (§4.3)]
原文: 发送签名且加密的数据时，UAC SHOULD 把 EnvelopedData 封装在 SignedData
      中 (即先加密再签名)。
更新: 通过 SIP MESSAGE 发送签名且加密的用户内容时，发送方 UA MUST 先对消息
      签名，再加密 (即把 SignedData 封装在 AuthEnvelopedData 中)。
      为互操作，接收方 SHOULD 接受按任一顺序签名/加密的消息。

[补充 §7.3]
- 对不支持的媒体类型 (handling 参数为 required)，接收方 MUST 回 415
  (RFC 8591 同时更新 RFC 3428 §11.3)。
- §23.2 要求“收到用错证书加密的 S/MIME 体时 MUST 回 493 (Undecipherable) 并
  SHOULD 附上有效证书”。RFC 8591 修改为：UAS 在立即尝试解密并确认用错证书时
  SHOULD 回 493；若延迟解密 (如消息存储/存储转发场景)，MAY 先回 2xx。
""",
      "   SignedData message."),

    E("RFC3853-3", "RFC 3853 §3", "§23.3 第5个 bullet",
      "替换 (S/MIME 密码套件要求)",
      "强制算法由 SHA1/3DES 改为 RSA 签名+SHA1 摘要+AES 加密 (128 位必选)。",
      r"""
[替换 §23.3 第5个 bullet]
原文:
   o  S/MIME implementations MUST at a minimum support SHA1 as a digital
      signature algorithm, and 3DES as an encryption algorithm.  All
      other signature and encryption algorithms MAY be supported.
      Implementations can negotiate support for these algorithms with
      the "SMIMECapabilities" attribute.
更新为:
   S/MIME implementations MUST at a minimum support RSA as a digital
   signature algorithm and SHA1 as a digest algorithm [5], and AES as an
   encryption algorithm (as specified in [4]).  For key transport, S/MIME
   implementations MUST support RSA key transport as specified in
   Section 4.2.1 of [5].  S/MIME implementations of AES MUST support
   128-bit AES keys, and SHOULD support 192 and 256-bit keys.  Note that
   the S/MIME specification [8] mandates support for 3DES as an
   encryption algorithm, DH for key encryption and DSS as a signature
   algorithm.  In the SIP profile of S/MIME, support for 3DES, DH and
   DSS is RECOMMENDED but not required.  All other signature and
   encryption algorithms MAY be supported.  Implementations can
   negotiate support for algorithms with the "SMIMECapabilities"
   attribute.

[补充] Since SIP is 8-bit clean, all implementations MUST use 8-bit
binary Content-Transfer-Encoding for S/MIME in SIP.  Implementations MAY
also be able to receive base-64 Content-Transfer-Encoding.
""",
      "         algorithms with the \"SMIMECapabilities\" attribute."),

    E("RFC5954-4.1", "RFC 5954 §4.1", "§25 ABNF (IPv4address / IPv6address)",
      "替换 (IPv6 ABNF 引用 RFC 3986)",
      "RFC 3261 的 IPv6address/IPv4address 规则有歧义，改用 RFC 3986 规则；hexpart/hexseq/hex4 作废。",
      r"""
[替换 §25 中以下规则]
RFC 3261 原规则 (不得再使用):
   IPv4address    =  1*3DIGIT "." 1*3DIGIT "." 1*3DIGIT "." 1*3DIGIT
   IPv6reference  =  "[" IPv6address "]"
   IPv6address    =  hexpart [ ":" IPv4address ]
   hexpart        =  hexseq / hexseq "::" [ hexseq ] / "::" [ hexseq ]
   hexseq         =  hex4 *( ":" hex4)
   hex4           =  1*4HEXDIG

改用 RFC 3986 (Appendix A) 的规则:
   IPv6address   =                             6( h16 ":" ) ls32
                 /                       "::" 5( h16 ":" ) ls32
                 / [               h16 ] "::" 4( h16 ":" ) ls32
                 / [ *1( h16 ":" ) h16 ] "::" 3( h16 ":" ) ls32
                 / [ *2( h16 ":" ) h16 ] "::" 2( h16 ":" ) ls32
                 / [ *3( h16 ":" ) h16 ] "::"    h16 ":"   ls32
                 / [ *4( h16 ":" ) h16 ] "::"              ls32
                 / [ *5( h16 ":" ) h16 ] "::"              h16
                 / [ *6( h16 ":" ) h16 ] "::"
   h16           = 1*4HEXDIG
   ls32          = ( h16 ":" h16 ) / IPv4address
   IPv4address   = dec-octet "." dec-octet "." dec-octet "." dec-octet
   dec-octet     = DIGIT                 ; 0-9
                 / %x31-39 DIGIT         ; 10-99
                 / "1" 2DIGIT            ; 100-199
                 / "2" %x30-34 DIGIT     ; 200-249
                 / "25" %x30-35          ; 250-255

[要求] §25 中的 <IPv6address> 与 <IPv4address> 规则 MUST NOT 再使用，
改用 RFC 3986 的同名规则；<hexpart>、<hexseq>、<hex4> 已作废 MUST NOT 使用。
副作用：形如 sip:bob@444.555.666.777 的语法有效但语义无效的 URI 不再合法。
""",
      "IPv4address    =  1*3DIGIT \".\" 1*3DIGIT \".\" 1*3DIGIT \".\" 1*3DIGIT\nIPv6reference  =  \"[\" IPv6address \"]\"\nIPv6address    =  hexpart [ \":\" IPv4address ]\nhexpart        =  hexseq / hexseq \"::\" [ hexseq ] / \"::\" [ hexseq ]\nhexseq         =  hex4 *( \":\" hex4)\nhex4           =  1*4HEXDIG"),

    E("RFC8996-1.1/4/5", "RFC 8996 §1.1, §4, §5", "§26.2.1 传输与网络层安全",
      "补充 (TLS 版本要求更新)",
      "TLS 1.0/1.1、DTLS 1.0 弃用：TLS MUST NOT 使用 1.0/1.1，最低 TLS 1.2；禁止回退。",
      r"""
[补充] RFC 8996 更新了本规范中对 TLS 1.0 (RFC 2246) 的规范性引用：
- TLS 1.0 MUST NOT be used；不得协商 TLS 1.0 (任何版本均不得回退到 1.0)。
- TLS 1.1 MUST NOT be used；不得协商 TLS 1.1。
- 最低协议版本提升为 TLS 1.2，推荐 TLS 1.3 (RFC 8446)；DTLS 最低 1.2。
- 收到协议版本 {03,01} 或 {03,02} 的 Hello 消息须以 protocol_version
  alert 响应并关闭连接 (RFC 8996 §4、§5)。
- 本文档中涉及 (D)TLS 1.0/1.1 的引用、密码套件建议与兼容性说明均按此更新。
""",
      "   Implementers MAY also support any other ciphersuite."),

    E("RFC5630-26.2.2", "RFC 5630 附录 A", "§26.2.2 第2段",
      "改写 (SIPS 逐跳语义)",
      "SIPS 在每一跳均要求 TLS，直到到达 Request-URI 所标识的资源。",
      r"""
[改写 §26.2.2 第2段为]
   (...)  When used as the Request-URI of a request, the SIPS scheme
   signifies that each hop over which the request is forwarded, until
   the request reaches the resource identified by the Request-URI, is
   secured with TLS.  When used by the originator of a request (as
   would be the case if they employed a SIPS URI as the address-of-
   record of the target), SIPS dictates that the entire request path
   to the target domain be so secured.
""",
      "   entire request path to the target domain be so secured."),

    E("RFC5922-A.2.1", "RFC 5922 附录 A.2.1", "§26.3.1 证书主题要求",
      "替换 (句子)",
      "服务器证书主题应包含其所负责的 SIP 域名称，而非仅规范主机名。",
      r"""
[替换 §26.3.1 中的句子]
原文:
   Proxy servers, redirect servers, and registrars SHOULD possess a
   site certificate whose subject corresponds to their canonical
   hostname.
更新为:
   Proxy servers, redirect servers, registrars, and any other server
   that is authoritative for some SIP purpose in a given domain SHOULD
   possess a certificate whose subjects include the name of that SIP
   domain.
""",
      "   servers, and registrars SHOULD possess a site certificate whose"),

    E("RFC5922-7", "RFC 5922 §4-§7", "§26.3.1 之后 (域名证书认证)",
      "补充 (TLS 域名证书认证规则)",
      "从证书提取 SIP 域身份(仅 subjectAltName 的 URI/DNS，CN 仅回退)、按 DNS 名整串比较、禁止通配符/后缀匹配。",
      r"""
[补充：RFC 5922 的 TLS 域名证书认证规则 (应作为新的子节并入安全考虑)]
1) 身份提取 (§7.1)：从证书 subjectAltName 中仅接受两类 SIP 域身份：
   - URI：scheme 不是 "sip" 则不接受；含 userpart ('@') 则不接受 (标识用户
     而非域)；不含 userinfo 的 sip URI 取其 host 部分为域身份。
   - DNS：仅当不存在上述 sip URI 身份时，才接受 DNS 名。
   - 仅当证书中不含 subjectAltName 时，才 MAY 检查 Subject CN；CN 为合法
     DNS 名时可作为向后兼容的身份。
2) 身份比较 (§7.2)：仅比较 DNS 名部分，忽略 scheme/参数；按 DNS 大小写
   不敏感比较，并按 RFC 5280 §7.2 处理 IDN；必须整串匹配：
   - MUST NOT 后缀匹配 (foo.example.com ≠ example.com)；
   - MUST NOT 通配符匹配 (*.example.com 仅匹配字面 "*.example.com")。
3) 客户端 (§7.3)：用 SIP AOS 的域部分 (经 RFC 3263 解析得到的原始域) 与
   服务器证书中的 SIP 域身份比较；无匹配则服务器未认证，客户端 MUST 立即
   关闭连接。
4) 服务端 (§7.4)：被动接受 TLS 连接，从客户端证书提取域身份集合，按本地
   策略 (如白名单) 做授权；客户端未出示证书则 MUST NOT 视为已认证。
5) 代理 (§7.5)、注册商 (§7.6)、重定向服务器 (§7.7) 分别按 UAC/UAS 规则执行；
   虚拟主机 (多域共用证书/SNI) 见 §7.8。
6) §8.1：SHOULD NOT 以一条消息的 Digest 认证结果推断同一连接/对端上其他
   消息的认证；连接对端的域认证应使用 TLS + 上述证书规则。
""",
      "   =================== [结束更新块 RFC5922-A.2.1] ==================="),

    E("RFC5630-26.4.4", "RFC 5630 附录 A", "§26.4.4 SIPS URI",
      "改写/删除 (多处)",
      "SIPS 逐跳 TLS 语义下的限制说明更新；删除第4段等。",
      r"""
[改写 §26.4.4 第1段为]
   Actually using TLS on every segment of a request path entails that
   the terminating UAS is reachable over TLS (by registering with a
   SIPS URI as a contact address).  The SIPS scheme implies transitive
   trust.  Obviously, there is nothing that prevents proxies from
   cheating.  Thus, SIPS cannot guarantee that TLS usage will be truly
   respected end-to-end on each segment of a request path.  Note that
   since many UAs will not accept incoming TLS connections, even those
   UAs that do support TLS will be required to maintain persistent TLS
   connections as described in the TLS limitations section above in
   order to receive requests over TLS as a UAS.

[§26.4.4 第3段首句改为]
   Ensuring that TLS will be used for all of the request segments up
   to the target UAS is somewhat complex.

[删除 §26.4.4 第4段]
   ("Location services are not required to provide a SIPS binding ..."
    整段删除)

[§26.4.4 第5段末句改为]
   S/MIME or, preferably, RFC 4474 may also be used by the originating
   UAC to help ensure that the original form of the To header field is
   carried end-to-end.
""",
      '27 IANA Considerations', where="before"),

    E("RFC5630-27.2", "RFC 5630 附录 A", "§27.2 Warn-Codes",
      "改写 (措辞)",
      "删除 SDP 限定语；390→380；miscellaneous warnings→miscellaneous SIP-related warnings。",
      r"""
[§27.2 三处修改]
- 第3段：删除短语 "when the failure of the transaction results from a
  Session Description Protocol (SDP) (RFC 2327 [1]) problem"。
- 第5段："390" 替换为 "380"；"miscellaneous warnings" 替换为
  "miscellaneous SIP-related warnings"。
""",
      '27.3 Header Field Names', where="before"),

    E("RFC6026-8.11", "RFC 6026 §8.11", "表4 (A Table of Timer Values)",
      "补充 (新增 Timer L、Timer M)",
      "新增 INVITE 服务器事务 Accepted 状态的 Timer L 与客户端事务 Accepted 状态的 Timer M，均 64*T1。",
      r"""
[向 Table 4 增补两行]
Timer L  64*T1            Section 17.2.1       Wait time for
                                               accepted INVITE
                                               request retransmits
Timer M  64*T1            Section 17.1.1       Wait time for
                                               retransmission of
                                               2xx to INVITE or
                                               additional 2xx from
                                               other branches of
                                               a forked INVITE
""",
      "         0s for TCP/SCTP                       response retransmits"),
]
