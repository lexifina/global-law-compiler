"""Processing instructions of a Formex file: amendment marks (CLG.MDFO opens, CLG.MDFC closes, paired by
ID/IDREF) and page marks. Read with the scanner's own token pattern, so a PI inside a comment or CDATA
section is never taken for one."""
import re
from .scan import TOK, xml_refs

PI = re.compile(rb"<\?(\S+?)(?=\s|\?>)(.*?)\?>", re.S)  # XML 1.0 [16-17]: the whole Name is the target
PATTR = re.compile(rb"([\w.:-]+)\s*=\s*(?:\"([^\"]*)\"|'([^']*)')")


def pis(data):
    """-> [(byte position, target, {attr: value})] for each processing instruction, in document order."""
    out = []
    for m in TOK.finditer(data):
        if data.startswith(b"<?", m.start()):
            p = PI.match(data, m.start())
            if not p:
                continue
            a = {}
            for x in PATTR.finditer(p.group(2)):
                v = x.group(2) if x.group(2) is not None else x.group(3)
                a.setdefault(x.group(1).decode(), xml_refs(v.decode("utf-8")))
            out.append((m.start(), p.group(1).decode("utf-8", "replace"), a))
    return out


def pair_detail(pl):
    """Amendment marks paired by ID/IDREF, conserving every marker.
    -> {"spans": [(open_pos, close_pos, attrs)], "orphan_close": [pos], "orphan_open": [pos],
        "ambiguous": [{"id", "opens": [pos], "close": pos|None}]}.
    An ID reused after its close is a valid new span. An ID opened again while still open is a duplicate:
    its pairing is withheld (reported under "ambiguous", never paired) and all its markers are kept.
    Where opener and closer both carry ID and IDREF, the link must be reciprocal (opener IDREF == closer
    ID); a contradiction is withheld under "conflict" and both markers count as unmatched."""
    opened, spans, oc, amb = {}, [], [], []
    conflict = []
    for pos, tgt, a in pl:
        if tgt == "CLG.MDFO":
            opened.setdefault(a.get("ID") or a.get("IDREF") or "#%d" % pos, []).append((pos, a))
        elif tgt == "CLG.MDFC":
            k = a.get("IDREF") or a.get("ID")
            o = opened.pop(k, None)
            if o is None:
                oc.append(pos)
            elif len(o) == 1:
                oa = o[0][1]
                # explicit reciprocal link: the opener's IDREF must name the closer's ID where both are given
                if oa.get("ID") and oa.get("IDREF") and a.get("ID") and a.get("IDREF") and oa["IDREF"] != a["ID"]:
                    conflict.append({"id": k, "open": o[0][0], "close": pos,
                                     "open_idref": oa["IDREF"], "close_id": a["ID"]})
                else:
                    spans.append((o[0][0], pos, oa))
            else:
                amb.append({"id": k, "opens": [x[0] for x in o], "close": pos})
    oo = []
    for k, o in opened.items():
        if len(o) == 1:
            oo.append(o[0][0])
        else:
            amb.append({"id": k, "opens": [x[0] for x in o], "close": None})
    spans.sort()
    return {"spans": spans, "orphan_close": oc, "orphan_open": sorted(oo), "ambiguous": amb,
            "conflict": conflict}


def unmatched_count(d):
    """Markers not in a span: orphans plus every marker of an ambiguous (duplicate-ID) group."""
    return (len(d["orphan_close"]) + len(d["orphan_open"])
            + sum(len(g["opens"]) + (g["close"] is not None) for g in d["ambiguous"])
            + 2 * len(d.get("conflict", ())))


def pairs(pl):
    """-> (spans, unmatched count); len(marks) == 2 * len(spans) + unmatched for amendment marks."""
    d = pair_detail(pl)
    return d["spans"], unmatched_count(d)
