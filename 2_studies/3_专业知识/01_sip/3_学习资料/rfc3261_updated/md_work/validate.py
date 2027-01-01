# -*- coding: utf-8 -*-
"""Validate that the markdown rendering preserves the source words."""
import io, os, re, sys
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "rfc3261-updated.txt")
MD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE, "md_work", "body_en.md")

src = io.open(SRC, encoding="utf-8").read()
md = io.open(MD, encoding="utf-8").read()

i = src.find("以下为 RFC 3261 原文")
j = src.find("附录 U")
body = src[i:j]
a = body.find("Table of Contents")
b = body.find("\n1 Introduction")
body = body[:a] + body[b:]
body = re.sub(r"^\s*Rosenberg.*\[Page \d+\]\s*$", "", body, flags=re.M)
body = re.sub(r"^\s*RFC 3261\s+SIP: Session Initiation Protocol\s+June 2002\s*$", "", body, flags=re.M)
body = body.replace("\x0c", "")
body = re.sub(r"^\s*=+ \[(?:结束)?更新块 .*?\] =+\s*$", "", body, flags=re.M)
body = re.sub(r"^\s*(依据|对象|类型|说明)\s*:\s*.*$", "", body, flags=re.M)
body = re.sub(r"^\s*-{5,}\s*$", "", body, flags=re.M)

t = md.find("## Table of Contents")
u = md.find('<a id="sec-1"></a>')
md2 = md[:t] + md[u:]
md2 = re.sub(r'<a id="[^"]+"></a>', "", md2)
for x in ("```text", "```abnf", "```"):
    md2 = md2.replace(x, "")
md2 = re.sub(r"^>\s?", "", md2, flags=re.M)
md2 = re.sub(r"^#{1,6}\s+", "", md2, flags=re.M)
md2 = re.sub(r"^\s*-\s+", "", md2, flags=re.M)
md2 = re.sub(r"^\s*\d+\.\s+", "", md2, flags=re.M)
md2 = md2.replace("**", "")
md2 = md2.replace("&lt;", "<").replace("&gt;", ">")
md2 = md2.replace("\\*", "*").replace("\\_", "_").replace("\\\\", "\\")
md2 = md2.replace("<", " < ").replace(">", " > ").replace("`", " ")


def words(t):
    t = t.replace("-", " ")
    return re.findall(r"[A-Za-z][A-Za-z0-9_']*|\d+", t)


ws, wm = words(body), words(md2)
cw, cm = Counter(ws), Counter(wm)
print("src", len(ws), "md", len(wm))
print("missing", sum((cw - cm).values()), (cw - cm).most_common(25))
print("extra  ", sum((cm - cw).values()), (cm - cw).most_common(25))
