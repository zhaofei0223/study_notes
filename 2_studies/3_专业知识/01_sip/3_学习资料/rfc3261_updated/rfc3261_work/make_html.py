# -*- coding: utf-8 -*-
import html, io, os, re, sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
from edits_1 import EDITS_1
from edits_2 import EDITS_2
from edits_3 import EDITS_3

TXT = os.path.join(BASE, "rfc3261-updated.txt")
OUT = os.path.join(BASE, "rfc3261-updated.html")

RE_BEGIN = re.compile(r"^\s*=+ \[更新块 (.+?)\] =+\s*$")
RE_END = re.compile(r"^\s*=+ \[结束更新块 (.+?)\] =+\s*$")
RE_SEP = re.compile(r"^\s*-{20,}\s*$")

CSS = """
:root{--bg:#f7f6f2;--card:#ffffff;--ink:#1d2329;--muted:#5b6570;--line:#ddd8cc;
--rfcfg:#fbfaf6;--updbg:#fff8e8;--updline:#e0a526;--updhdr:#7a4b00;--accent:#0b5c8a;}
@media (prefers-color-scheme: dark){:root{--bg:#12161a;--card:#1a2026;--ink:#e6e9ec;
--muted:#9aa5ae;--line:#2b343c;--rfcfg:#181d22;--updbg:#241d10;--updline:#d9a441;
--updhdr:#ffd58a;--accent:#6fb7dc;}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
font:14px/1.6 "Segoe UI","PingFang SC","Microsoft YaHei",system-ui,sans-serif}
.top{position:sticky;top:0;z-index:9;background:var(--card);border-bottom:1px solid var(--line);
display:flex;gap:18px;align-items:center;padding:10px 20px;flex-wrap:wrap}
.top b{font-size:15px}
.top a{color:var(--accent);text-decoration:none;font-size:13px}
.wrap{max-width:1180px;margin:0 auto;padding:22px 20px 80px}
.hero{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:20px 24px;margin-bottom:18px}
.hero h1{margin:0 0 6px;font-size:22px}
.hero .sub{color:var(--muted);margin-bottom:14px}
.hero pre{white-space:pre-wrap;margin:0;font:13px/1.65 Consolas,"Courier New",monospace;color:var(--ink)}
.rfc{white-space:pre-wrap;margin:0;font:12.5px/1.45 Consolas,"Courier New",monospace;
background:var(--rfcfg);border:1px solid var(--line);border-radius:8px;padding:14px 16px}
.upd{background:var(--updbg);border:1px solid var(--updline);border-left:6px solid var(--updline);
border-radius:8px;margin:14px 0;overflow:hidden}
.upd .h{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap;
padding:8px 14px;background:color-mix(in srgb,var(--updline) 16%,transparent);
border-bottom:1px solid var(--updline)}
.upd .h .k{font-weight:700;color:var(--updhdr);font:600 13px/1.4 Consolas,monospace}
.upd .h .t{color:var(--ink);font-size:13px}
.upd .meta{padding:8px 14px 4px;font:12.5px/1.6 Consolas,monospace;color:var(--muted)}
.upd .meta div{margin:1px 0}
.upd pre{white-space:pre-wrap;margin:6px 0 0;padding:6px 14px 12px;
font:12.5px/1.5 Consolas,"Courier New",monospace;color:var(--ink)}
.toc{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px 20px;margin-bottom:18px}
.toc h2{margin:0 0 8px;font-size:16px}
.toc ol{margin:0;padding-left:22px;columns:2;column-gap:32px}
.toc li{font-size:12.5px;margin:2px 0;break-inside:avoid}
.toc a{color:var(--accent);text-decoration:none}
.toc a:hover{text-decoration:underline}
@media (max-width:760px){.toc ol{columns:1}}
.addr{color:var(--muted);font-size:12.5px;margin-top:10px}
.docbox{height:86vh;overflow:auto;border:1px solid var(--line);border-radius:10px;background:var(--card);padding:14px 16px}
.docbox .rfc{border:none;padding:0;margin:0;border-radius:0}
"""


def esc(s):
    return html.escape(s, quote=False)


def main():
    lines = io.open(TXT, encoding="utf-8").read().split("\n")
    # split front matter at the banner line
    banner = "以下为 RFC 3261 原文(已插入更新块)"
    bi = next(i for i, l in enumerate(lines) if l.strip() == banner)
    front = lines[:bi + 2]
    body = lines[bi + 2:]

    meta_by_key = {}
    for e in EDITS_1 + EDITS_2 + EDITS_3:
        meta_by_key[e.key] = e

    out = []
    A = out.append
    A("<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'>")
    A("<meta name='viewport' content='width=device-width,initial-scale=1'>")
    A("<title>RFC 3261 整合更新版 (含 21 份 Update RFC)</title>")
    A("<style>%s</style></head><body>" % CSS)
    A("<div class='top'><b>RFC 3261 整合更新版</b>"
      "<a href='#updates'>更新清单(21)</a><a href='#toc'>更新块索引</a>"
      "<a href='#doc'>RFC 3261 正文(已合入)</a><a href='#appendix'>附录 U</a></div>")
    A("<div class='wrap'>")

    # front matter: split into hero (before 更新清单) and cards
    text = "\n".join(front).rstrip()
    A("<section class='hero' id='updates'><pre>%s</pre></section>" % esc(text))

    # toc from meta
    A("<nav class='toc' id='toc'><h2>更新块索引 (47 个，按正文位置排序)</h2><ol>")
    seq = []
    for i, l in enumerate(body):
        m = RE_BEGIN.match(l)
        if m:
            seq.append((m.group(1), i))
    for key, _ in seq:
        e = meta_by_key.get(key)
        tgt = e.target if e else ""
        A("<li><a href='#u-%s'>%s</a> — %s</li>" % (key.replace("/", "-").replace(".", "-"), esc(key), esc(tgt)))
    A("</ol></nav>")

    A("<div class='docbox' id='doc'><section>")
    buf = []

    def flush():
        if not buf:
            return
        t = "\n".join(buf).strip("\n")
        if t.strip():
            A("<pre class='rfc'>%s</pre>" % esc(t))
        buf.clear()

    i = 0
    n = len(body)
    while i < n:
        m = RE_BEGIN.match(body[i])
        if not m:
            buf.append(body[i])
            i += 1
            continue
        flush()
        key = m.group(1)
        e = meta_by_key.get(key)
        # collect until END
        j = i + 1
        while j < n and not RE_END.match(body[j]):
            j += 1
        inner = body[i + 1:j]
        meta_lines, content = [], []
        in_content = False
        for l in inner:
            s = l.strip()
            if not s:
                if in_content:
                    content.append("")
                continue
            if not in_content and RE_SEP.match(s):
                in_content = True
                continue
            if in_content:
                content.append(l.strip("\n"))
            else:
                meta_lines.append(s)
        aid = key.replace("/", "-").replace(".", "-")
        A("<div class='upd' id='u-%s'>" % aid)
        A("<div class='h'><span class='k'>[更新块 %s]</span><span class='t'>%s</span></div>" %
          (esc(key), esc(e.target if e else "")))
        A("<div class='meta'>%s</div>" % "".join("<div>%s</div>" % esc(x) for x in meta_lines))
        A("<pre>%s</pre>" % esc("\n".join(x for x in content)))
        A("</div>")
        i = j + 1
    flush()
    A("</section></div>")

    # appendix already at end of body text (after RFC end); add anchor marker
    A("<p class='addr'>本页由 rfc3261.txt 与 21 份更新 RFC 自动整合生成，仅供阅读参考；"
      "规范文本以 RFC Editor 发布的各 RFC 原文为准。</p>")
    A("</div></body></html>")

    html_txt = "\n".join(out)
    html_txt = html_txt.replace("附录 U (本整合版追加)", "<span id='appendix'></span>附录 U (本整合版追加)", 1)
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(html_txt)
    print("html bytes:", len(html_txt.encode("utf-8")), "blocks:", len(seq))


if __name__ == "__main__":
    main()
