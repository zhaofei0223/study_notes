# -*- coding: utf-8 -*-
"""Parse rfc3261-updated.txt into a block stream for markdown rendering."""
import io, os, re, json, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "rfc3261-updated.txt")

PAT_FOOT = re.compile(r"^\s*Rosenberg, et\. al\.\s+Standards Track\s+\[Page \d+\]\s*$")
PAT_HEAD = re.compile(r"^\s*RFC 3261\s+SIP: Session Initiation Protocol\s+June 2002\s*$")
PAT_BLK_S = re.compile(r"^\s*=+ \[更新块 (.+?)\] =+\s*$")
PAT_BLK_E = re.compile(r"^\s*=+ \[结束更新块 (.+?)\] =+\s*$")

HEAD_RE = re.compile(
    r"^(?:\d+(?:\.\d+)*\s+\S|Appendix [A-Z]\b|A\s+Table of Timer|Acknowledg(?:e)?ments?$|"
    r"Authors' Addresses|Full Copyright Statement|Abstract$|Status of this Memo$|"
    r"Copyright Notice$|Table of Contents$)"
)


def load():
    raw = io.open(SRC, encoding="utf-8").read().replace("\r\n", "\n")
    lines = raw.split("\n")
    return lines


def split_parts(lines):
    # header block ends at the banner line containing 以下为 RFC 3261 原文
    hdr_end = None
    for i, l in enumerate(lines):
        if "以下为 RFC 3261 原文" in l:
            hdr_end = i
            break
    assert hdr_end is not None
    # tail: appendix U banner
    tail_start = None
    for i, l in enumerate(lines):
        if l.startswith("附录 U"):
            tail_start = i
            break
    # back up to the '=====' line above the tail title
    while tail_start is not None and tail_start > 0 and not lines[tail_start - 1].startswith("====="):
        tail_start -= 1
    if tail_start is not None:
        tail_start -= 1
    return lines[:hdr_end + 1], lines[hdr_end + 1:tail_start], lines[tail_start:]


def tokenize_update_blocks(lines):
    """Return list of ('line', text) / ('upd', dict)."""
    out = []
    i = 0
    n = len(lines)
    while i < n:
        m = PAT_BLK_S.match(lines[i])
        if m:
            bid = m.group(1).strip()
            j = i + 1
            body = []
            while j < n and not PAT_BLK_E.match(lines[j]):
                body.append(lines[j])
                j += 1
            if j >= n:
                raise SystemExit("unterminated update block: " + bid)
            # structure: meta lines (key : value), then a dashed line, then content
            meta = {}
            meta_order = []
            k = 0
            while k < len(body) and ":" in body[k] and not body[k].strip().startswith("---"):
                kk, vv = body[k].split(":", 1)
                kk = kk.strip()
                if re.match(r"^[\u4e00-\u9fffA-Za-z ]+$", kk) and len(kk) <= 8:
                    meta[kk] = vv.strip()
                    meta_order.append(kk)
                    k += 1
                else:
                    break
            if k < len(body) and body[k].strip().startswith("---"):
                k += 1
            content = body[k:]
            out.append(("upd", {"id": bid, "meta": meta, "meta_order": meta_order,
                                "content": content}))
            i = j + 1
        else:
            out.append(("line", lines[i]))
            i += 1
    return out


def clean_lines(tokens):
    res = []
    for kind, val in tokens:
        if kind == "line":
            l = val.replace("\x0c", "")
            if PAT_FOOT.match(l) or PAT_HEAD.match(l):
                continue
            l = l.rstrip()
            res.append(("line", l))
        else:
            res.append((kind, val))
    return res


def to_blocks(tokens):
    """Group into blocks separated by blank lines or update blocks."""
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
            if val.strip() == "":
                flush()
            else:
                cur.append(val)
    flush()
    return blocks


def classify(block):
    lines = block["lines"]
    first = lines[0]
    if not first.startswith(" ") and HEAD_RE.match(first) and len(lines) == 1:
        # heading
        m = re.match(r"^(\d+(?:\.\d+)*)\s+(.*)$", first)
        if m:
            num = m.group(1)
            block["kind"] = "heading"
            block["level"] = num.count(".") + 1
            block["num"] = num
            block["title"] = m.group(2).strip()
        else:
            block["kind"] = "heading"
            block["level"] = 1
            block["num"] = None
            block["title"] = first.strip()
        return
    # list item?
    if re.match(r"^\s*(?:o|[-*])\s\s", first) or re.match(r"^\s*\d+\.\s", first):
        block["kind"] = "list"
        return
    minind = min(len(l) - len(l.lstrip(" ")) for l in lines)
    maxlen = max(len(l) for l in lines)
    art = any(re.search(r"(\|\s*$|^\s*[|+]|\+-{2,}|={3,}|-{4,}|<[-=]{2,}|-->{1,}|<--)", l) for l in lines)
    if minind >= 6 or art or maxlen > 78:
        block["kind"] = "literal"
        return
    # mixed indentation inside a text block is suspicious
    inds = {len(l) - len(l.lstrip(" ")) for l in lines}
    if inds != {3}:
        block["kind"] = "literal"
        return
    block["kind"] = "prose"


def main():
    lines = load()
    hdr, body, tail = split_parts(lines)
    toks = clean_lines(tokenize_update_blocks(body))
    blocks = to_blocks(toks)
    for b in blocks:
        if b["kind"] == "text":
            classify(b)
    # report
    from collections import Counter
    c = Counter(b["kind"] for b in blocks)
    print("blocks", len(blocks), dict(c))
    # suspicious prose (contains art chars)
    sus = [b for b in blocks if b["kind"] == "prose" and any(re.search(r"[|<>+*=]{2,}|^\s*[A-Z][A-Za-z-]+:", l) for l in b["lines"])]
    print("suspicious prose", len(sus))
    for b in sus[:15]:
        print("---")
        print("\n".join(b["lines"])[:400])
    # suspicious literals that look like prose
    bad = []
    for b in blocks:
        if b["kind"] == "literal":
            txt = " ".join(l.strip() for l in b["lines"])
            if len(txt) > 200 and re.match(r"^[A-Z][a-z]+ [a-z]+", txt) and not re.search(r"[|+<>=]{2,}", txt):
                bad.append(b)
    print("prose-like literals", len(bad))
    for b in bad[:12]:
        print("---")
        print("\n".join(b["lines"])[:300])
    # heading sanity: print any heading whose title ends with lowercase word or comma
    odd = [b for b in blocks if b["kind"] == "heading" and re.search(r"[a-z,;]$", b["title"] or "")]
    print("odd headings", len(odd))
    for b in odd[:10]:
        print("  ", b.get("num"), b["title"])
    json.dump({"header": hdr, "body": blocks, "tail": tail},
              io.open(os.path.join(BASE, "md_work", "blocks.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
