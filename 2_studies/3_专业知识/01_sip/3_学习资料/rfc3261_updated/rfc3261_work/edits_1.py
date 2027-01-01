# -*- coding: utf-8 -*-
from blk import E

EDITS_1 = [
    E("RFC6665-4.4.1", "RFC 6665 (作废 RFC 3265)", "§12.1 对话框的创建",
      "补充(修改对话框创建规则)",
      "RFC 3265 首次定义 SUBSCRIBE/NOTIFY；RFC 6665 取代 3265 并更新本规范。",
      r"""
[要点]
- RFC 3265 定义了 SUBSCRIBE/NOTIFY 方法与事件通知框架；RFC 6665 已使
  RFC 3265 作废 (Obsoletes)，并更新本规范以反映现行规则。
- RFC 6665 §4.4.1：SUBSCRIBE 是建立对话框的方法；SUBSCRIBE 与 NOTIFY
  均为 target-refresh 方法 (RFC 6665 附录 B.12)。首个 NOTIFY 到达时
  建立对话框 (dialog usage)。
- 附录 B.20：禁止隐式订阅 (不得通过非 SUBSCRIBE 方式创建订阅)；
  附录 B.21：废弃“对话框复用”，仅在 RFC 6665 §4.5.2 为后向兼容保留。
- RFC 6665 §4.2.2：NOTIFY 中 MUST 携带 "expires" 参数 (取代 3265 的
  SHOULD)；订阅由 Timer N 等在超时后移除 (见 RFC 6665 §4.1.2.4)。
- SUBSCRIBE/NOTIFY 不能建立会话，其对话用于传递事件状态。

[相关更新] 新增方法、头域与响应码见 §20 末尾 [RFC6665-8] 及 §21
            [RFC6665-8.3] 更新块。
""",
      "   state that is not dependent on the method."),

    E("RFC5621-3.2/4.2/8", "RFC 5621", "§7.4 消息体 (Bodies)",
      "补充(消息体处理细化)",
      "RFC 5621 规范 SIP 消息体编码、multipart 支持与 Content-Disposition 处理。",
      r"""
[要点]
- 消息体编码：二进制 body 使用 8-bit binary Content-Transfer-Encoding；
  不得依赖 base64/quoted-printable (RFC 5621 §3.2)。
- multipart 支持为强制要求：SIP UA MUST 能解析 multipart MIME 体 (含嵌套
  body part)，MUST 支持 multipart/mixed 与 multipart/alternative；
  multipart/related 等其它子类型为 OPTIONAL (§4.2)。未知 multipart 子类型
  默认按 multipart/mixed 处理。
- Content-Disposition 的 "handling" 参数取 optional/required，默认
  required；UAS 遇到未知 content type 或未知 disposition type 且
  handling=required 的 body part 时 MUST 返回 415 (§8.1、§8.4)。
- 默认 disposition 类型：application/sdp 为 "session"，其余为 "render"；
  对 multipart/mixed 建议使用 "render" (§8.2)；multipart/alternative
  的各层应使用相同 disposition 类型，接收方选最后一个能理解的 body part (§6)。
- 不支持 multipart/related 的 UA 按 multipart/mixed 处理各 body part (§7.3)。
- RFC 5621 §9.4 注册了 disposition 类型 "by-reference" (body 通过 URI 引用)。
""",
      "   indicator.)"),

    E("RFC5630-8.1.3.5", "RFC 5630 附录 A", "§8.1.3.5 第5段末句",
      "替换 (§8.1.3.5 第5段最后一句)",
      "收到 416 时，若原 Request-URI 为 SIPS，则不得自动重试。",
      r"""
[原文末句]
   The client SHOULD retry the request, this time, using a SIP URI.
[更新为]
   The client SHOULD retry the request, this time, using a SIP URI
   unless the original Request-URI used a SIPS scheme, in which case
   the client MUST NOT retry the request automatically.
""",
      "   server.  The client SHOULD retry the request, this time, using a SIP\n   URI."),

    E("RFC5630-10.2.1", "RFC 5630 附录 A", "§10.2.1 第5段",
      "替换 (§10.2.1 第5段)",
      "SIPS AOR 的注册，其所有 Contact 也必须是 SIPS URI (SHOULD → MUST)。",
      r"""
[更新后段落]
   If the Address of Record in the To header field of a REGISTER
   request is a SIPS URI, then the UAC MUST also include only SIPS
   URIs in any Contact header field value in the requests.

[说明] 原文为 "... then any Contact header field values in the request
      SHOULD also be SIPS URIs ..." 并附带关于非 SIPS URI 的补充说明；
      RFC 5630 将其收紧为 MUST，且不再允许该补充说明。
""",
      "   or SIP devices secured by protocols other than TLS."),

    E("RFC5626-4/6", "RFC 5626", "§10.2 注册 (Registration)",
      "补充(注册/流管理扩展)",
      "RFC 5626 定义 Outbound 机制：实例标识、reg-id、流绑定、保活与 430/439。",
      r"""
[要点]
- 绑定定义更新 (RFC 5626 §6)：Contact 中同时含 +sip.instance 与 reg-id 时，
  绑定 = AOR + instance-id + reg-id；注册商须保存 Contact URI、全部
  Contact 参数与 Path 值。
- UA 在 REGISTER 的 Supported 中携带 "outbound" (选项标签)；Contact 携带
  +sip.instance 媒体特性标签/参数与 reg-id 参数 (RFC 5626 §4.2)。
- 首跳不支持 outbound 时：若 REGISTER 含 reg-id 且 Supported 含 outbound，
  注册商回 439 (First Hop Lacks Outbound Support)；否则忽略 reg-id (§6)。
- 边缘代理通过 Path 首值中的 "ob" URI 参数识别请求来自支持 outbound 的流。
- 保活与故障检测 (§4.4)：CRLF (双 CRLF 作为 ping) 与 STUN 两种机制；
  代理侧保活 (§5.4)；失败时 TEARDOWN 并触发重注册/流恢复 (§4.5)。
- 头域 Flow-Timer (§11.1)：由支持 outbound 的服务器/代理在 2xx 响应中
  给出，指示 UA 发送保活的间隔。
- 新响应码 430 (Flow Failed) 与 439，新选项标签 "outbound"，新 Contact
  参数 reg-id、URI 参数 ob —— 见 §21 更新块 [RFC5626-11.5/11.6]。
""",
      "   or SIP devices secured by protocols other than TLS."),

    E("RFC4916-4.4", "RFC 4916", "§12.2.1.1 生成对话中段请求",
      "修改(弃用 To/From URI 强制映射)",
      "RFC 4916 将“未来将弃用”变为现行规则，并引入 from-change 选项标签。",
      r"""
[要点]
- 上述注记所“预期”的弃用已成为规范要求：对话中段请求及其响应中，不再
  强制把 To/From URI 固定为对话建立时的原始 URI；对话标识仍只使用 tag。
- 为兼容不能容忍 From URI 变化的旧 UA，定义选项标签 "from-change"；
  支持者在其 Supported 头域中携带它 (§3.2、§4.1)。
- 发送对话中段请求时，From URI 须按 RFC 4474 规则填写 (含匿名处理)；
  To URI 必须填写该对话“当前的 remote URI”，随 target refresh 更新，
  而不是固定在对话开始时 (§4.4.1)。
- 若发送了 From URI 已更改的请求，此后同一对话的所有请求都必须继续使用
  新的 From URI，除非身份再次改变；UA 必须准备好接收后续请求 To 中出现的
  新 URI，并在过渡期继续接受旧 URI (§4.4.1)。
- 收到对端 From URI 与之前不同的对话中段请求时：若回复 2xx，UA MUST 更新
  对话的 remote URI；若回复其它最终响应，MUST NOT 更新 (§4.4.2)。
- 连接身份通常通过对话内 UPDATE (或必要时 re-INVITE) 发送 (§4.2、§4.3)。
""",
      "      of the original To and From URI in mid-dialog requests will be\n      deprecated in a subsequent revision of this specification."),

    E("RFC6141-4.7", "RFC 6141", "§12.2.1.2 处理响应 (target refresh)",
      "替换 (target-refresh 响应处理)",
      "可靠 1xx/2xx 可刷新 remote target；不可靠 1xx 不得刷新；规则见 §4.7/§4.8/§4.9。",
      r"""
[更新后规则] (RFC 6141 §4.7；适用于所有 target-refresh 请求，不仅 re-INVITE)
   If a UA receives a reliable provisional response or a 2xx response
   to a target-refresh request, the UA MUST replace the dialog's remote
   target URI with the URI from the Contact header field in that
   response, if present.

   If a UA receives an unreliable provisional response to a target-
   refresh request, the UA MUST NOT refresh the dialog's remote target.

[补充]
- §4.4：UA 更新其 dialog's local target 应通过发送 target-refresh 请求；
  若收到错误响应，则对端未更新其 remote target。
- §4.8：若协议允许 UA 在需要刷新 local target 时发送 target-refresh 请求，
  UA MUST 用“请求”而不是“响应”来刷新 local target (避免响应/请求乱序竞态)；
  仅当此时无法发送 target-refresh 请求 (如不支持 UPDATE 的 re-INVITE UAS)
  才使用可靠 1xx/2xx 响应。
- §4.9：本节规则同样适用于初始 INVITE 建立的 early dialog；不可靠 1xx
  不能刷新 target (即使其 Contact 有更新)。
""",
      "   MUST replace the dialog's remote target URI with the URI from the\n   Contact header field in that response, if present."),

    E("RFC6141-4.6", "RFC 6141", "§12.2.2 UAS 行为 (target refresh)",
      "替换 (§12.2.2 中 target-refresh 规则)",
      "UAS 仅在发出可靠 1xx/2xx 或向新 target 发请求后才更新 remote target。",
      r"""
[更新后规则] (RFC 6141 §4.6)
   If the UA receives a target-refresh request that has been properly
   authenticated (see Section 26.2 of RFC 3261), the UA SHOULD generate
   a reliable provisional response or a 2xx response to the target-
   refresh request.  If generating such responses is not possible
   (e.g., the UA does not support reliable provisional responses and
   needs user input before generating a final response), the UA SHOULD
   send an in-dialog request to the remote UA using the new remote
   target (if the UA does not need to send a request for other reasons,
   the UAS can send an UPDATE request).  On sending a reliable
   provisional response or a 2xx response to the target-refresh
   request, or a request to the new remote target, the UA MUST replace
   the dialog's remote target URI with the URI from the Contact header
   field in the target-refresh request.

   If instead of sending a reliable provisional response or a 2xx
   response to the target-refresh request, or a request to the new
   target, the UA generates an error response to the target-refresh
   request, the UA MUST NOT update its dialog's remote target.

[说明] 因此 target-refresh 请求不是“原子”的：即使最终返回错误响应，
      remote target 也可能已被更新 (RFC 6141 §4.3)。
""",
      "   in that request, if present."),

    E("RFC6026-8.1", "RFC 6026 §8.1", "§13.3.1.4 第4段",
      "替换 (§13.3.1.4 第4段)",
      "2xx 的重传由 TU 而非 INVITE 服务器事务负责；服务器事务改入 Accepted 状态。",
      r"""
[更新后段落]
   Once the response has been constructed, it is passed to the INVITE
   server transaction.  In order to ensure reliable end-to-end
   transport of the response, it is necessary to periodically pass
   the response directly to the transport until the ACK arrives.  The
   2xx response is passed to the transport with an interval that
   starts at T1 seconds and doubles for each retransmission until it
   reaches T2 seconds (T1 and T2 are defined in Section 17).
   Response retransmissions cease when an ACK request for the
   response is received.  This is independent of whatever transport
   protocols are used to send the response.

[说明] 原文“INVITE 服务器事务在收到最终响应并交给传输层后即被销毁”的
      表述被删除；服务器事务现转入 "Accepted" 状态 (见 §17.2.1)。
""",
      "   protocols are used to send the response."),

    E("RFC6141-3/5", "RFC 6141", "§14.2 UAS 行为 (re-INVITE)",
      "补充 (re-INVITE 与 target-refresh 处理)",
      "已执行变更的 re-INVITE 应回 2xx；UA 丢失 Contact 时的恢复规则。",
      r"""
[§3.3 UAS 行为：何时给出成功/错误响应]
- 若 re-INVITE 请求的会话变更已被 (部分) 执行，UAS SHOULD 生成 2xx 成功
  响应，而不是错误响应；仅当请求的变更均未执行时，UAS 才返回错误响应。
- UAS 不得用错误响应“撤销”已经执行的改变；当部分变更已执行而其余被拒绝时，
  须通过后续 UPDATE 或 re-INVITE 使双方会话状态重新同步 (§3.4、§3.6、§3.7)。
- 注：这修改了“错误响应即表示未做任何改变”的原子性假设 (§12.2.2 的
  Atomicity 说明对 re-INVITE 需结合本节理解)。

[§3.8 取消 re-INVITE]
- 对 re-INVITE 的 CANCEL，若该 INVITE 请求的变更已部分执行，UAS 应返回 2xx
  而非 487 (Request Terminated)。

[§5.3-5.5 UA 丢失其 Contact (传输地址) 时]
- UAC 接受 re-INVITE 内的 target refresh 后，在生成对非 2xx 最终响应的 ACK
  时遇到传输/超时错误 MUST 忽略，并 SHOULD 发送新的 re-INVITE 以同步状态。
- UAS 接受 target refresh 并发出最终响应后始终未收到 ACK，若已收到 CSeq
  更高的新 re-INVITE，则 SHOULD NOT 终止对话。
- UAC 迁移后收不到响应时 SHOULD 发送 CANCEL 取消该 re-INVITE
  (使客户端事务终止)，并 SHOULD 发送新的 re-INVITE。
""",
      "   valid session description, and then send a BYE to terminate the\n   session."),
]
