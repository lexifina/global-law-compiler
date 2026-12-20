"""Three node helpers that ee_git, jp_git, multilang and scripts each define in ids_bind.py with the
same body (compared as syntax trees on main 8189e73c). One copy here; a family may import it in place
of its own. Behaviour is unchanged, including replay() returning b"" for bytes that are not UTF-8
(common/replay_text.as_text raises instead; the two are not interchangeable).

  extent(n, ch)          [text, start, end] of a node: its first segment, or, when that segment carries
                         a role (4th field not None), the hull of its role pieces and its children's first
                         segments in the same text.
  own(data, seg, kids)   the node's own words: data[seg] minus the child segments that lie inside it,
                         pieces joined by a newline, decoded as UTF-8.
  replay(src)            the as_received rule (glcv C01): UTF-8, CR LF and CR to LF, NFC; b"" when the
                         source is not UTF-8.
"""
from __future__ import annotations

import unicodedata

__all__ = ["extent", "own", "replay"]


def extent(n, ch):
    sg = n["segments"]
    if len(sg[0]) < 4 or sg[0][3] is None:
        return sg[0]
    t = sg[0][0]
    xs = [s for s in sg if s[0] == t] + [c["segments"][0] for c in ch if c["segments"][0][0] == t]
    return [t, min(s[1] for s in xs), max(s[2] for s in xs)]


def own(data, seg, kids):
    a, b = seg[1], seg[2]
    parts, pos = [], a
    for k in sorted(kids, key=lambda s: s[1]):
        if k[0] == seg[0] and a <= k[1] <= k[2] <= b:
            parts.append(data[pos:k[1]]); pos = max(pos, k[2])
    parts.append(data[pos:b])
    return "\n".join(p.decode("utf-8") for p in parts if p)


def replay(src: bytes) -> bytes:
    try:
        s = src.decode("utf-8")
    except UnicodeDecodeError:
        return b""
    return unicodedata.normalize("NFC", s.replace("\r\n", "\n").replace("\r", "\n")).encode("utf-8")
