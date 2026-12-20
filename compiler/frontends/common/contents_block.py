"""Printed contents lists: find the run of lines that lists the provisions before the body.

A contents list repeats the body's provision labels; parsed as provisions it doubles the
count (B1.4) and puts the same heading text in two nodes (B1.3, B1.7). Rule (first version
from glc-f-repo-act 70c387a, passes.contents_runs, generalised):

  1. a heading line matching ``head_re`` alone on its line (CONTENTS, ARRANGEMENT OF
     SECTIONS, INDICE, OBSAH, 目次 ...), at or after ``start``;
  2. the first line within ``window`` lines after it for which ``key(line)`` is not None
     gives the first entry's key k0;
  3. the body starts where k0 is printed again; up to ``max_heads`` short non-label lines
     just above that line that repeat a contents line (body part headings) stay with the
     body; blank lines between belong to the contents run; when ``enacting_re`` is given
     and matches a line between the entries and that point, the body starts there;
  4. if k0 is never printed again and ``enacting_re`` is given, the body starts at the first
     line after the entries matching it (enacting words: 'BE IT ENACTED', 'The Minister ...
     in exercise of the powers', 'HAS ADOPTED THIS'); otherwise no contents run is reported.

Only the file's own lines are read; nothing is invented. ``key`` is the frontend's own label
reader (it must return None for cross-reference lines such as 第38条第1項第1号, see
glc-f-land-prov b157cbf). The caller emits lines [head, body_start) as one furniture node
(span name "contents") and drops provision chunks that start inside it.
"""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from typing import Callable, Hashable, Optional, Sequence

HEAD_RE = re.compile(
    r"^\s*(?:#+\s*)?(?:TABLE OF CONTENTS|Table of Contents|CONTENTS|Contents|"
    r"ARRANGEMENT OF (?:SECTIONS|REGULATIONS|RULES|CLAUSES|ARTICLES|PARAGRAPHS)|"
    r"Arrangement of (?:Sections|Regulations|Rules|Clauses|Articles)|"
    r"INDICE|Indice|ÍNDICE|Índice|SOMMAIRE|Sommaire|TABLE DES MATIÈRES|Table des matières|"
    r"INHALTSVERZEICHNIS|Inhaltsverzeichnis|INHALTSÜBERSICHT|Inhaltsübersicht|"
    r"OBSAH(?:\s+STRANA)?|Obsah|SPIS TREŚCI|Spis treści|SISUKORD|Sisukord|"
    r"ΠΙΝΑΚΑΣ ΠΕΡΙΕΧΟΜΕΝΩΝ|İÇİNDEKİLER|目\s*次|目\s*录|目\s*錄|차\s*례|목\s*차)\s*[.:]?\s*$")

_LEAD = re.compile(r"[\s.…·_]*[.…·_]{3,}[\s.…·_]*[^\s.…·_]{0,6}\s*$")
_DOTS = re.compile(r"(?:[.·_]{3,}|…(?:\s?…)+|…\s*\d+\s*$)")
_LEAD2 = re.compile(r"(?:\s*[.…·_]\s*){2,}\S{0,6}\s*$")


@dataclass(frozen=True)
class ContentsRun:
    head: int          # line index of the contents heading
    first: int         # line index of the first entry (key k0)
    body_start: int    # first line of the body; contents are lines [head, body_start)
    how: str           # "restart" (k0 printed again) or "enacting"


def toc_norm(line: str) -> str:
    """Line text without dot leaders and trailing page number, NFC, spaces folded, lower case."""
    s = unicodedata.normalize("NFC", line)
    s = _LEAD2.sub("", _LEAD.sub("", s)) if _DOTS.search(s) else s
    return re.sub(r"\s+", " ", s).strip().lower()


def find_contents(lines: Sequence[str], key: Callable[[str], Optional[Hashable]], *,
                  start: int = 0, head_re: re.Pattern = HEAD_RE, window: int = 60,
                  max_heads: int = 3, enacting_re: Optional[re.Pattern] = None
                  ) -> Optional[ContentsRun]:
    n = len(lines)
    h = next((i for i in range(start, n) if head_re.match(lines[i])), None)
    if h is None:
        return None
    f = next((i for i in range(h + 1, min(n, h + 1 + window)) if key(lines[i]) is not None), None)
    if f is None:
        return None
    k0 = key(lines[f])
    r = next((i for i in range(f + 1, n) if key(lines[i]) == k0), None)
    how = "restart"
    if r is None:
        if enacting_re is None:
            return None
        r = next((i for i in range(f + 1, n) if enacting_re.search(lines[i])), None)
        if r is None:
            return None
        how = "enacting"
    e, p, moved = r, r - 1, 0
    while p > f and moved < max_heads:
        ln = lines[p]
        if not ln.strip():
            p -= 1
            continue
        if key(ln) is not None or _DOTS.search(ln):
            break
        t = toc_norm(ln)
        if len(t) < 6 or not any(toc_norm(x).startswith(t) for x in lines[h + 1:p] if x.strip()):
            break                              # must repeat a line of the contents above it
        e, p, moved = p, p - 1, moved + 1
    while e < r and not lines[e].strip():
        e += 1
    if enacting_re is not None and how == "restart":   # enacting words end the contents
        z = next((i for i in range(f + 1, e) if enacting_re.search(lines[i])), None)
        e = z if z is not None else e
    return ContentsRun(h, f, e, how)


def drop_inside(chunks: list, a: int, b: int, new: list) -> list:
    """Chunks are dicts with line range a, b. Chunks starting in [a, b) are dropped, a chunk
    starting before a ends at a, ``new`` is added; result sorted by (a, col)."""
    out = []
    for c in chunks:
        if c["a"] < a:
            out.append(dict(c, b=min(c["b"], a)))
        elif c["a"] >= b:
            out.append(c)
    out.extend(new)
    return sorted(out, key=lambda c: (c["a"], c.get("col", 0)))
