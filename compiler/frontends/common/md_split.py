"""Provisions marked by numbered markdown headings that a splitter did not open (F1, wave 2), on the chunk
dicts (path, label_raw, context, a, b: 0-based line ranges) of the land-act pattern families
(landact, repoact, repo_prov).

whole(lines, start, annex_line, plain=False) -> chunks | None
    A text held as one provision although it prints a count of provision headings ('## 1.' ... '## 19.',
    '## Článok 1' ..., '## 1-modda.' ...; common.md_series.whole_series). The text before the first
    heading is the preamble; an annex line that precedes a restarted count opens one annex chunk to the
    end. The print layout '<caption>' / '## N.' / 'N. text' is left to the corroborated readers. plain:
    designator lines without '#' ('Artículo I', 'Articolul 2') can be the count (common.md_series).
missed(lines, chunks) -> chunks
    Inside a provision whose first line reads as a marker, a heading line of the same kind (and level)
    continuing its count, below the number of the next provision of that kind, opens a provision; so
    does a count from 1 inside the preamble that leads up to the first provision. Chunks carrying
    reader-specific keys are left alone, and no address is opened twice.
"""
from __future__ import annotations

import re

from . import md_series as MDS

_STD = {"path", "label_raw", "context", "a", "b"}
_PREFIX = {"art": "art", "par": "par", "sec": "sec", "reg": "reg", "rule": "rule", "": "sec", "roman": "sec"}


def _num(m):
    return "%d%s" % (m.n, m.suffix)


def _prefix(m, path0=""):
    p = path0.split(":", 1)[0] if ":" in path0 else ""
    if p in ("art", "par", "sec", "reg", "rule"):
        return p
    return _PREFIX.get(m.kind, "art")


def whole(lines, start, annex_line, plain=False):
    run = MDS.whole_series(lines, start, annex_line, plain)
    if not run or any(m is not None and _echo(lines, i, m) for i, m in run):
        return None
    heads = _divisions(lines, start, run) if plain else {}
    chunks, ctx = [], []
    first = min([run[0][0]] + [d for d, _ in heads.get(0, [])])
    if any(x.strip() for x in lines[start:first]):
        chunks.append(dict(path=["pre"], label_raw=None, context=[], a=start, b=first))
    for k, (a, m) in enumerate(run):
        if heads.get(k):
            ctx = ["h0@%d" % heads[k][-1][0]]     # the division lines before it are the gap its heading reads
        nxt = run[k + 1][0] if k + 1 < len(run) else len(lines)
        b = heads[k + 1][0][0] if heads.get(k + 1) else nxt
        if m is None:
            chunks.append(dict(path=["ann:1"], label_raw=lines[a].strip().lstrip("#").strip(), context=[], a=a, b=b))
        else:
            chunks.append(dict(path=["%s:%s" % (_prefix(m), _num(m))], label_raw=m.printed, context=list(ctx), a=a, b=b))
    return chunks


def _divisions(lines, start, run):
    """{member index: [(line, text)]}: division heading lines ('Capitolul I', 'II. ПОСЕБАН ДЕО', with the one
    title line under them) right before a member, separated from the text before by nothing else."""
    out = {}
    for k, (i, m) in enumerate(run):
        if m is None:
            continue
        lo = run[k - 1][0] + 1 if k else start
        j, block = i - 1, []
        while j >= lo:
            t = lines[j]
            if not t.strip():
                j -= 1
                continue
            if MDS.division_line(t) and not MDS.marker(t, md=t.startswith("#")):
                block.insert(0, j)
                j -= 1
                continue
            # a title line under a division line: 'Capitolul I' / 'DISPOZIŢII GENERALE'
            if (j - 1 >= lo and MDS.division_line(lines[j - 1]) and not block and t.strip().isupper()
                    and len(t.strip()) <= 120):
                block.insert(0, j)
                j -= 1
                continue
            break
        if block:
            out[k] = [(x, lines[x]) for x in block]
    return out


def _echo(lines, i, m):
    """'## 2.' over '2. In this Act ...': a print layout the corroborated readers own (caption, echo, short title)."""
    if m.kind not in ("", "roman") or m.label.rstrip(".)") != m.printed:
        return False
    k = i + 1
    while k < len(lines) and not lines[k].strip():
        k += 1
    return k < len(lines) and bool(re.match(r"[0-9IVXLC]{1,5}[.)]", lines[k].strip()))


def _opener(lines, c):
    return MDS.marker(lines[c["a"]], md=False) if c["a"] < len(lines) else None


def missed(lines, chunks, provision):
    """provision(path) -> bool: the family's reading of a provision chunk."""
    marks = [(_opener(lines, c) if provision(c["path"]) and set(c) <= _STD else None) for c in chunks]
    taken = {(tuple(c["context"]), c["path"][0]) for c in chunks if c["path"]}
    out = []
    for k, c in enumerate(chunks):
        m0 = marks[k]
        pieces = []
        if m0 is not None:
            nxt = next((x for x in marks[k + 1:] if x is not None and x.kind == m0.kind), None)
            pieces = [(i, MDS.marker(lines[i])) for i in MDS.missed(lines, c["a"], c["b"], m0, nxt)]
        elif c["path"] == ["pre"] and set(c) <= _STD:
            nxt = next((x for x in marks[k + 1:] if x is not None), None)
            if nxt is not None and nxt.n > 1:
                cands = [(i, MDS.marker(lines[i])) for i in range(c["a"], min(c["b"], len(lines)))
                         if lines[i].startswith("#")]
                cands = [(i, m) for i, m in cands if m and m.kind == nxt.kind and (not nxt.level or m.level == nxt.level)]
                if cands and cands[0][1].n == 1 and not cands[0][1].suffix and all(
                        MDS.follows(p, q) for (_, p), (_, q) in zip(cands, cands[1:])) and MDS.follows(cands[-1][1], nxt):
                    pieces = cands
        pieces = [(i, m) for i, m in pieces
                  if (tuple(c["context"]), "%s:%s" % (_prefix(m, c["path"][0]), _num(m))) not in taken]
        if not pieces:
            out.append(c)
            continue
        first = pieces[0][0]
        if c["path"] != ["pre"] or any(x.strip() for x in lines[c["a"]:first]):
            out.append(dict(c, b=first))
        for n, (i, m) in enumerate(pieces):
            path = "%s:%s" % (_prefix(m, c["path"][0] if c["path"] != ["pre"] else ""), _num(m))
            taken.add((tuple(c["context"]), path))
            out.append(dict(path=[path] + (list(c["path"][1:]) if c["path"] != ["pre"] else []),
                            label_raw=m.printed, context=list(c["context"]), a=i,
                            b=pieces[n + 1][0] if n + 1 < len(pieces) else c["b"]))
    return out
