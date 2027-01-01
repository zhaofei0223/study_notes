# -*- coding: utf-8 -*-
"""Build the English markdown edition: RFC3261-updated.en.md"""
import io, os, re, json
import common, render

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = common.DATA
blocks = DATA["body"]
recs = DATA["recs"]
index = DATA["index"]

# drop the leading '====' banner lines and the plain-text title block
while blocks and blocks[0]["kind"] == "literal" and all(set(l.strip()) <= set("=") for l in blocks[0]["lines"]):
    blocks.pop(0)
# the centred title block (title page)
if blocks and blocks[0]["kind"] == "literal" and blocks[0]["lines"][0].strip() == "SIP: Session Initiation Protocol":
    blocks.pop(0)

heads = render.anchors_map(blocks)
body_md = render.render(blocks, heads)

# update block anchors in document order
upd_ids = [b["upd"]["id"] for b in blocks if b["kind"] == "upd"]


def index_md(ids, prefix="Update block"):
    return "\n".join("- [%s %s](#%s)" % (prefix, uid, render.upd_anchor(uid)) for uid in ids)


front = [common.EN_INTRO]
front.append(common.EN_INDEX_TITLE)
front.append(common.recs_table(recs, zh=False))
front.append("")
front.append(common.EN_BLOCK_INDEX_TITLE)
front.append(index_md(upd_ids))
front.append("")
front.append(common.EN_RFC_BANNER)

doc = "\n".join(front) + "\n" + body_md + "\n" + common.TAIL_EN
out = os.path.join(BASE, "RFC3261-updated.en.md")
io.open(out, "w", encoding="utf-8", newline="\n").write(doc)
print("written", out, len(doc), "chars,", doc.count("\n"), "lines")
