"""Structure rules of the decision segmenter (copied from prototypes/server/jud/ext/jx.py, measured;
corpus helpers dropped: the adapter reads files through compiler.frontends.courts.inventory).
A family = a list of structure rules and two citation patterns. Output per decision:
nodes [{kind,start,end,marker}] covering the whole text without gaps, citations [{type,raw,start,end}]."""
import re

def sp(words):
    """Regex for a heading that may be letter-spaced as published: sp("presudio je") matches "p r e s u d i o  j e"."""
    out = []
    for w in words.split(" "):
        out.append(r"[ \u00a0]?".join(re.escape(ch) for ch in w))
    return r"[ \u00a0]{0,3}".join(out)

class Rule:
    def __init__(self, kind, pattern, pick="first", flags=re.M, unless=(), after=0.0):
        # unless: kinds already found by earlier rules that switch this rule off; after: only matches past this share of the text
        self.kind, self.rx, self.pick, self.unless, self.after = kind, re.compile(pattern, flags), pick, unless, after

def word_end(text, a, b):
    """End of a marker that never splits a word. A match budget that stops inside a word of prose
    backs off to the last word boundary in the match (the introducer only); a match that is one
    word throughout runs on to the end of that word."""
    n = len(text)
    if not (a < b < n and text[b - 1].isalnum() and text[b].isalnum()):
        return b
    j = b
    while j > a and text[j - 1].isalnum():
        j -= 1
    if text[a:j].strip():
        while j > a and text[j - 1] in " \t\u00a0":
            j -= 1
        return j
    while b < n and text[b].isalnum():
        b += 1
    return b

def segment(text, rules, marker_filter=None):
    """Each chosen marker opens a node that runs to the next marker; text before the first marker is the header."""
    marks, found, n = [], set(), len(text)
    allowed = marker_filter(text) if marker_filter else None
    for r in rules:
        if any(k in found for k in r.unless):
            continue
        ms = [m for m in r.rx.finditer(text) if m.start() >= r.after * n
              and (allowed is None or allowed(m.start()))]
        if not ms:
            continue
        if r.pick == "first":
            ms = ms[:1]
        elif r.pick == "last":
            ms = ms[-1:]
        found.add(r.kind)
        for m in ms:
            a, b = m.start(), word_end(text, m.start(), m.end())
            marks.append((a, b, r.kind, text[a:b].strip()))   # the whole marker; never cut
    marks.sort()
    keep, last_end = [], -1
    for m in marks:                      # drop a marker that starts inside the previous marker
        if m[0] >= last_end:
            keep.append(m); last_end = m[1]
    nodes, pos = [], 0
    if not keep or keep[0][0] > 0:
        end = keep[0][0] if keep else len(text)
        nodes.append({"kind": "header" if keep else "unparsed", "start": 0, "end": end, "marker": ""})
    for i, m in enumerate(keep):
        end = keep[i + 1][0] if i + 1 < len(keep) else len(text)
        nodes.append({"kind": m[2], "start": m[0], "end": end, "marker": m[3]})
    return nodes

# The ordinal is read to its printed end: a held identifier may carry "-" (Czech "-st." opinions) and is never
# cut to a prefix; a token that does not end cleanly within the length bound is not matched at all.
# An ordinal wrapped after one of its dots onto the next line (…190917B1VR8.\n    17.0)) is read whole when the
# continuation starts with a digit and runs to the closing bracket or separator of the citation (FLAG-20261):
# the prefix before the line break is never emitted as an address of its own.
ECLI = re.compile(r"\bECLI:[A-Z]{2}:[A-Za-z0-9.]{1,7}:\d{4}:[A-Za-z0-9.\-]{0,60}[A-Za-z0-9](?![A-Za-z0-9\-]|\.[A-Za-z0-9])"
                  r"(?:\.[ \t]*\n[ \t]{0,16}\d[A-Za-z0-9.\-]{0,40}[A-Za-z0-9](?=[)\],;]))?")

def citations(text, leg_rx, case_rx):
    """Family patterns plus one common ECLI scan for every family (an ECLI is a decision citation whatever
    court wrote it). A terminal sentence dot is not part of the ECLI. Exact duplicate spans are kept once;
    a family match lying wholly inside an ECLI span, or starting where one starts, is that identifier and is dropped."""
    out = []
    for typ, rx in (("leg", leg_rx), ("case", case_rx)):
        if rx is None:
            continue
        for m in rx.finditer(text):
            out.append({"type": typ, "raw": m.group(0), "start": m.start(), "end": m.end()})
    ecli = [(m.start(), m.end()) for m in ECLI.finditer(text)]
    seen, res = set(), []
    for s, e in ecli:
        res.append({"type": "case", "raw": text[s:e], "start": s, "end": e})
        seen.add(("case", s, e))
    for c in out:
        key = (c["type"], c["start"], c["end"])
        if key in seen or any((s <= c["start"] and c["end"] <= e) or c["start"] == s for s, e in ecli):
            continue
        seen.add(key)
        res.append(c)
    res.sort(key=lambda c: (c["start"], c["end"]))
    return res

def bound(text, cits, nodes, fam):
    """A family citation never runs past the start of a section (FLAG-40199): a match that crosses a
    marker start is matched again with the text ending at that start (the pattern decides where the
    citation then ends; nothing is clipped blindly); no match there drops it. ECLI spans are not touched."""
    starts = sorted(n["start"] for n in nodes if n["start"] > 0)
    out = []
    for c in cits:
        cut = next((x for x in starts if c["start"] < x < c["end"]), None)
        rx = fam.get(c["type"]) if c["type"] in ("leg", "case") else None
        if cut is None or rx is None or c["raw"].startswith("ECLI:"):
            out.append(c); continue
        m = rx.match(text, c["start"], cut)
        if m is None:
            continue
        e = m.end()
        while e > c["start"] and text[e - 1].isspace():
            e -= 1
        if e > c["start"]:
            out.append(dict(c, raw=text[c["start"]:e], end=e))
    return out

def extract(text, fam):
    nodes = segment(text, fam["rules"], fam.get("marker_filter"))
    if fam.get("terminal_order"):
        fam["terminal_order"](text, nodes)
    cits = bound(text, citations(text, fam.get("leg"), fam.get("case")), nodes, fam)
    if fam.get("leg_filter"):            # family hook: drop the decision's own numbered order labels
        cits = fam["leg_filter"](text, cits, nodes)
    for c in cits:                       # attach each citation to the node that contains it
        for i, n in enumerate(nodes):
            if n["start"] <= c["start"] < n["end"]:
                c["node"] = i; break
    return {"nodes": nodes, "citations": cits}
