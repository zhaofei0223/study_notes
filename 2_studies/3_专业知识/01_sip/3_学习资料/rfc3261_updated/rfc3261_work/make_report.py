# -*- coding: utf-8 -*-
import io, os, re, sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
from edits_1 import EDITS_1
from edits_2 import EDITS_2
from edits_3 import EDITS_3
from build import RFC_INFO

EDITS = {e.key: e for e in EDITS_1 + EDITS_2 + EDITS_3}

txt = io.open(os.path.join(BASE, "rfc3261-updated.txt"), encoding="utf-8").read()
banner = "以下为 RFC 3261 原文(已插入更新块)"
txt = txt[txt.index(banner):]
order = re.findall(r"^\s*=+ \[更新块 (.+?)\] =+\s*$", txt, flags=re.M)
order = [k for k in order if k in EDITS]

L = []
A = L.append
A("# RFC 3261 更新整合报告")
A("")
A("**对象**: RFC 3261 *SIP: Session Initiation Protocol* (June 2002) 及其 21 份更新 RFC  ")
A("**依据**: <https://www.rfc-editor.org/info/rfc3261/> 页面 \"Updated by\" 列表  ")
A("**产物**: `rfc3261-updated.txt`（正文内嵌 47 个更新块）、`rfc3261-updated.html`（阅读版）  ")
A("**生成日期**: 2027-01-01")
A("")
A("## 一、工作说明")
A("")
A("- 下载 RFC 3261 原文（`rfc3261.txt`，15,067 行）及 21 份更新 RFC（`updates/`）。")
A("- 逐份提取其中直接修改 RFC 3261 的条款（含 3853、4320、5393、5630 附录 A、5922 附录 A、5954、6026 §8、6141、6665、7462、8217、8760 等给出的“替换/修改后原文”）。")
A("- 将 47 个更新块插入 RFC 3261 对应章节处：替换/改写/删除类给出更新后文本并与原文并列，补充类给出新增规范规则；原文一行未删。")
A("- RFC 3265 已被 RFC 6665 作废，正文按现行 RFC 6665 的规则叙述，并在更新块中标注其历史关系。")
A("")
A("## 二、21 份更新 RFC 总表")
A("")
A("| # | RFC | 日期 | 标题 | 关系 | 影响的 RFC 3261 章节 | 核心变更 |")
A("|---|-----|------|------|------|----------------------|----------|")
for i, (num, date, title, rel, secs, summary) in enumerate(RFC_INFO, 1):
    A("| %d | RFC %s | %s | %s | %s | %s | %s |" % (i, num, date, title, rel, secs, summary))
A("")
A("> 注：RFC 3853、4320、5393、5630、5922、5954、6026、6141、6665、6878、7462、7463、8217、8591、8760、8898、8996 为 Standards Track / BCP；RFC 3265 已被 6665 取代。")
A("")
A("## 三、按 RFC 3261 章节顺序的更新索引")
A("")
A("| # | 更新块 | 依据 | 对象 | 类型 | 要点 |")
A("|---|--------|------|------|------|------|")
for i, k in enumerate(order, 1):
    e = EDITS[k]
    A("| %d | `%s` | %s | %s | %s | %s |" % (i, k, e.rfc.replace("|", "/"), e.target.replace("|", "/"),
                                             e.kind.replace("|", "/"), e.note.replace("\n", " ").replace("|", "/")))
A("")
A("## 四、重点变更解析")
A("")
A("### 1. INVITE 事务与 2xx 响应处理（RFC 6026 + RFC 4320）")
A("")
A("- 客户端与服务端 INVITE 事务均新增 **Accepted** 状态：2xx 不再由事务层重传/立即销毁事务，而由 TU 负责重传并进入 Accepted 状态等待 Timer M / Timer L（均 64*T1）。")
A("- 服务器事务收到 2xx 后不再转入 Terminated；Accepted 状态负责吸收 INVITE 重传。")
A("- 元素对无匹配客户端事务的响应 **MUST NOT 转发**（含迟到的 2xx）；事务有状态代理不再转发迟到的 non-INVITE 响应；服务器事务不可用时**丢弃**响应。")
A("- non-INVITE 事务：不得发送 100 以外的临时响应；UDP 上 Timer E 达到 T2 之前不得发 100，之后必须发 100；不得对 non-INVITE 发送 408。")
A("")
A("### 2. re-INVITE 与 target-refresh（RFC 6141 + RFC 4916）")
A("")
A("- 若 re-INVITE 请求的变更已被（部分）执行，UAS **SHOULD 返回 2xx** 而非错误响应；target-refresh 不再是“原子”操作（即使收到错误响应，remote target 也可能已更新）。")
A("- target-refresh 规则重写：UAC 收到可靠 1xx/2xx 才更新 remote target，收到不可靠 1xx 不得更新；UAS 仅在发出可靠 1xx/2xx 或向新 target 发出请求后才更新 remote target。")
A("- UA 丢失 Contact 时：忽略对非 2xx 最终响应 ACK 的传输/超时错误并发送新 re-INVITE；UAS 未收到 ACK 但收到更高 CSeq 的 re-INVITE 时不得终止对话；UAC SHOULD 发 CANCEL 再发新 re-INVITE。")
A("- RFC 4916 正式弃用“对话中段请求必须回射原始 To/From URI”的旧约定，引入 `from-change` 选项标签，并规定收到 From URI 变化的请求时仅在回复 2xx 时更新 remote URI。")
A("")
A("### 3. 安全：TLS、域名证书、SIPS 与 S/MIME（RFC 8996 / 5922 / 5630 / 3853 / 8591）")
A("")
A("- **TLS 版本**（RFC 8996）：TLS 1.0 与 1.1 的协商被禁止，最低要求 TLS 1.2（推荐 1.3），不得版本回退；DTLS 最低 1.2。")
A("- **域名证书**（RFC 5922）：身份只能取自 subjectAltName（仅 `sip` URI 的 host 部分，或 DNS 名；CN 仅作兼容回退）；按 DNS 名整串比较，**禁止通配符与后缀匹配**；证书身份不含 AUS 域时客户端必须立即关闭连接。§26.3.1 的证书主题要求由“规范主机名”改为“其所负责的 SIP 域名”。")
A("- **SIPS**（RFC 5630）：语义明确为“从 UAC 到 Request-URI 所标识资源的**每一跳**均用 TLS”；附录 A 还对 §8.1.3.5、§10.2.1、§16.7、§19.1、§20.43、§26.2.2、§26.4.4、§27.2 作逐条缺陷修订。")
A("- **S/MIME**（RFC 3853 / 8591）：SIP 的 S/MIME 必选算法改为 RSA 签名 + SHA1 摘要 + AES（128 位必选，192/256 位 SHOULD），3DES/DH/DSS 不再强制；SIP MESSAGE 场景改为**先签名后加密**（SignedData 位于 AuthEnvelopedData 内），延迟解密时允许先回 2xx，493 仅在立即解密失败时 SHOULD 返回。")
A("")
A("### 4. 注册与连接管理（RFC 5626 Outbound）")
A("")
A("`+sip.instance` + `reg-id` 共同标识一条流绑定；`ob` URI 参数标识支持 outbound 的首跳；新增 CRLF/STUN 保活、流恢复、`Flow-Timer` 头域以及 430 / 439 响应码与 `outbound` 选项标签。")
A("")
A("### 5. 认证（RFC 8760 + RFC 8898）")
A("")
A("- Digest：引用由 RFC 2617 改为 RFC 7616，支持注册表中任意算法（含 SHA-256、SHA-512/256 及其 -sess 变体），MD5 仅作兼容；qop 成为必发参数（默认 auth）；`request-digest` 与 `algorithm` 的 ABNF 相应放宽。")
A("- 多挑战：同一 realm 的多个 Digest 挑战须使用不同算法并按偏好排序，UAC 用最靠前的受支持算法；同一 realm 出现不同认证方案（如 Bearer）时按本地策略选一种。分叉代理聚合挑战时须保持顺序。")
A("")
A("### 6. 扩展与修正")
A("")
A("- **事件通知**（RFC 6665，取代 3265）：SUBSCRIBE/NOTIFY 为对话建立与 target-refresh 方法；新增 Event / Allow-Events / Subscription-State；489 (Bad Event)；202 弃用；禁止隐式订阅与对话复用；NOTIFY 必须携带 expires。")
A("- **分叉放大防护**（RFC 5393）：forking 代理强制做基于 Via branch 第二部分的循环检测；新增 Max-Breadth 头域与 440。")
A("- **消息体**（RFC 5621）：强制支持 multipart/mixed 与 multipart/alternative；`handling` 参数与 415 规则细化；注册 `by-reference` disposition。")
A("- **Alert-Info**（RFC 7462 / 7463）：可用于任何非 100 临时响应；代理可增删该头域或其值；新增 `appearance` 参数及 URN 语义。")
A("- **Priority**（RFC 6878）：为取值建立 IANA 注册表 (IETF Review)。")
A("- **name-addr**（RFC 8217）：凡语法允许 `(name-addr / addr-spec)` 的头域，值含逗号/分号/问号时都不得使用 addr-spec。")
A("- **IPv6 ABNF 与 URI 比较**（RFC 5954）：IPv6address/IPv4address 改用 RFC 3986 规则（hexpart/hexseq/hex4 作废）；含 IP 文本表示的 host 按二进制等价比较，并新增等价示例。")
A("")
A("## 五、更新强度统计")
A("")
from collections import Counter
c = Counter()
for e in EDITS.values():
    t = e.kind.split(" ")[0]
    c[t] += 1
A("按类型：" + "，".join("%s %d 个" % (k, v) for k, v in c.most_common()))
A("")
A("## 六、交付物")
A("")
A("| 文件 | 说明 |")
A("|------|------|")
A("| `rfc3261.txt` | RFC 3261 原始文本（下载自 rfc-editor.org） |")
A("| `rfc3261-updated.txt` | **整合版正文**：原文 + 47 个更新块的纯文本 |")
A("| `rfc3261-updated.html` | 阅读版：更新块高亮、索引可跳转、支持深浅色 |")
A("| `RFC3261更新整合报告.md` | 本报告 |")
A("| `updates/rfc*.txt` | 21 份更新 RFC 原始文本 |")
A("| `rfc3261_work/` 内脚本 | 可复现的解析、插入、校验与渲染脚本 |")
A("")
A("> 免责说明：本整合版为非官方阅读/实现参考。对规范的解释与合规性判断，请以 RFC Editor 发布的各 RFC 原文及 IETF 后续文档为准。")
A("")

io.open(os.path.join(BASE, "..", "RFC3261更新整合报告.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L))
print("report written, chars:", len("\n".join(L)))
