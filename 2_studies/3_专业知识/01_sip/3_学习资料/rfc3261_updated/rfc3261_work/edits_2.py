# -*- coding: utf-8 -*-
from blk import E
from figs import fig_between

_UPD = r"C:/zhaofTools/temprary/rfc3261_work/updates/rfc6026.txt"


def _fig5():
    return ["", "[RFC 6026 §8.4 新 Figure 5：INVITE client transaction]"] + fig_between(
        _UPD, "Replace Figure 5 with:", "Figure 5: INVITE client transaction")


def _fig7():
    return ["", "[RFC 6026 §8.6 新 Figure 7：INVITE server transaction]"] + fig_between(
        _UPD, "Replace Figure 7 with:", "Figure 7: INVITE server transaction")


EDITS_2 = [
    E("RFC5393-4.2.2", "RFC 5393 §4.2.2", "§16.3 第4项 (Loop Detection)",
      "替换 (§16.3 第4项)",
      "对forking代理强制循环检测；按 Via branch 第二部分区分 loop 与 spiral。",
      r"""
[替换 §16.3 第4项 "Optional Loop Detection check"]
   4.  Loop-Detection Check

   Proxies required to perform loop detection by RFC 5393 MUST perform
   the following loop-detection test before forwarding a request.  Each
   Via header field value in the request whose sent-by value matches a
   value placed into previous requests by this proxy MUST be inspected
   for the "second part" defined in Section 4.2.1 of RFC 5393.  This
   second part will not be present if the message was not forked when
   that Via header field value was added.  If the second field is
   present, the proxy MUST perform the second-part calculation described
   in Section 4.2.1 of RFC 5393 on this request and compare the result
   to the value from the Via header field.  If these values are equal,
   the request has looped and the proxy MUST reject the request with a
   482 (Loop Detected) response.  If the values differ, the request is
   spiraling and processing continues to the next step.

[RFC 5393 §4.1 强化要求]
   When a SIP proxy forks a particular request to more than one
   location, it MUST ensure that request is not looping through this
   proxy.  It is RECOMMENDED that proxies meet this requirement by
   performing the loop-detection steps defined in RFC 5393.
   仅向单一位置转发的代理 MAY (而非 MUST) 执行循环检测。
""",
      "      return a 482 (Loop Detected) response."),

    E("RFC5393-4.2.1", "RFC 5393 §4.2.1", "§16.6 第8项 (Add a Via header field value)",
      "替换 (§16.6 第8项)",
      "branch 值分为两部分：第二部分取决于影响路由处理的字段，用于循环检测。",
      r"""
[替换 §16.6 第8项 "Add a Via header field value"]
   8.  Add a Via Header Field Value

   The proxy MUST insert a Via header field value into the copy before
   the existing Via header field values.  The construction of this value
   follows the same guidelines of Section 8.1.1.7.  This implies that
   the proxy will compute its own branch parameter, which will be
   globally unique for that branch, and will contain the requisite magic
   cookie.  Note that following only the guidelines in Section 8.1.1.7
   will result in a branch parameter that will be different for
   different instances of a spiraled or looped request through a proxy.

   Proxies required to perform loop detection by RFC 5393 have an
   additional constraint on the value they place in the Via header
   field.  Such proxies SHOULD create a branch value separable into two
   parts in any implementation-dependent way.

   The remainder of this section's description assumes the existence of
   these two parts.  If a proxy chooses to employ some other mechanism,
   it is the implementer's responsibility to verify that the detection
   properties defined by the requirements placed on these two parts are
   achieved.

   The first part of the branch value MUST satisfy the constraints of
   Section 8.1.1.7.  The second part is used to perform loop detection
   and distinguish loops from spirals.

   This second part MUST vary with any field used by the location
   service logic in determining where to retarget or forward this
   request.  This is necessary to distinguish looped requests from
   spirals by allowing the proxy to recognize if none of the values
   affecting the processing of the request have changed.  Hence, the
   second part MUST depend at least on the received Request-URI and any
   Route header field values used when processing the received request.
   Implementers need to take care to include all fields used by the
   location service logic in that particular implementation.

   This second part MUST NOT vary with the request method.  CANCEL and
   non-200 ACK requests MUST have the same branch parameter value as the
   corresponding request they cancel or acknowledge.  This branch
   parameter value is used in correlating those requests at the server
   handling them (see Sections 17.2.3 and 9.2).

[附注] RFC 5393 另定义 Max-Breadth 头域与 440 (Max-Breadth Exceeded)
      响应，见 §20/§21 更新块。
""",
      "         handling them (see Sections 17.2.3 and 9.2)."),

    E("RFC6026-8.2", "RFC 6026 §8.2", "§16.7 第1、2段",
      "替换 (§16.7 第1、2段)",
      "无匹配客户端事务的响应不得再被转发(含迟到的 2xx)。",
      r"""
[替换 §16.7 第1、2段]
   When a response is received by an element, it first tries to
   locate a client transaction (Section 17.1.3) matching the
   response.  If a transaction is found, the response is handed to
   the client transaction.  If none is found, the element MUST NOT
   forward the response.

[说明] 原文要求无匹配事务时按 stateless proxy 转发，并称这有利于“迟到
      2xx”的转发；RFC 6026 反转为 MUST NOT 转发 (安全考虑：防伪造 strays)。
""",
      "   following processing MUST take place:"),

    E("RFC4320-4.2", "RFC 4320 §4.2", "§16.7 (non-INVITE 响应处理)",
      "补充 (禁止转发迟到 non-INVITE 响应)",
      "transaction-stateful 代理转发 non-INVITE 响应前须有未终止的匹配事务。",
      r"""
[补充]
   A transaction-stateful SIP proxy MUST NOT send any response to a
   non-INVITE request unless it has a matching server transaction that
   is not in the Terminated state.  As a consequence, this proxy will
   not forward any "late" non-INVITE responses (RFC 4320 §4.2).

[关联] RFC 6026 §7.3 将同一原则推广到所有响应：事务有状态代理收到响应时
      须将其事务标识与现存事务状态机比对，无匹配者 MUST NOT 转发。
""",
      "   following processing MUST take place:"),

    E("RFC6026-8.3", "RFC 6026 §8.3", "§16.7 第9项第1段",
      "替换 (句子)",
      "服务器事务不可用时应丢弃响应，而非无状态转发。",
      r"""
[替换 §16.7 第9项第1段中的句子]
原文:
   If the server transaction is no longer available to handle the
   transmission, the element MUST forward the response statelessly by
   sending it to the server transport.
更新为:
   If the server transaction is no longer available to handle the
   transmission, the response is simply discarded.
""",
      "         from the proxy."),

    E("RFC5630-16.7", "RFC 5630 附录 A", "§16.7 第8项 Record-Route",
      "删除 (第二段)",
      "删除按入/出向 TLS 改写 Record-Route URI 的段落。",
      r"""
[删除段落] RFC 5630 附录 A 规定：删除 §16.7 中描述 Record-Route 的
第二段，即下列按入/出向是否使用 TLS 改写 Record-Route URI 的要求：
   If the proxy received the request over TLS, and sent it out over a
   non-TLS connection, the proxy MUST rewrite the URI in the Record-
   Route header field to be a SIPS URI.  If the proxy received the
   request over a non-TLS connection, and sent it out over TLS, the
   proxy MUST rewrite the URI in the Record-Route header field to be a
   SIP URI.
""",
      "         over TLS, the proxy MUST rewrite the URI in the Record-Route\n         header field to be a SIP URI."),

    E("RFC6026-8.4", "RFC 6026 §8.4", "§17.1.1.2 (INVITE client transaction)",
      "替换 (§17.1.1.2 从第7段至本节末尾 + Figure 5)",
      "新增 Accepted 状态与 Timer M；2xx 不再使客户端事务立即终止。",
      r"""
[替换 §17.1.1.2 第7段(以 "When in either" 开头)至本节末尾]
   When in either the "Calling" or "Proceeding" states, reception of a
   response with status code from 300-699 MUST cause the client
   transaction to transition to "Completed".  The client transaction
   MUST pass the received response up to the TU, and the client
   transaction MUST generate an ACK request, even if the transport is
   reliable (guidelines for constructing the ACK from the response
   are given in Section 17.1.1.3), and then pass the ACK to the
   transport layer for transmission.  The ACK MUST be sent to the
   same address, port, and transport to which the original request
   was sent.

   The client transaction MUST start Timer D when it enters the
   "Completed" state for any reason, with a value of at least 32
   seconds for unreliable transports, and a value of zero seconds for
   reliable transports.  Timer D reflects the amount of time that the
   server transaction can remain in the "Completed" state when
   unreliable transports are used.  This is equal to Timer H in the
   INVITE server transaction, whose default is 64*T1, and is also
   equal to the time a UAS core will wait for an ACK once it sends a
   2xx response.  However, the client transaction does not know the
   value of T1 in use by the server transaction or any downstream UAS
   cores, so an absolute minimum of 32 s is used instead of basing
   Timer D on T1.

   Any retransmissions of a response with status code 300-699 that
   are received while in the "Completed" state MUST cause the ACK to
   be re-passed to the transport layer for retransmission, but the
   newly received response MUST NOT be passed up to the TU.

   A retransmission of the response is defined as any response that
   would match the same client transaction based on the rules of
   Section 17.1.3.

   If Timer D fires while the client transaction is in the
   "Completed" state, the client transaction MUST move to the
   "Terminated" state.

   When a 2xx response is received while in either the "Calling" or
   "Proceeding" states, the client transaction MUST transition to the
   "Accepted" state, and Timer M MUST be started with a value of
   64*T1.  The 2xx response MUST be passed up to the TU.  The client
   transaction MUST NOT generate an ACK to the 2xx response -- its
   handling is delegated to the TU.  A UAC core will send an ACK to
   the 2xx response using a new transaction.  A proxy core will
   always forward the 2xx response upstream.

   The purpose of the "Accepted" state is to allow the client
   transaction to continue to exist to receive, and pass to the TU,
   any retransmissions of the 2xx response and any additional 2xx
   responses from other branches of the INVITE if it forked
   downstream.  Timer M reflects the amount of time that the
   transaction user will wait for such messages.

   Any 2xx responses that match this client transaction and that are
   received while in the "Accepted" state MUST be passed up to the
   TU.  The client transaction MUST NOT generate an ACK to the 2xx
   response.  The client transaction takes no further action.

   If Timer M fires while the client transaction is in the "Accepted"
   state, the client transaction MUST move to the "Terminated" state.

   The client transaction MUST be destroyed the instant it enters the
   "Terminated" state.
""",
      "17.1.1.3 Construction of the ACK Request", where="before", extra=[_fig5]),

    E("RFC6026-8.5", "RFC 6026 §8.5", "§17.2.1 第4段",
      "替换 (§17.2.1 第4段)",
      "TU 递交 2xx 后服务器事务进入 Accepted 状态(而非 Terminated)。",
      r"""
[替换 §17.2.1 第4段]
   If, while in the "Proceeding" state, the TU passes a 2xx response
   to the server transaction, the server transaction MUST pass this
   response to the transport layer for transmission.  It is not
   retransmitted by the server transaction; retransmissions of 2xx
   responses are handled by the TU.  The server transaction MUST then
   transition to the "Accepted" state.
""",
      "   transition to the \"Terminated\" state."),

    E("RFC6026-8.6/8.7", "RFC 6026 §8.6, §8.7", "§17.2.1 末尾 (Figure 7 与末段)",
      "替换 (§17.2.1 末段 + Figure 7)",
      "Accepted 状态吸收 INVITE 重传；Timer L = 64*T1。",
      r"""
[替换 §17.2.1 末段 (以 "Once the transaction" 开头)]
   The purpose of the "Accepted" state is to absorb retransmissions
   of an accepted INVITE request.  Any such retransmissions are
   absorbed entirely within the server transaction.  They are not
   passed up to the TU since any downstream UAS cores that accepted
   the request have taken responsibility for reliability and will
   already retransmit their 2xx responses if necessary.

   While in the "Accepted" state, if the TU passes a 2xx response,
   the server transaction MUST pass the response to the transport
   layer for transmission.

   When the INVITE server transaction enters the "Accepted" state,
   Timer L MUST be set to fire in 64*T1 for all transports.  This
   value matches both Timer B in the next upstream client state
   machine (the amount of time the previous hop will wait for a
   response when no provisionals have been sent) and the amount of
   time this (or any downstream) UAS core might be retransmitting the
   2xx while waiting for an ACK.  If an ACK is received while the
   INVITE server transaction is in the "Accepted" state, then the ACK
   must be passed up to the TU.  If Timer L fires while the INVITE
   server transaction is in the "Accepted" state, the transaction
   MUST transition to the "Terminated" state.

   Once the transaction is in the "Terminated" state, it MUST be
   destroyed immediately.
""",
      "17.2.2 Non-INVITE Server Transaction", where="before", extra=[_fig7]),

    E("RFC4320-4.1", "RFC 4320 §4.1", "§17.2.2 (non-INVITE server transaction)",
      "补充 (non-INVITE 事务的临时响应与 408)",
      "禁止对 non-INVITE 发送非 100 临时响应；UDP 上 Timer E 到 T2 前不得发 100；禁止对 non-INVITE 回 408。",
      r"""
[补充 §17.2.2：RFC 4320 §4.1/§4.2 的规范性更新]
- 除 100 外，SIP 元素 MUST NOT 对 non-INVITE 请求发送任何临时响应
  (Status-Code != 100)。
- 在不可靠传输 (如 UDP) 上，SIP 元素 MUST NOT 在“客户端事务 Timer E 被重置为
  T2 所需的时间”之前对 non-INVITE 请求回 100。
- 在可靠传输上，SIP 元素 MAY 在任何时候对 non-INVITE 请求回 100。
- 无论传输类型，若在“Timer E 重置为 T2 所需时间”之后仍未响应，SIP 元素
  MUST 对该 non-INVITE 请求回 100 (以便对端区分“慢”与“不可达”)。
- transaction-stateful 的 SIP 元素 MUST NOT 对 non-INVITE 请求发送 408
  (Request Timeout)。因此，若不能在事务超时前响应，则不发送任何最终响应。
""",
      "17.2.3 Matching Requests to Server Transactions", where="before"),

    E("RFC6026-8.8", "RFC 6026 §8.8", "§17.2.4 第2段",
      "替换 (§17.2.4 第2段)",
      "传输失败时服务器事务 MUST 保持当前状态，而非转入 Terminated。",
      r"""
[替换 §17.2.4 第2段]
   First, the procedures in [4] are followed, which attempt to
   deliver the response to a backup.  If those should all fail, based
   on the definition of failure in [4], the server transaction SHOULD
   inform the TU that a failure has occurred, and MUST remain in the
   current state.
""",
      "   the TU that a failure has occurred, and SHOULD transition to the\n   terminated state."),

    E("RFC6026-8.9", "RFC 6026 §8.9", "§18.1.2 第2段",
      "替换 (§18.1.2 第2段)",
      "无匹配事务的响应，除 stateless proxy 外一律静默丢弃。",
      r"""
[替换 §18.1.2 第2段]
   The client transport uses the matching procedures of Section
   17.1.3 to attempt to match the response to an existing
   transaction.  If there is a match, the response MUST be passed to
   that transaction.  Otherwise, any element other than a stateless
   proxy MUST silently discard the response.
""",
      "   forward them, while a UA will discard, for example)."),

    E("RFC6026-8.10", "RFC 6026 §8.10", "§18.2.1 末段",
      "替换 (§18.2.1 末段)",
      "无匹配服务器事务时由 core 决定是否新建，不再自动丢弃式转交。",
      r"""
[替换 §18.2.1 末段]
   Next, the server transport attempts to match the request to a
   server transaction.  It does so using the matching rules described
   in Section 17.2.3.  If a matching server transaction is found, the
   request is passed to that transaction for processing.  If no match
   is found, the request is passed to the core, which may decide to
   construct a new server transaction for that request.
""",
      "   passed to the UAS core, where it is processed."),
]
