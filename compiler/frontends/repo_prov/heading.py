"""Provision heading leaves (FLAG-60131).

Four layouts carry a provision heading that the tree can address without moving any byte:
- a numbered paragraph sign and inline caption in selected section-file exports;
- a local caption followed by a numbered Madde line;
- the label alone on the first line and a short title line right after it
  ("Artigo 2.\u00ba" / "Reservas", "\u00a7 3" / "Geltungsbereich");
- a markdown label line "# Section 1: Short Title" (heading after the colon on the same line).
heading_span returns the byte range of the heading text inside the provision [s, e), or None.
The provision keeps every other byte; the heading is a leaf child, so no byte is in two nodes.
"""
from __future__ import annotations

import re

from ..common import boundaries

LABEL_COLON = re.compile(r"^#{1,6}[ \t]*(?:section|article|art\.|rule|regulation|reg\.|clause|part|schedule|"
                         r"artigo|art\u00edculo|articolo|article|paragraph)[ \t]+[0-9A-Za-z][^:\n]{0,20}?[ \t]*:[ \t]*(\S[^\n]*?)[ \t]*$",
                         re.I)
NOT_TITLE = re.compile(r"^(?:[0-9(\[\u2022*\-\u2013\u2014]|[a-z]{1,3}[)\.]\s|<)")
END_PUNCT = (".", ";", ":", ",", "\u3002", "\uff1b", "\uff1a", "\uff0c", "\u3001", "\uff01", "\uff1f")
CJK = re.compile(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]")
CJK_MAX = 40                           # a CJK heading is short; a longer line is a sentence


def _lines(A: bytes, s: int, e: int):
    pos = s
    for ln in A[s:e].split(b"\n"):
        yield pos, pos + len(ln), ln
        pos += len(ln) + 1


def _title(t: str) -> bool:
    t = t.strip()
    if CJK.search(t) and len(t) > CJK_MAX:
        return False
    return (0 < len(t) <= 120 and not t.endswith(END_PUNCT) and not NOT_TITLE.match(t)
            and t[0].isalpha() and t[0] == t[0].upper())


ORD_TAIL = re.compile(r"^[ \t.\u00ba\u00aa\u00b0\u02da]*$")


def _label_alone(line: str, label: str) -> bool:
    """The line is the label alone, allowing ordinal marks the label drops ("Artigo 1." / "Artigo 1.\u00ba")."""
    a = line.strip().lstrip("#").strip()
    b = label.strip().lstrip("#").strip()
    return bool(b) and a.startswith(b) and bool(ORD_TAIL.match(a[len(b):]))


MADDE = re.compile(r'^((?:Madde|MADDE)\s+([0-9]{1,4}))\s*[–—-]\s*(?=\([0-9]+\)|[A-ZÇĞİÖŞÜ])')
PARA_LEAD = re.compile(r"^(\d+|[a-z])\s*[-–.)]\s")


def numbered_section(A, s, e, label, unit, chunk):
    """Section export: the title follows the label, not a numbered paragraph."""
    if not label or not label.startswith('§ ') or chunk.get('form') or chunk.get('contents'):
        return
    if unit == 'l:ee-local':
        key, suffix = 'para', '.'
    elif unit in ('s:ch-ag', 's:ch-lu', 's:ch-bs', 's:ch-zg'):
        key, suffix = 'art', ''
    elif unit == 's:de-nw':
        key, suffix = 'par', ''
    else:
        return
    m = re.fullmatch(r'§ ([1-9][0-9]*)' + re.escape(suffix), label)
    if (not m or chunk.get('path') != [key + ':' + m[1]] or not (chunk.get('file') or '').endswith(
            '/' + key + '-' + m[1].zfill(3) + '.md')):
        return
    lines = (x for x in _lines(A, s, e) if x[2].strip())
    a, _, raw = next(lines, (s, e, b''))
    _, _, body = next(lines, (e, e, b''))
    prefix = ('# ' + label + ' ').encode()
    if not raw.startswith(prefix) or not body or body.lstrip().startswith(b'#'):
        return
    if key == 'art' and not body.startswith(b'1 '):
        return
    title = raw[len(prefix):].rstrip().decode()
    if _title(title) and not title.startswith(' ') and not title.endswith(('!', '?')):
        return a + len(prefix), a + len(prefix) + len(title.encode())


def heading_span(A: bytes, s: int, e: int, label: str | None, *, caption=False, enclosed=False):
    if not label:
        return None
    it = [x for x in _lines(A, s, e) if x[2].strip()]
    if not it:
        return None
    a0, b0, l0 = it[0]
    try:
        t0 = l0.decode("utf-8").rstrip("\r")
    except UnicodeDecodeError:
        return None
    if label.startswith(('MADDE', 'Madde')) and len(it) >= 2 and _title(t0.rstrip().removesuffix(':')):
        article = MADDE.match(it[1][2].decode('utf-8', 'replace').strip())
        if article and article[1] == label:
            hs = a0 + len(t0.encode()) - len(t0.lstrip().encode())
            return hs, hs + len(t0.strip().encode())
    if (caption and len(it) >= 2 and _title(t0.rstrip().removesuffix(':'))
            and it[1][2].lstrip().startswith(label.encode())):
        hs = a0 + len(t0.encode()) - len(t0.lstrip().encode())
        return hs, hs + len(t0.strip().encode())
    m = LABEL_COLON.match(t0)
    if m and label in t0 and _title(m.group(1)):
        hs = a0 + len(t0[:m.start(1)].encode("utf-8"))
        return hs, hs + len(m.group(1).encode("utf-8"))
    if not _label_alone(t0, label) or len(it) < 3:
        return None                    # label not alone on its line, or no body after the title line
    a1, b1, l1 = it[1]
    try:
        t1 = l1.decode("utf-8").rstrip("\r")
    except UnicodeDecodeError:
        return None
    if t1.lstrip().startswith("#") or not _title(t1):
        return None
    if A[b1:b1 + 1] == b"\n":                    # a line directly below (no blank line) that starts in
        nxt = A[b1 + 1:e].split(b"\n", 1)[0]      # lower case continues the sentence: not a heading
        try:
            nt = nxt.decode("utf-8").strip()
        except UnicodeDecodeError:
            nt = ""
        if nt and nt[0].isalpha() and nt[0].islower():
            return None
        if nt and len(t1.strip()) > 60 and not PARA_LEAD.match(nt):
            return None                           # a long prose line wrapped onto the next line
    lead = len(t1) - len(t1.lstrip())
    hs = a1 + len(t1[:lead].encode("utf-8"))
    if enclosed and len(it) >= 4:
        # In a quoted agreement an existing heading can wrap by one
        # word. Extend only up to the first numbered paragraph, with no
        # blank line or separate marker between the label and paragraph.
        a2, b2, l2 = it[2]
        a3, _, l3 = it[3]
        word = l2.decode('utf-8', 'replace').strip()
        if (b0 + 1 == a1 and b1 + 1 == a2 and b2 + 1 == a3 and l3.lstrip().startswith(b'1. ')
                and word.isalpha() and word.istitle() and boundaries._caption(t1.strip() + ' ' + word)
                and not boundaries.absorb.match_line(word)):
            return hs, a2 + len(l2.rstrip())
    return hs, hs + len(t1.strip().encode("utf-8"))


def mark_roles(nodes):
    """A provision that holds a heading leaf keeps its other bytes as role-marked own pieces
    (table 2, segments: lead_in before the first child, between, closing after the last), so the
    extent is unchanged and no byte is in two nodes. Run after the hulls are set."""
    kids = {}
    for n in nodes:
        if n.get("parent_key") is not None:
            kids.setdefault(n["parent_key"], []).append(n)
    for n in nodes:
        ch = kids.get(n["node_key"])
        if not ch or n["kind"] != "provision" or len(n["segments"]) != 1:
            continue
        th, s, e, _ = n["segments"][0]
        cut = sorted((c["segments"][0][1], c["segments"][0][2]) for c in ch if c["segments"])
        pieces, pos = [], s
        for cs, ce in cut:
            if cs > pos:
                pieces.append((pos, cs))
            pos = max(pos, ce)
        if pos < e:
            pieces.append((pos, e))
        if not pieces:
            continue
        first, last = cut[0][0], max(ce for _, ce in cut)
        n["segments"] = [[th, a, b, "lead_in" if b <= first else "closing" if a >= last else "between"]
                         for a, b in pieces]


def own_spans(n, has_kids):
    """Byte ranges a node owns itself: the whole extent of a leaf, the role pieces of a holder."""
    if not has_kids:
        return [(n["segments"][0][1], n["segments"][0][2])]
    return [(s, e) for _, s, e, r in n["segments"] if r is not None]
