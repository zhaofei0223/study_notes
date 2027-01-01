# -*- coding: utf-8 -*-
import io, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blk import render_block
from edits_1 import EDITS_1
from edits_2 import EDITS_2
from edits_3 import EDITS_3

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "orig", "rfc3261.txt")
OUT = os.path.join(BASE, "rfc3261-updated.txt")

RFC_INFO = [
    ("3265", "2002-06", "SIP-Specific Event Notification",
     "已被 RFC 6665 作废；在 RFC 3261 之后最早的事件通知扩展",
     "§12.1, §20, §21",
     "定义 SUBSCRIBE/NOTIFY、Event/Allow-Events/Subscription-State、202、489 等"),
    ("3853", "2004-07", "S/MIME AES Requirement for SIP",
     "更新", "§23.3",
     "S/MIME 必选算法由 SHA1+3DES 改为 RSA 签名 + SHA1 摘要 + AES 加密"),
    ("4320", "2006-01", "Actions Addressing Identified Issues with SIP Non-INVITE Transaction",
     "更新", "§16.7, §17.2.2, §21",
     "禁止 non-INVITE 非 100 临时响应与 408；禁止转发迟到 non-INVITE 响应"),
    ("4916", "2007-06", "Connected Identity in SIP",
     "更新", "§12.2.1.1, §12.2.2",
     "弃用 To/From URI 强制映射；新增 from-change 选项标签；中段请求身份更新"),
    ("5393", "2008-12", "Addressing an Amplification Vulnerability in SIP Forking Proxies",
     "更新", "§16.3, §16.6, §20, §21",
     "forking 代理强制循环检测(branch 双段)、Max-Breadth 机制、440"),
    ("5621", "2009-09", "Message Body Handling in SIP",
     "更新", "§7.4, §8.2.3",
     "强制 multipart 支持、Content-Disposition handling 参数、by-reference"),
    ("5626", "2009-10", "Managing Client-Initiated Connections (SIP Outbound)",
     "更新", "§10.2, §18, §20, §21",
     "reg-id/+sip.instance/ob、流保活与恢复、Flow-Timer、430/439"),
    ("5630", "2009-10", "The Use of the SIPS URI Scheme in SIP",
     "更新", "§8.1.3.5, §10.2.1, §16.7, §19.1, §20.43, §26.2.2, §26.4.4, §27.2",
     "SIPS 逐跳 TLS 语义重述 + 附录 A 的 RFC 3261 缺陷修订"),
    ("5922", "2010-06", "Domain Certificates in SIP",
     "更新", "§26.3.1, §26.4.3",
     "TLS 域名证书身份提取/比较规则，禁止通配符与后缀匹配"),
    ("5954", "2010-08", "Essential Correction for IPv6 ABNF and URI Comparison in RFC 3261",
     "更新", "§19.1.4, §25",
     "IPv6/IPv4 ABNF 改用 RFC 3986；含 IP 文本的 URI 按二进制等价比较"),
    ("6026", "2010-09", "Correct Transaction Handling for 2xx Responses to SIP INVITE Requests",
     "更新", "§13.3.1.4, §16.7, §17.1.1.2, §17.2.1, §17.2.4, §18.1.2, §18.2.1, 表4",
     "新增 Accepted 状态与 Timer L/M；禁止转发 stray 响应"),
    ("6141", "2011-03", "Re-INVITE and Target-Refresh Request Handling in SIP",
     "更新", "§9.2, §12.2.1.2, §12.2.2, §14.2",
     "已执行变更的 re-INVITE 应回 2xx；target-refresh 非原子性；丢 Contact 恢复"),
    ("6665", "2012-07", "SIP-Specific Event Notification",
     "作废 RFC 3265，并更新 RFC 3261、4660", "§12.1, §20, §21",
     "事件通知现行规则；202 弃用、489、NOTIFY 必带 expires、SUBSCRIBE/NOTIFY 为 target-refresh"),
    ("6878", "2013-03", "IANA Registry for the SIP \"Priority\" Header Field",
     "更新(仅行政/IANA)", "§20.26, §27",
     "建立 Priority 取值注册表 (IETF Review)"),
    ("7462", "2015-03", "URNs for the Alert-Info Header Field of SIP",
     "更新", "§20.4",
     "Alert-Info 可用于任何非 100 临时响应；代理可增删该头域/其值；urn:alert"),
    ("7463", "2015-03", "Shared Appearances of a SIP Address of Record (AOR)",
     "更新", "§20.4",
     "Alert-Info 增加 appearance 参数 (共享外观/桥接外观)"),
    ("8217", "2017-08", "Clarifications for When to Use the name-addr Production in SIP Messages",
     "更新", "§20 引言",
     "name-addr 约束泛化到所有 (name-addr / addr-spec) 头域"),
    ("8591", "2019-04", "SIP-Based Messaging with S/MIME",
     "更新", "§23.2, §23.3",
     "MESSAGE 中先签名后加密；延迟解密可先回 2xx；493 处理"),
    ("8760", "2020-03", "The Session Initiation Protocol (SIP) Digest Access Authentication Scheme",
     "更新", "§22.2, §22.3, §22.4",
     "以 RFC 7616 取代 RFC 2617；支持 SHA-256/512-256；qop 必发；ABNF 更新"),
    ("8898", "2020-09", "Third-Party Token-Based Authentication and Authorization for SIP",
     "更新", "§22.2, §22.3, §22.4",
     "Bearer 方案；同一 realm 多认证方案挑战时按本地策略选一种"),
    ("8996", "2021-03", "Deprecating TLS 1.0 and TLS 1.1",
     "更新(BCP 195)", "§26.2.1, §26.2.2, §26.3, §26.4.3",
     "TLS 1.0/1.1 MUST NOT 使用；最低 TLS 1.2；禁止版本回退"),
]

APPENDIX = r"""
================================================================================
附录 U (本整合版追加): 更新 RFC 引入的新 SIP 要素汇总
================================================================================

[新增/扩展方法]
  SUBSCRIBE, NOTIFY                       RFC 3265 / RFC 6665
  (UPDATE, PRACK, MESSAGE 等非本清单更新 RFC 引入，此处不列)

[新增头域]
  Event                                   RFC 3265 / RFC 6665 §8.2.1 ("o")
  Allow-Events                            RFC 3265 / RFC 6665 §8.2.2 ("u")
  Subscription-State                      RFC 3265 / RFC 6665 §8.2.3
  Max-Breadth                             RFC 5393 §5.8
  Flow-Timer                              RFC 5626 §11.1
  (Identity / Identity-Info 由 RFC 4474 定义，RFC 4916 用于对话中段请求)

[新增响应码]
  202 (Accepted)   仅历史保留；MUST NOT 再由 SUBSCRIBE/NOTIFY 生成 (RFC 6665)
  430 (Flow Failed)                        RFC 5626 §11.5
  439 (First Hop Lacks Outbound Support)   RFC 5626 §11.6
  440 (Max-Breadth Exceeded)               RFC 5393 §6.2
  489 (Bad Event)                          RFC 3265 / RFC 6665 §8.3.2
  493 (Undecipherable)  已有；RFC 8591 修改其延迟解密时的使用 (SHOULD/MAY)

[新增选项标签 (option-tag)]
  from-change                             RFC 4916
  outbound                                RFC 5626 §11.4

[新增头域参数 / URI 参数 / 媒体特性标签]
  +sip.instance (Contact 参数 / media feature tag)   RFC 5626 §11.7
  reg-id (Contact 参数)                              RFC 5626 §11.2
  ob (URI 参数, Path)                                RFC 5626 §11.3
  appearance (Alert-Info 参数)                       RFC 7463 §7
  alert-param 扩展 (Alert-Info ABNF)                 RFC 7463 §7

[新增/更新定时器]
  Timer L = 64*T1  (INVITE 服务器事务 Accepted 状态)  RFC 6026 §8.7
  Timer M = 64*T1  (INVITE 客户端事务 Accepted 状态)  RFC 6026 §8.4

[新增 disposition 类型]
  by-reference                            RFC 5621 §9.4

[新增注册表]
  SIP Priority Header Field Values         RFC 6878 §2

[弃用/作废要点]
  MD5 摘要 (仅为兼容保留, NOT RECOMMENDED) RFC 8760
  TLS 1.0 / TLS 1.1 / DTLS 1.0             RFC 8996 (最低 TLS 1.2)
  202 (Accepted) 的 SUBSCRIBE 用法         RFC 6665
  隐式订阅、对话框复用                     RFC 6665 附录 B.20/B.21
  对 non-INVITE 的 408 与非 100 临时响应   RFC 4320
  DNS 证书中的通配符/后缀匹配              RFC 5922 §7.2
  用 Digest 认证推断连接上其它消息的认证    RFC 5922 §8.1
  RFC 3261 §16.7 的 Record-Route TLS 改写段 RFC 5630 附录 A
  强制回射原始 To/From URI                 RFC 4916

================================================================================
"""


def front_matter():
    L = []
    A = L.append
    A("=" * 80)
    A("                    RFC 3261 整合更新版 (Consolidated Edition)")
    A("         SIP: Session Initiation Protocol — 合入 21 份 Update RFC 的修改")
    A("=" * 80)
    A("")
    A("源文档   : RFC 3261, June 2002, \"SIP: Session Initiation Protocol\"")
    A("           下载自 https://www.rfc-editor.org/rfc/rfc3261.txt")
    A("整合依据 : https://www.rfc-editor.org/info/rfc3261/ 的 \"Updated by\" 列表")
    A("           共 21 份: 3265, 3853, 4320, 4916, 5393, 5621, 5626, 5630,")
    A("                     5922, 5954, 6026, 6141, 6665, 6878, 7462, 7463,")
    A("                     8217, 8591, 8760, 8898, 8996")
    A("生成日期 : 2027-01-01")
    A("")
    A("体例说明 :")
    A("  1. RFC 3261 原文全文逐行保留(含原页码/页眉)，不删改原文任何一行；")
    A("  2. 在受影响的章节处插入【更新块】，格式固定为:")
    A("")
    A("       ===================== [更新块 <编号>] =====================")
    A("       依据 : <更新 RFC 及节号>")
    A("       对象 : RFC 3261 <章节/段落>")
    A("       类型 : 替换 / 改写 / 删除 / 补充 / 新增")
    A("       说明 : <一句话要点>")
    A("       ---------------------------------------------------------------")
    A("       <更新后的文本与/或中文要点>")
    A("       =================== [结束更新块 <编号>] ===================")
    A("")
    A("  3. 插入位置：更新块紧跟其所修改的原文段落之后；标注为“替换/改写/删除”")
    A("     的块中同时给出原文与更新后文本，便于对照阅读；标注为“补充”的块为")
    A("     原规范未涵盖的新增规则。更新块按其在 RFC 3261 中出现的先后排列。")
    A("  4. 原文的页码/页眉行属于 RFC 3261 原始排版的一部分，保持不动。")
    A("  5. 本文件是非官方的整合阅读/实现参考版本；规范效力仍以各 RFC 原文为准。")
    A("")
    A("另附交付物: rfc3261.txt(原文), rfc3261-updated.html(带高亮与目录的阅读版),")
    A("            RFC3261更新整合报告.md(按章节索引的更新摘要报告)")
    A("")
    A("-" * 80)
    A("更新清单 (21 份，按 RFC 编号排序) ")
    A("-" * 80)
    for i, (num, date, title, rel, secs, summary) in enumerate(RFC_INFO, 1):
        A("[%02d] RFC %s (%s)" % (i, num, date))
        A("     标题: %s" % title)
        A("     关系: %s" % rel)
        A("     影响: RFC 3261 %s" % secs)
        A("     要点: %s" % summary)
        A("")
    A("-" * 80)
    A("更新块索引 (按在本文中出现顺序)")
    A("-" * 80)
    return L


def apply_edits(text, edits):
    report = []
    for e in edits:
        blocks = render_block(e)
        block_txt = "\n".join(blocks)
        if e.anchor is None:
            raise SystemExit("anchor missing for " + e.key)
        cnt = text.count(e.anchor)
        if cnt != 1:
            report.append((e.key, "FAIL count=%d anchor=%r" % (cnt, e.anchor[:50])))
            continue
        idx = text.find(e.anchor)
        if e.where == "after":
            nl = text.find("\n", idx + len(e.anchor))
            if nl == -1:
                nl = len(text)
            text = text[:nl] + "\n" + block_txt + text[nl:]
        else:
            ls = text.rfind("\n", 0, idx) + 1
            text = text[:ls] + block_txt + "\n" + text[ls:]
        report.append((e.key, "OK"))
    return text, report


def main():
    src = io.open(SRC, encoding="utf-8", newline="").read()
    # normalize CRLF? keep as is but ensure \n for processing
    crlf = "\r\n" in src
    src_lf = src.replace("\r\n", "\n")
    edits = EDITS_1 + EDITS_2 + EDITS_3
    # order: blocks anchored to generated closing lines must come after their host
    body, report = apply_edits(src_lf, edits)
    bad = [r for r in report if r[1] != "OK"]
    if bad:
        print("ANCHOR FAILURES:")
        for k, m in bad:
            print("  ", k, m)
        raise SystemExit(1)
    fm = front_matter()
    # append index lines
    # order blocks by their position in the merged body
    order = sorted(report, key=lambda kv: body.find("===================== [更新块 %s]" % kv[0]))
    idx_lines = ["   [更新块 %s]" % k for k, _ in order]
    appendix = APPENDIX
    out = "\n".join(fm + idx_lines + [""] + ["=" * 80, "以下为 RFC 3261 原文(已插入更新块)", "=" * 80, ""]) + "\n" + body + appendix
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(out)
    print("blocks:", len(edits), "lines:", out.count("\n"), "bytes:", len(out.encode("utf-8")))
    print("output:", OUT)


if __name__ == "__main__":
    main()
