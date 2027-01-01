from textwrap import dedent


class E:
    def __init__(self, key, rfc, target, kind, note, body, anchor, where="after", extra=None):
        self.key = key
        self.rfc = rfc
        self.target = target
        self.kind = kind
        self.note = note
        self.body = dedent(body).strip("\n")
        self.anchor = anchor
        self.where = where          # "after" | "before"
        self.extra = extra or []    # callables returning extra body lines


def render_block(e):
    lines = []
    lines.append("")
    lines.append("   ===================== [更新块 %s] =====================" % e.key)
    lines.append("   依据 : %s" % e.rfc)
    lines.append("   对象 : RFC 3261 %s" % e.target)
    lines.append("   类型 : %s" % e.kind)
    for i, nl in enumerate(e.note.split("\n")):
        lines.append(("   说明 : " if i == 0 else "          ") + nl)
    lines.append("   ---------------------------------------------------------------")
    for ln in e.body.splitlines():
        lines.append(("   " + ln) if ln.strip() else "")
    for fn in e.extra:
        for ln in fn():
            lines.append(("   " + ln) if ln.strip() else "")
    lines.append("   =================== [结束更新块 %s] ===================" % e.key)
    lines.append("")
    return lines
