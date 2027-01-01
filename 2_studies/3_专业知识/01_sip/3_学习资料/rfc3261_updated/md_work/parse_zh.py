# -*- coding: utf-8 -*-
"""Collect translated chunk files into zh_map.json and report progress."""
import io, os, re, json, glob

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZDIR = os.path.join(BASE, "md_work", "zh")
DATA = json.load(io.open(os.path.join(BASE, "md_work", "blocks2.json"), encoding="utf-8"))
blocks = DATA["body"]
start = 0
while blocks[start]["kind"] == "literal" and all(set(l.strip()) <= set("=") for l in blocks[start]["lines"]):
    start += 1
if blocks[start]["kind"] == "literal" and blocks[start]["lines"][0].strip() == "SIP: Session Initiation Protocol":
    start += 1
blocks = blocks[start:]

zh = {}
if os.path.isdir(ZDIR):
    for fn in sorted(glob.glob(os.path.join(ZDIR, "t_*.txt"))):
        txt = io.open(fn, encoding="utf-8").read().replace("\r\n", "\n")
        parts = re.split(r"^@@(\d+)\s+(heading|prose|list)\s*$", txt, flags=re.M)
        # parts = [pre, idx, kind, body, idx, kind, body...]
        for k in range(1, len(parts), 3):
            idx = int(parts[k])
            kind = parts[k + 1]
            body = parts[k + 2].strip("\n").strip()
            if idx in zh:
                raise SystemExit("duplicate block %d in %s" % (idx, fn))
            if idx >= len(blocks):
                raise SystemExit("bad index %d" % idx)
            if blocks[idx]["kind"] != kind:
                raise SystemExit("kind mismatch %d: %s vs %s (%s)" % (idx, kind, blocks[idx]["kind"], fn))
            zh[idx] = body

json.dump(zh, io.open(os.path.join(BASE, "md_work", "zh_map.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

units = [i for i, b in enumerate(blocks) if b["kind"] in ("heading", "prose", "list")]
missing = [i for i in units if i not in zh]
extra = [i for i in zh if i not in units]
print("translated %d / %d units; missing %d; extra %d" % (len(units) - len(missing), len(units), len(missing), len(extra)))
if missing:
    print("first missing:", missing[:10])
if extra:
    print("extra:", extra[:10])
