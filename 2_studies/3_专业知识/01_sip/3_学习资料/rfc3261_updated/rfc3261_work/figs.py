# -*- coding: utf-8 -*-
import re

_FOOT = re.compile(r"(Sparks & Zourzouvillys|RFC 6026\s|Standards Track|\[Page \d+\])")


def fig_between(path, start_sub, end_sub):
    raw = open(path, encoding="utf-8", errors="replace").read().splitlines()
    si = next(i for i, l in enumerate(raw) if start_sub in l)
    ei = next(i for i, l in enumerate(raw) if end_sub in l and i > si)
    out = []
    for l in raw[si + 1: ei + 1]:
        l = l.replace("\x0c", "")
        if not l.strip():
            continue
        if _FOOT.search(l):
            continue
        out.append(l.rstrip())
    return out
