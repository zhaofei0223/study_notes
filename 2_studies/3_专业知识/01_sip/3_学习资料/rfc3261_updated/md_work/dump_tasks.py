# -*- coding: utf-8 -*-
"""Build translation task files from blocks2.json."""
import io, os, re, json

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = os.path.join(BASE, "md_work", "blocks2.json")
DATA = json.load(io.open(J, encoding="utf-8"))
blocks = DATA["body"]

# skip: leading banner literal blocks and the centred title block
start = 0
while blocks[start]["kind"] == "literal" and all(set(l.strip()) <= set("=") for l in blocks[start]["lines"]):
    start += 1
if blocks[start]["kind"] == "literal" and blocks[start]["lines"][0].strip() == "SIP: Session Initiation Protocol":
    start += 1
blocks = blocks[start:]

units = []
cur_head = ""
for i, b in enumerate(blocks):
    k = b["kind"]
    if k == "heading":
        cur_head = ((b.get("num") + " ") if b.get("num") else "") + b["title"]
        units.append({"i": i, "kind": "heading", "text": b["title"], "sec": cur_head})
    elif k == "prose":
        units.append({"i": i, "kind": "prose", "text": b["text"], "sec": cur_head})
    elif k == "list":
        units.append({"i": i, "kind": "list", "text": "\n".join(b["lines"]), "sec": cur_head})

print("units", len(units), "words", sum(len(u["text"].split()) for u in units))
print("largest", max(len(u["text"].split()) for u in units))

# group into chunks of ~900 words
chunks = []
cur = []
cw = 0
for u in units:
    w = len(u["text"].split())
    if cur and cw + w > 1650:
        chunks.append(cur)
        cur, cw = [], 0
    cur.append(u)
    cw += w
if cur:
    chunks.append(cur)
print("chunks", len(chunks), "max words", max(sum(len(x["text"].split()) for x in c) for c in chunks))

tdir = os.path.join(BASE, "md_work", "tasks")
os.makedirs(tdir, exist_ok=True)
manifest = []
for n, ch in enumerate(chunks, 1):
    lines = []
    for u in ch:
        lines.append("### [%d] %s  (section: %s)" % (u["i"], u["kind"], u["sec"]))
        lines.append(u["text"])
        lines.append("")
    fn = "task_%03d.txt" % n
    io.open(os.path.join(tdir, fn), "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    manifest.append({"file": fn, "ids": [u["i"] for u in ch], "words": sum(len(x["text"].split()) for x in ch)})
json.dump(manifest, io.open(os.path.join(BASE, "md_work", "manifest.json"), "w", encoding="utf-8"), indent=1)
print("wrote", len(manifest), "task files")
