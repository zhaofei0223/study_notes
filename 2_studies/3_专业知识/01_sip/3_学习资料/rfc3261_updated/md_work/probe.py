# -*- coding: utf-8 -*-
"""Heuristic block classifier with diagnostics (development version)."""
import io, os, re, json

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(io.open(os.path.join(BASE, "md_work", "blocks.json"), encoding="utf-8"))
blocks = DATA["body"]

ART_RE = re.compile(r"(\|\s*$|^\s*[|+]|^\s*\+[-=]|[-=]{4,}|<[-=]{2,}|[-=]{2,}>|\+--|--\+|\.{4,})")
ABNF_RE = re.compile(r"^\s*[A-Za-z][A-Za-z0-9-]*\s*=\s*\S")
HDR_RE = re.compile(r"^\s*[A-Za-z][A-Za-z0-9-]*\s*:\s*\S")
MSG_RE = re.compile(r"^\s*(?:SIP/2\.0\s+\d{3}|(?:[A-Z]{3,8})\s+\S+\s+SIP/2\.0|SIP/2\.0/UDP|sip:|sips:)")
CODEWORD_RE = re.compile(r"^\s*(?:INVITE|ACK|BYE|CANCEL|REGISTER|OPTIONS)\b")


def indent(l):
    return len(l) - len(l.lstrip(" "))


def features(lines):
    inds = [indent(l) for l in lines]
    lens = [len(l) for l in lines]
    nn = [l for l in lines if l.strip()]
    art = sum(1 for l in lines if ART_RE.search(l))
    abnf = sum(1 for l in lines if ABNF_RE.match(l))
    hdr = sum(1 for l in lines if HDR_RE.match(l))
    msg = sum(1 for l in lines if MSG_RE.match(l))
    inner2 = sum(1 for l in lines if re.search(r"\S {2,}\S", l))
    r = dict(n=len(nn), inds=sorted(set(inds)), minind=min(inds), maxlen=max(lens),
             art=art, abnf=abnf, hdr=hdr, msg=msg, inner2=inner2,
             wrap=sum(1 for l in lens[:-1] if 58 <= l <= 78) / max(1, len(lens) - 1))
    return r


def looks_prose(f):
    if f["art"] or f["abnf"] or f["msg"]:
        return False
    if f["hdr"] >= 2:
        return False
    if len(f["inds"]) != 1:
        return False
    if f["maxlen"] > 79:
        return False
    if f["inner2"] > max(1, f["n"] // 3):
        return False
    if f["n"] >= 3 and f["wrap"] < 0.5:
        return False
    return True


amb = []
for idx, b in enumerate(blocks):
    if b["kind"] in ("upd", "heading"):
        continue
    lines = b["lines"]
    f = features(lines)
    prose = looks_prose(f)
    old = b["kind"]
    new = "prose" if prose else ("list" if re.match(r"^\s*(?:o|[-*])\s\s", lines[0]) or re.match(r"^\s*\d+\.\s", lines[0]) else "literal")
    if new != old:
        amb.append((idx, old, new, f, lines))

print("changes", len(amb))
for idx, old, new, f, lines in amb[:60]:
    print("=== idx", idx, old, "->", new, {k: f[k] for k in ("n", "inds", "minind", "maxlen", "art", "abnf", "hdr", "msg", "inner2", "wrap")})
    for l in lines[:8]:
        print("   |" + l[:88])
