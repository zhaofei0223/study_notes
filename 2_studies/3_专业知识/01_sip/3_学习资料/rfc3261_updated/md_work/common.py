# -*- coding: utf-8 -*-
"""Common pieces shared by the English and Chinese markdown builds."""
import io, os, re, json

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(io.open(os.path.join(BASE, "md_work", "blocks2.json"), encoding="utf-8"))

# --- English renderings of the 21 update records (relationship / key points) ---
REC_EN = {
"3265": ("Obsoleted by RFC 6665; earliest event-notification extension after RFC 3261",
         "Defines SUBSCRIBE/NOTIFY, Event/Allow-Events/Subscription-State, 202, 489, etc."),
"3853": ("Updates",
         "S/MIME mandatory algorithms changed from SHA1+3DES to RSA signature + SHA1 digest + AES encryption"),
"4320": ("Updates",
         "Forbids non-100 provisional responses and 408 for non-INVITE; forbids forwarding late non-INVITE responses"),
"4916": ("Updates",
         "Deprecates forced To/From URI mapping; adds from-change option tag; mid-dialog identity update"),
"5393": ("Updates",
         "Mandatory loop detection for forking proxies (two-part branch), Max-Breadth mechanism, 440"),
"5621": ("Updates",
         "Mandatory multipart support, Content-Disposition handling parameter, by-reference"),
"5626": ("Updates",
         "reg-id/+sip.instance/ob, flow keep-alive and recovery, Flow-Timer, 430/439"),
"5630": ("Updates",
         "Restates hop-by-hop TLS semantics of SIPS plus Appendix A fixes to RFC 3261 defects"),
"5922": ("Updates",
         "TLS domain-certificate identity extraction/comparison rules; forbids wildcard and suffix matching"),
"5954": ("Updates",
         "IPv6/IPv4 ABNF switched to RFC 3986; URIs containing IP literals compared by binary equivalence"),
"6026": ("Updates",
         "Adds Accepted state and Timer L/M; forbids forwarding stray responses"),
"6141": ("Updates",
         "re-INVITE that has already applied changes should get a 2xx; target-refresh is not atomic; lost-Contact recovery"),
"6665": ("Obsoletes RFC 3265 and updates RFC 3261, 4660",
         "Current event-notification rules; 202 deprecated, 489, NOTIFY must carry expires, SUBSCRIBE/NOTIFY are target-refresh"),
"6878": ("Updates (administrative/IANA only)",
         "Creates the Priority value registry (IETF Review)"),
"7462": ("Updates",
         "Alert-Info usable in any non-100 provisional response; proxies may add/remove the header field or its values; urn:alert"),
"7463": ("Updates",
         "Adds the appearance parameter to Alert-Info (shared/bridged appearance)"),
"8217": ("Updates",
         "Generalizes the name-addr restriction to all header fields of the (name-addr / addr-spec) form"),
"8591": ("Updates",
         "Sign-then-encrypt in MESSAGE; 2xx may be sent before deferred decryption; 493 handling"),
"8760": ("Updates",
         "RFC 7616 replaces RFC 2617; SHA-256/512-256 supported; qop always sent; ABNF updated"),
"8898": ("Updates",
         "Bearer scheme; when one realm offers several authentication schemes, pick one by local policy"),
"8996": ("Updates (BCP 195)",
         "TLS 1.0/1.1 MUST NOT be used; TLS 1.2 minimum; no version rollback"),
}

EN_INTRO = """# RFC 3261 Consolidated Edition (with 21 Update RFCs applied)

**SIP: Session Initiation Protocol — RFC 3261 as amended by all 21 updating RFCs**

| Item | Detail |
| --- | --- |
| Source document | RFC 3261, June 2002, "SIP: Session Initiation Protocol" |
| Source URL | <https://www.rfc-editor.org/rfc/rfc3261.txt> |
| Integration basis | the "Updated by" list at <https://www.rfc-editor.org/info/rfc3261/> |
| Updating RFCs (21) | 3265, 3853, 4320, 4916, 5393, 5621, 5626, 5630, 5922, 5954, 6026, 6141, 6665, 6878, 7462, 7463, 8217, 8591, 8760, 8898, 8996 |
| Build date | 2027-01-01 |

## About this edition

1. The full text of RFC 3261 is kept line by line (the original page breaks and running headers are
   retained in the source text file); no line of the original is deleted or altered.
2. An **update block** is inserted at each affected section. In the plain-text edition its fixed layout is:

   ```text
   ===================== [Update block <id>] =====================
   Basis    : <updating RFC and section>
   Target   : RFC 3261 <section/paragraph>
   Type     : replace / rewrite / delete / supplement / new
   Summary  : <one-line gist>
   ---------------------------------------------------------------
   <updated text and/or Chinese key points>
   =================== [End update block <id>] ===================
   ```

3. Placement: an update block immediately follows the RFC 3261 paragraph it modifies. Blocks marked
   replace/rewrite/delete quote both the original and the updated text for comparison; blocks marked
   supplement state rules that the original specification did not cover. Blocks are ordered by their
   position in RFC 3261.
4. Page numbers and running headers of the original are part of the RFC 3261 typesetting and are left
   untouched.
5. This file is an unofficial consolidated reading and implementation reference; normative authority
   remains with the individual RFCs.

Note on language: the RFC 3261 body is English; the update blocks inserted into it are the Chinese
commentary produced during consolidation and are kept verbatim here (see the Chinese edition for the
translated body).
"""

EN_INDEX_TITLE = """## Update list (21 RFCs, ordered by RFC number)
"""

EN_BLOCK_INDEX_TITLE = """## Index of update blocks (in order of appearance)
"""

EN_RFC_BANNER = """---

## Part II — RFC 3261 (original text, with update blocks inserted)
"""

TAIL_EN = """---

## Appendix U (added by this consolidated edition): New SIP elements introduced by the updating RFCs

### New / extended methods
- `SUBSCRIBE`, `NOTIFY` — RFC 3265 / RFC 6665
- (UPDATE, PRACK, MESSAGE etc. come from other RFCs, not from the updating RFCs listed here)

### New header fields
- `Event` — RFC 3265 / RFC 6665 §8.2.1 ("o")
- `Allow-Events` — RFC 3265 / RFC 6665 §8.2.2 ("u")
- `Subscription-State` — RFC 3265 / RFC 6665 §8.2.3
- `Max-Breadth` — RFC 5393 §5.8
- `Flow-Timer` — RFC 5626 §11.1
- (Identity / Identity-Info are defined by RFC 4474; RFC 4916 uses them in mid-dialog requests)

### New response codes
- 202 (Accepted) — historical only; MUST NOT be generated by SUBSCRIBE/NOTIFY any more (RFC 6665)
- 430 (Flow Failed) — RFC 5626 §11.5
- 439 (First Hop Lacks Outbound Support) — RFC 5626 §11.6
- 440 (Max-Breadth Exceeded) — RFC 5393 §6.2
- 489 (Bad Event) — RFC 3265 / RFC 6665 §8.3.2
- 493 (Undecipherable) — existing; RFC 8591 changes its use on deferred decryption (SHOULD/MAY)

### New option tags
- `from-change` — RFC 4916
- `outbound` — RFC 5626 §11.4

### New header field parameters / URI parameters / media feature tags
- `+sip.instance` (Contact parameter / media feature tag) — RFC 5626 §11.7
- `reg-id` (Contact parameter) — RFC 5626 §11.2
- `ob` (URI parameter, Path) — RFC 5626 §11.3
- `appearance` (Alert-Info parameter) — RFC 7463 §7
- `alert-param` extension (Alert-Info ABNF) — RFC 7463 §7

### New / updated timers
- Timer L = 64*T1 (INVITE server transaction, Accepted state) — RFC 6026 §8.7
- Timer M = 64*T1 (INVITE client transaction, Accepted state) — RFC 6026 §8.4

### New disposition type
- `by-reference` — RFC 5621 §9.4

### New registry
- SIP Priority Header Field Values — RFC 6878 §2

### Deprecated / obsolete points
- MD5 digest (kept for compatibility only, NOT RECOMMENDED) — RFC 8760
- TLS 1.0 / TLS 1.1 / DTLS 1.0 — RFC 8996 (TLS 1.2 minimum)
- 202 (Accepted) use by SUBSCRIBE — RFC 6665
- Implicit subscriptions and dialog reuse — RFC 6665 Appendix B.20/B.21
- 408 and non-100 provisional responses for non-INVITE — RFC 4320
- Wildcard/suffix matching in DNS certificates — RFC 5922 §7.2
- Inferring authentication of other messages on a connection from Digest authentication — RFC 5922 §8.1
- The Record-Route TLS rewriting paragraph of RFC 3261 §16.7 — RFC 5630 Appendix A
- Mandatory reflection of the original To/From URI — RFC 4916
"""


def recs_table(recs, zh=True):
    rows = []
    if zh:
        rows.append("| 序号 | RFC | 日期 | 标题 | 关系 | 对 RFC 3261 的影响 | 要点 |")
    else:
        rows.append("| No. | RFC | Date | Title | Relationship | Impact on RFC 3261 | Key points |")
    rows.append("| --- | --- | --- | --- | --- | --- | --- |")
    for r in recs:
        if zh:
            rel = r.get("rel", "")
            pt = r.get("point", "")
        else:
            rel, pt = REC_EN.get(r["rfc"], ("", ""))
        rows.append("| %s | [RFC %s](https://www.rfc-editor.org/rfc/rfc%s.txt) | %s | %s | %s | %s | %s |" % (
            r["no"], r["rfc"], r["rfc"], r["date"], esc_cell(r.get("title", "")), esc_cell(rel),
            esc_cell(r.get("impact", "")), esc_cell(pt)))
    return "\n".join(rows)


def esc_cell(s):
    return s.replace("|", "\\|")


def tail_to_md(tail_lines, labels=None):
    """Convert the appendix U plain-text block into markdown."""
    out = []
    cur = None
    for l in tail_lines:
        s = l.rstrip()
        if not s.strip() or s.startswith("====") or s.startswith("附录 U"):
            continue
        if s.startswith("[") and s.rstrip().endswith("]"):
            if out and out[-1] != "":
                out.append("")
            out.append("### " + s.strip("[]").strip())
            out.append("")
            cur = True
            continue
        if cur:
            st = s.strip()
            parts = re.split(r"\s{2,}", st)
            ref = ""
            if len(parts) > 1 and re.match(r"^RFC\s*\d+", parts[-1]):
                ref = parts[-1]
                parts = parts[:-1]
            name = " ".join(parts).strip()
            if name.startswith("(") and not ref:
                out.append(name)
            elif ref:
                out.append("- %s — %s" % (name, ref))
            else:
                out.append("- " + name)
    return "\n".join(out)


ZH_INTRO = """# RFC 3261 整合更新版（含 21 份更新 RFC 的修改）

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
"""

ZH_INDEX_TITLE = "## 更新清单（21 份，按 RFC 编号排序）\n"

ZH_BLOCK_INDEX_TITLE = "## 更新块索引（按在本文中出现顺序）\n"

ZH_RFC_BANNER = """---

## 第二部分 —— RFC 3261 原文（已插入更新块）
"""
