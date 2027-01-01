# -*- coding: utf-8 -*-
"""Render blocks2.json into markdown (English source version)."""
import io, os, re, json

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(io.open(os.path.join(BASE, "md_work", "blocks2.json"), encoding="utf-8"))

ABNF_BLOCK = re.compile(r"^\s*[A-Za-z][A-Za-z0-9-]*\s*=\s*\S", re.M)


def slug(text):
    s = text.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def esc(text):
    """Escape inline markdown for prose, turning <token> into code spans."""
    def repl(m):
        return "`<" + m.group(1) + ">`"
    text = re.sub(r"<([^<>\s][^<>]*?)>", repl, text)
    # protect code spans from further escaping
    parts = re.split(r"(`[^`]*`)", text)
    out = []
    for p in parts:
        if p.startswith("`") and p.endswith("`") and len(p) >= 2:
            out.append(p)
        else:
            p = p.replace("\\", "\\\\").replace("*", "\\*").replace("_", "\\_")
            p = p.replace("<", "&lt;").replace(">", "&gt;")
            out.append(p)
    return "".join(out)


def anchors_map(blocks):
    """Return dict id->anchor and ordered heading list."""
    heads = []
    used = set()
    for i, b in enumerate(blocks):
        if b["kind"] != "heading":
            continue
        if b.get("num"):
            aid = "sec-" + b["num"]
        else:
            aid = "sec-" + slug(b["title"])
        while aid in used:
            aid += "-x"
        used.add(aid)
        heads.append({"idx": i, "id": aid, "level": b["level"], "num": b.get("num"), "title": b["title"]})
    return heads


def render_toc(heads, zh=None):
    out = []
    for h in heads:
        lvl = min(h["level"], 4)
        title = (zh or {}).get(h["idx"], h["title"])
        label = (h["num"] + " " + title) if h["num"] else title
        out.append("%s- [%s](#%s)" % ("  " * (lvl - 1), label.replace("[", "\\[").replace("]", "\\]"), h["id"]))
    return "\n".join(out)


def render_list(lines):
    """Render a list block (bullets / numbered items with continuations)."""
    items = []
    cur = None
    base = None
    for l in lines:
        bl = bullet_of(l)
        if bl is not None and (base is None or bl[0] <= base + 6):
            if base is None:
                base = bl[0]
            cur = {"indent": bl[0], "marker": bl[1], "text": bl[2]}
            items.append(cur)
        elif cur is not None:
            cur["text"] += " " + l.strip()
    out = []
    for it in items:
        lvl = max(0, (it["indent"] - 3) // 3)
        prefix = "  " * lvl
        if it["marker"][0].isdigit():
            out.append("%s%s %s" % (prefix, it["marker"], esc(it["text"].strip())))
        else:
            out.append("%s- %s" % (prefix, esc(it["text"].strip())))
    return "\n".join(out)


def bullet_of(line):
    m = re.match(r"^(\s*)o\s\s+(.*)$", line)
    if m:
        return len(m.group(1)), "-", m.group(2)
    m = re.match(r"^(\s*)([-*])\s+(.*)$", line)
    if m:
        return len(m.group(1)), "-", m.group(3)
    m = re.match(r"^(\s*)(\d+)\.\s+(.*)$", line)
    if m:
        return len(m.group(1)), m.group(2) + ".", m.group(3)
    return None


def render_literal(lines, minind=None):
    if minind is None:
        minind = min(len(l) - len(l.lstrip(" ")) for l in lines)
    body = [l[minind:] if len(l) >= minind else l for l in lines]
    txt = "\n".join(x.rstrip() for x in body)
    lang = "abnf" if sum(1 for l in lines if ABNF_BLOCK.match(l)) >= max(1, len(lines) // 2) else "text"
    fence = "```"
    while fence in txt:
        fence += "`"
    return "%s%s\n%s\n%s" % (fence, lang, txt, fence)



CJK = re.compile(r"[\u3400-\u9fff\uff00-\uffef\u3000-\u303f]")


def join_cjk(parts):
    out = ""
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if not out:
            out = p
        elif CJK.search(out[-1]) or CJK.search(p[0]):
            out += p
        else:
            out += " " + p
    return out


def upd_anchor(uid):
    return "upd-" + re.sub(r"[^A-Za-z0-9]+", "-", uid).strip("-")


def render_upd(upd, lang="en"):
    """Render an update block as a blockquote."""
    q = ['<a id="%s"></a>' % upd_anchor(upd["id"]), ""]
    title = "更新块 " + upd["id"]
    q.append("> **【%s】**" % title)
    q.append(">")
    labels = {"依据": "依据", "对象": "对象", "类型": "类型", "说明": "说明"}
    for k in upd["order"]:
        q.append("> - **%s**：%s" % (labels.get(k, k), esc(upd["meta"][k])))
    q.append(">")
    q.append("> ---")
    # content parsing
    content = upd["content"]
    i = 0
    n = len(content)

    def flush_par(buf):
        if buf:
            q.append(">")
            q.append("> " + esc(join_cjk(buf)))
            buf.clear()

    buf = []
    while i < n:
        l = content[i]
        s = l.strip()
        if not s:
            flush_par(buf)
            i += 1
            continue
        ind = len(l) - len(l.lstrip(" "))
        # label like [xxx] ...
        if re.match(r"^\[[^\]]{1,24}\]\s*$", s) and ind <= 3:
            flush_par(buf)
            q.append(">")
            q.append("> **%s**" % esc(s).replace("【", "").replace("】", ""))
            i += 1
            continue
        # bullet in content
        if re.match(r"^-\s+", s) or re.match(r"^\*\s+", s):
            flush_par(buf)
            txt = re.sub(r"^[-*]\s+", "", s)
            # continuation lines with greater indent
            while i + 1 < n and content[i + 1].strip() and not re.match(r"^\s*([-*]|\[|\d+\.)\s*", content[i + 1]):
                ni = len(content[i + 1]) - len(content[i + 1].lstrip(" "))
                if ni > ind:
                    nxt = content[i + 1].strip()
                    if re.search(r"[\u4e00-\u9fff\uff0c\u3002\uff1b\uff1a\uff09]$", txt) or re.match(r"^[\u4e00-\u9fff]", nxt):
                        txt += nxt
                    else:
                        txt += " " + nxt
                    i += 1
                else:
                    break
            q.append("> - " + esc(txt))
            i += 1
            continue
        # code/quote region: indented >= 6 and pure ASCII (quoted original text)
        if ind >= 6 and not re.search(r"[\u4e00-\u9fff]", s):
            flush_par(buf)
            j = i
            grp = []
            while j < n:
                lj = content[j]
                if not lj.strip():
                    # allow single blank inside group
                    if (j + 1 < n and content[j + 1].strip()
                            and (len(content[j + 1]) - len(content[j + 1].lstrip(" "))) >= 6
                            and not re.search(r"[\u4e00-\u9fff]", content[j + 1])):
                        grp.append("")
                        j += 1
                        continue
                    break
                if len(lj) - len(lj.lstrip(" ")) < 6:
                    break
                if re.search(r"[\u4e00-\u9fff]", lj):
                    break
                grp.append(lj)
                j += 1
            while grp and not grp[-1].strip():
                grp.pop()
            minind = min(len(x) - len(x.lstrip(" ")) for x in grp if x.strip())
            body = "\n".join(x[minind:].rstrip() for x in grp)
            q.append(">")
            q.append("> ```text")
            for bl in body.split("\n"):
                q.append("> " + bl if bl else ">")
            q.append("> ```")
            i = j
            continue
        buf.append(l)
        i += 1
    flush_par(buf)
    return "\n".join(q)


def render(blocks, heads, toc_placeholder=True, zh=None):
    zh = zh or {}
    out = []
    for i, b in enumerate(blocks):
        k = b["kind"]
        if k == "heading":
            h = next(h for h in heads if h["idx"] == i)
            lvl = min(h["level"], 4) + 1
            title = zh.get(i, b["title"])
            label = (h["num"] + " " + title) if h["num"] else title
            out.append('<a id="%s"></a>' % h["id"])
            out.append("")
            out.append("#" * lvl + " " + label)
            out.append("")
        elif k == "toc":
            if toc_placeholder:
                out.append(render_toc(heads, zh))
                out.append("")
        elif k == "prose":
            out.append(esc(zh.get(i, b["text"])))
            out.append("")
        elif k == "list":
            if i in zh:
                out.append(esc(zh[i]))
            else:
                out.append(render_list(b["lines"]))
            out.append("")
        elif k == "literal":
            out.append(render_literal(b["lines"]))
            out.append("")
        elif k == "upd":
            out.append(render_upd(b["upd"]))
            out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    blocks = DATA["body"]
    heads = anchors_map(blocks)
    from collections import Counter
    print("headings", len(heads), "max level", max(h["level"] for h in heads))
    print(Counter(h["level"] for h in heads))
    md = render(blocks, heads)
    io.open(os.path.join(BASE, "md_work", "body_en.md"), "w", encoding="utf-8", newline="\n").write(md)
    print("chars", len(md))
