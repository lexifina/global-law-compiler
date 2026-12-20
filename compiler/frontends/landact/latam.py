"""Latin American Spanish land acts (FX1, 18 Dec 2026).

mixed_whole(lines, start, annex_line) -> chunks | None
    A text held as one provision whose first article is printed under a markdown heading and the next ones as
    plain lines ('## Art.1º' / ').- PROHIBESE ...' / 'Art 2º).- En el caso ...'; San Francisco, Córdoba): read
    the plain article lines as headings of the same count and let common.md_split.whole decide, with all its
    rules (one count from 1, ascending one by one, at least two members, a restart only after an annex line).
    Only when the text prints at least one markdown article heading and one plain article line.
"""
from __future__ import annotations

import re

from ..common import md_series as MDS
from ..common import md_split

COUNTRIES = frozenset({"ar", "co", "mx", "cl", "py", "uy", "bo", "pe", "ve", "cr", "gt", "sv", "pr", "hn", "do",
                       "pa"})


def _plain_article(line):
    if not line.strip() or line.lstrip().startswith(("#", "“", '"', "«", ">")):
        return False
    m = MDS.marker(line, md=False)
    return bool(m and m.kind in MDS.ARTICLE_KINDS and MDS._plain_heading(line, m))


def mixed_whole(lines, start, annex_line):
    heads = [i for i in range(start, len(lines)) if lines[i].startswith("#")
             and (m := MDS.marker(lines[i])) and m.kind in MDS.ARTICLE_KINDS]
    plain = [i for i in range(start, len(lines)) if _plain_article(lines[i])]
    if not heads or not plain:
        return None
    level = len(lines[heads[0]]) - len(lines[heads[0]].lstrip("#"))
    as_heads = list(lines)
    for i in plain:
        as_heads[i] = "#" * level + " " + lines[i].strip()
    return md_split.whole(as_heads, start, annex_line)


_GIVEN = re.compile(r"^[-–—_=*\s.]*(?:DAD[AO]|Dad[ao])\s+(?:EN|en)\s+\S")
_END = ".;:!?)-–—”\""


def closing_start(A, r):
    """Byte offset where 'Dada en (la) Sala de Sesiones ...' opens the closing inside the act's last article when a
    rule of dashes is printed before it on the same line ('------ DADA EN SALA DE SESIONES DEL CONCEJO ...', Salta),
    which the shared closing reader does not read. The line follows a finished sentence."""
    s0, e0 = r
    try:
        text = A[s0:e0].decode("utf-8")
    except UnicodeDecodeError:
        return None
    pos, prev = s0, ""
    for k, ln in enumerate(text.split("\n")):
        t = ln.strip()
        if k and t and _GIVEN.match(t) and t[:1] in "-–—_=" and prev[-1:] in _END:
            return pos
        if t:
            prev = t
        pos += len(ln.encode("utf-8")) + 1
    return None
