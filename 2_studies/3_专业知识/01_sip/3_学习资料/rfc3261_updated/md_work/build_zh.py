# -*- coding: utf-8 -*-
"""Build the Chinese markdown edition: RFC3261-updated.zh.md"""
import io, os, re, json, sys
import common, render

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = common.DATA
blocks = [b for b in DATA["body"]]

while blocks and blocks[0]["kind"] == "literal" and all(set(l.strip()) <= set("=") for l in blocks[0]["lines"]):
    blocks.pop(0)
if blocks and blocks[0]["kind"] == "literal" and blocks[0]["lines"][0].strip() == "SIP: Session Initiation Protocol":
    blocks.pop(0)

zh_map = {}
p = os.path.join(BASE, "md_work", "zh_map.json")
if os.path.exists(p):
    zh_map = {int(k): v for k, v in json.load(io.open(p, encoding="utf-8")).items()}

heads = render.anchors_map(blocks)
body_md = render.render(blocks, heads, zh=zh_map)
upd_ids = [b["upd"]["id"] for b in blocks if b["kind"] == "upd"]


def index_md(ids, prefix="更新块"):
    return "\n".join("- [%s %s](#%s)" % (prefix, uid, render.upd_anchor(uid)) for uid in ids)


front = [common.ZH_INTRO]
front.append(common.ZH_INDEX_TITLE)
front.append(common.recs_table(DATA["recs"], zh=True))
front.append("")
front.append(common.ZH_BLOCK_INDEX_TITLE)
front.append(index_md(upd_ids))
front.append("")
front.append(common.ZH_RFC_BANNER)

tail_md = common.tail_to_md(DATA["tail"])
doc = "\n".join(front) + "\n" + body_md + "\n" + "---\n\n## 附录 U（本整合版追加）：更新 RFC 引入的新 SIP 要素汇总\n\n" + tail_md + "\n"
# 术语统一：早期更新块/标题用“头域”，统一为“头字段”
doc = doc.replace("头域", "头字段")
out = os.path.join(BASE, "RFC3261-updated.zh.md")
io.open(out, "w", encoding="utf-8", newline="\n").write(doc)
print("written", out, len(doc), "chars;", doc.count("\n"), "lines; zh units", len(zh_map))
