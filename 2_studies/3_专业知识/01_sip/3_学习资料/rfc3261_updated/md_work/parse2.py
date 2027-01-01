# -*- coding: utf-8 -*-
"""Parse rfc3261-updated.txt into structured blocks (v2)."""
import io, os, re, json

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "rfc3261-updated.txt")
OUTJ = os.path.join(BASE, "md_work", "blocks2.json")

PAT_FOOT = re.compile(r"^\s*Rosenberg, et\. al\.\s+Standards Track\s+\[Page \d+\]\s*$")
PAT_HEAD = re.compile(r"^\s*RFC 3261\s+SIP: Session Initiation Protocol\s+June 2002\s*$")
PAT_BLK_S = re.compile(r"^\s*=+ \[更新块 (.+?)\] =+\s*$")
PAT_BLK_E = re.compile(r"^\s*=+ \[结束更新块 (.+?)\] =+\s*$")

HEAD_RE = re.compile(
    r"^(?:"
    r"\d+(?:\.\d+)*\s+\S"
    r"|Appendix [A-Z]\b"
    r"|A\s+Table of Timer Values$"
    r"|Acknowledgments$|Acknowledgement$"
    r"|Authors' Addresses$"
    r"|Full Copyright Statement$"
    r"|Abstract$"
    r"|Status of this Memo$"
    r"|Copyright Notice$"
    r"|Table of Contents$"
    r")"
)

# header names that appear as SIP message header lines (strict list)
SIP_HDRS = (
    "Accept|Accept-Encoding|Accept-Language|Alert-Info|Allow|Allow-Events|"
    "Authentication-Info|Authorization|Call-ID|Call-Info|Contact|Content-Disposition|"
    "Content-Encoding|Content-Language|Content-Length|Content-Type|CSeq|Date|Error-Info|"
    "Event|Expires|Flow-Timer|From|In-Reply-To|Max-Breadth|Max-Forwards|MIME-Version|"
    "Min-Expires|Min-SE|Organization|Path|Priority|Privacy|Proxy-Authenticate|"
    "Proxy-Authorization|Proxy-Require|RAck|Reason|Record-Route|Refer-To|Referred-By|"
    "Refresh|Replaces|Reply-To|Require|Retry-After|Route|RSeq|Server|Session-Expires|"
    "Subject|Subscription-State|Supported|Timestamp|To|Unsupported|User-Agent|Via|Warning|"
    "WWW-Authenticate"
)
STRICT_HDR = re.compile(r"^\s*(?:" + SIP_HDRS + r")\s*:\s*\S")
STRICT_MSG = re.compile(
    r"^\s*(?:SIP/2\.0\s+\d{3}|(?:INVITE|ACK|BYE|CANCEL|REGISTER|OPTIONS|INFO|NOTIFY|"
    r"SUBSCRIBE|MESSAGE|UPDATE|PRACK|REFER)\s+\S+\s+SIP/2\.0)"
)
ABNF_LINE = re.compile(r"^\s*[A-Za-z][A-Za-z0-9-]*\s*=\s*\S")
ART = re.compile(r"(\|\s*$|^\s*[|+]|\+[-=]{2,}|[-=]{3,}\+|[-=]{4,}|<[-=]{2,}|[-=]{2,}>|^\s*[*]\s|^\s*[*]$|^\s*\*\s)")
TOC_LINE = re.compile(r"^\s+\S.*?\.{3,}\s*\d+\s*$")


def load_raw():
    raw = io.open(SRC, encoding="utf-8").read().replace("\r\n", "\n")
    return raw.split("\n")


def split_parts(lines):
    hdr_end = None
    for i, l in enumerate(lines):
        if "以下为 RFC 3261 原文" in l:
            hdr_end = i
            break
    assert hdr_end is not None
    tail_title = None
    for i, l in enumerate(lines):
        if l.startswith("附录 U"):
            tail_title = i
            break
    # tail starts at the ==== banner line just above the title
    t = tail_title
    while t > 0 and not lines[t - 1].startswith("====="):
        t -= 1
    t -= 1  # the banner itself
    return lines[:hdr_end + 1], lines[hdr_end + 1:t], lines[t:]


def parse_header(hdr_lines):
    """Extract the 21-entry update list and the 47-item block index."""
    txt = "\n".join(hdr_lines)
    recs = []
    cur = None
    for l in hdr_lines:
        m = re.match(r"^\[(\d+)\]\s+RFC\s+(\d+)\s+\((\d{4}-\d{2})\)\s*$", l)
        if m:
            cur = {"no": m.group(1), "rfc": m.group(2), "date": m.group(3)}
            recs.append(cur)
            continue
        m = re.match(r"^\s+(标题|关系|影响|要点):\s*(.*)$", l)
        if m and cur is not None:
            key = {"标题": "title", "关系": "rel", "影响": "impact", "要点": "point"}[m.group(1)]
            cur[key] = m.group(2).strip()
    idx = []
    for l in hdr_lines:
        m = re.match(r"^\s+\[更新块 (.+?)\]\s*$", l)
        if m:
            idx.append(m.group(1))
    return recs, idx


def tokenize(lines):
    out = []
    i = 0
    n = len(lines)
    while i < n:
        m = PAT_BLK_S.match(lines[i])
        if not m:
            out.append(("line", lines[i]))
            i += 1
            continue
        bid = m.group(1).strip()
        j = i + 1
        body = []
        while j < n and not PAT_BLK_E.match(lines[j]):
            body.append(lines[j])
            j += 1
        assert j < n, "unterminated block " + bid
        # meta lines: "   key : value"
        meta = {}
        order = []
        k = 0
        while k < len(body):
            m2 = re.match(r"^\s*([\u4e00-\u9fffA-Za-z ]{1,8})\s*:\s*(.*)$", body[k])
            if m2 and len(m2.group(1).strip()) <= 4:
                key = m2.group(1).strip()
                meta[key] = m2.group(2).strip()
                order.append(key)
                k += 1
            else:
                break
        if k < len(body) and body[k].strip().startswith("---"):
            k += 1
        content = [x.rstrip() for x in body[k:]]
        # trim leading/trailing blank content lines
        while content and not content[0].strip():
            content.pop(0)
        while content and not content[-1].strip():
            content.pop()
        out.append(("upd", {"id": bid, "meta": meta, "order": order, "content": content}))
        i = j + 1
    return out


def clean(tokens):
    """Drop page furniture and join paragraphs that straddle a page break."""
    vals = []
    for kind, val in tokens:
        if kind == "line":
            vals.append(("line", val.replace("\x0c", "").rstrip()))
        else:
            vals.append((kind, val))
    res = []
    i = 0
    n = len(vals)
    while i < n:
        kind, l = vals[i]
        if kind == "line" and (PAT_FOOT.match(l) or PAT_HEAD.match(l)):
            # page break: skip footer/header lines and surrounding blanks
            had_blank_before = bool(res) and res[-1][0] == "line" and not res[-1][1].strip()
            while i < n:
                k, v = vals[i]
                if k == "line" and (PAT_FOOT.match(v) or PAT_HEAD.match(v) or not v.strip()):
                    i += 1
                    continue
                break
            # decide whether the paragraph continues across the page break
            nxt = None
            for k in range(i, n):
                if vals[k][0] != "line":
                    nxt = None
                    break
                if vals[k][1].strip():
                    nxt = vals[k][1]
                    break
            prev = None
            for k in range(len(res) - 1, -1, -1):
                if res[k][0] != "line":
                    prev = None
                    break
                if res[k][1].strip():
                    prev = res[k][1]
                    break
            cont = False
            if prev is not None and nxt is not None:
                pst = prev
                pint = len(pst) - len(pst.lstrip(" "))
                nint = len(nxt) - len(nxt.lstrip(" "))
                ns = nxt.strip()
                art_next = bool(re.search(r"[|]\s*$|^[|+]|[-=]{2,}|<[-=]|[-=]>|\.{4,}", ns)) or bool(re.search(r"\S {3,}\S", ns))
                bullet_next = bool(re.match(r"^(?:o\s\s|[-*]\s|\d+\.\s)", ns))
                if (pint == nint and pint % 3 == 0 and 3 <= pint <= 12
                        and not art_next and not bullet_next and re.match(r"^[A-Za-z\"'\[(]", ns)):
                    if not re.search(r'[.?!:]["\')]*$', pst) and not re.match(r"^\s*\d+\.\s", pst):
                        cont = True
                    elif re.search(r'["\'),;:\]]$', pst) and re.match(r"^[a-z(]", ns):
                        cont = True
            if cont:
                while res and res[-1][0] == "line" and not res[-1][1].strip():
                    res.pop()
            else:
                res.append(("line", ""))
            continue
        res.append((kind, l))
        i += 1
    return res


def group_blocks(tokens):
    blocks = []
    cur = []

    def flush():
        if cur:
            blocks.append({"kind": "text", "lines": list(cur)})
            del cur[:]

    for kind, val in tokens:
        if kind == "upd":
            flush()
            blocks.append({"kind": "upd", "upd": val})
        else:
            if not val.strip():
                flush()
            else:
                cur.append(val)
    flush()
    return blocks


def bullet_of(line):
    """Return (indent, marker, text) if line starts a list item."""
    m = re.match(r"^(\s*)(o)\s\s+(.*)$", line)
    if m:
        return len(m.group(1)), "-", m.group(3)
    m = re.match(r"^(\s*)([-*])\s+(.*)$", line)
    if m:
        return len(m.group(1)), "-", m.group(3)
    m = re.match(r"^(\s*)(\d+)\.\s+(.*)$", line)
    if m:
        return len(m.group(1)), m.group(2) + ".", m.group(3)
    return None


def join_lines(lines):
    """Join wrapped prose lines into one string."""
    out = ""
    for l in lines:
        t = l.strip()
        if not out:
            out = t
        elif out.endswith("-") and not out.endswith(" -"):
            out += t
        else:
            out += " " + t
    return out


def classify(b):
    lines = b["lines"]
    first = lines[0]
    # ToC block
    if sum(1 for l in lines if TOC_LINE.match(l)) >= 3:
        entries = []
        for l in lines:
            m = TOC_LINE.match(l)
            if not m:
                # continuation of previous entry title
                if entries:
                    entries[-1][1] += " " + l.strip()
                continue
            mm = re.match(r"^\s+(\S.*?)\s*\.{3,}\s*(\d+)\s*$", l)
            title = re.sub(r"\s+", " ", mm.group(1)).strip()
            entries.append([title, ""])
        b["kind"] = "toc"
        b["entries"] = [e[0] for e in entries]
        return
    # heading: single line at col 0
    if len(lines) == 1 and not first.startswith(" ") and HEAD_RE.match(first):
        m = re.match(r"^(\d+(?:\.\d+)*)\s+(.*)$", first)
        b["kind"] = "heading"
        if m:
            b["num"] = m.group(1)
            b["title"] = m.group(2).strip()
            b["level"] = m.group(1).count(".") + 1
        else:
            b["num"] = None
            b["title"] = first.strip()
            b["level"] = 1
        return
    # list block
    bl = bullet_of(first)
    if bl and bl[0] in (3, 6):
        b["kind"] = "list"
        return
    # features
    inds = {len(l) - len(l.lstrip(" ")) for l in lines}
    maxlen = max(len(l) for l in lines)
    minind = min(inds)
    art = sum(1 for l in lines if ART.search(l))
    hdr = sum(1 for l in lines if STRICT_HDR.match(l))
    msg = sum(1 for l in lines if STRICT_MSG.match(l))
    abnf = sum(1 for l in lines if ABNF_LINE.match(l))
    col0 = sum(1 for l in lines if not l.startswith(" "))
    wide = sum(1 for l in lines if re.search(r"\S {3,}\S", l))
    prose = True
    if art or msg or hdr >= 2 or col0:
        prose = False
    if wide >= 1 and wide / len(lines) >= 0.4:
        prose = False
    if abnf and (len(lines) <= 8 or abnf / len(lines) >= 0.4):
        prose = False
    if maxlen > 79:
        prose = False
    fi = len(first) - len(first.lstrip(" "))
    if len(inds) == 1:
        ok_ind = (minind % 3 == 0 and minind <= 12)
    elif fi == 6 and len(inds) == 2 and minind == 6 and max(inds) in (9, 10, 11) and hdr <= 1:
        ok_ind = True
    elif fi == 3 and inds == {3, 8} and hdr == 0:
        ok_ind = True
    else:
        ok_ind = False
    if not ok_ind:
        prose = False
    if prose:
        b["kind"] = "prose"
        b["indent"] = minind
        b["text"] = join_lines(lines)
    else:
        b["kind"] = "literal"
        b["dedent"] = minind if minind <= 12 else 0


def main():
    lines = load_raw()
    hdr, body, tail = split_parts(lines)
    recs, idx = parse_header(hdr)
    toks = clean(tokenize(body))
    blocks = group_blocks(toks)
    for b in blocks:
        if b["kind"] == "text":
            classify(b)
    from collections import Counter
    c = Counter(b["kind"] for b in blocks)
    print("blocks", len(blocks), dict(c))
    print("recs", len(recs), "idx", len(idx))
    json.dump({"recs": recs, "index": idx, "body": blocks, "tail": tail},
              io.open(OUTJ, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # diagnostics
    sus = [b for b in blocks if b["kind"] == "prose" and re.search(r"\s{3,}", b["text"])]
    print("prose with 3+ spaces:", len(sus))
    for b in sus[:8]:
        print("  ", b["text"][:120])
    litp = []
    for b in blocks:
        if b["kind"] == "literal":
            t = " ".join(x.strip() for x in b["lines"])
            if len(t) > 180 and not ART.search(t) and re.match(r"^[A-Z(]", t):
                # count sentence punctuation ratio
                if t.count(". ") >= 2 and not STRICT_HDR.search(b["lines"][0]):
                    litp.append(b)
    print("prose-like literal:", len(litp))
    for b in litp[:12]:
        print("  ---")
        for l in b["lines"][:4]:
            print("   |" + l[:88])
    # list blocks sample
    print("lists:", sum(1 for b in blocks if b["kind"] == "list"))


if __name__ == "__main__":
    main()
