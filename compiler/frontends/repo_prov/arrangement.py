"""Sections of a whole-text act placed by its own arrangement of sections.

A commonwealth act copied as one text ("ARRANGEMENT OF SECTIONS", then the numbered captions,
then the preamble and the body) whose body numbers are damaged in the copy (a bare "1." printed
for 31, a number lost before its caption) is cut by the arrangement: each listed section is
found in the body, in order, by its number line ("17." / "17. text" / "17.1.") or by its caption
line. The rule applies only when every listed section is found, in strictly increasing order;
otherwise nothing changes. The caption line before a section belongs to the section; a PART
heading before it is a heading; the arrangement is a note; the text between the arrangement and
the first section is the preamble (the chunk's own piece); a SCHEDULE after the last section is
an annex. Nothing is invented: a section is a span of the copy, labelled as printed.
"""
from __future__ import annotations

import difflib
import re

ARRANGE = re.compile(r"^(?:ARRANGEMENT OF (?:SECTIONS|REGULATIONS|RULES)|Arrangement of (?:Sections|Regulations|Rules))\s*$")
ENTRY = re.compile(r"^(\d{1,3})\.\s*(\S.*)?$")
PART = re.compile(r"^(?:PART|Part)\s+(?:\d{1,3}|[IVXLC]+)\b.{0,100}$")
STOP = re.compile(r"^(?:Preamble|PREAMBLE|WHEREAS|Whereas|BE IT ENACTED|ENACTED)\b")
SCHED = re.compile(r"^(?:SCHEDULE|Schedule|FIRST SCHEDULE|SCHEDULES)\s*$")


def _norm(t):
    return re.sub(r"[^a-z]", "", t.lower())


def _like(a, b):
    a, b = _norm(a), _norm(b)
    return bool(a) and bool(b) and difflib.SequenceMatcher(None, a, b).ratio() >= 0.85


def entries(L, i0):
    """[(number, caption, line)] of the arrangement from line i0; end line."""
    out, n, i = [], 1, i0 + 1
    while i < len(L):
        t = L[i][2].strip()
        m = ENTRY.match(t)
        if m and int(m.group(1)) == n:
            cap, j = m.group(2) or "", i + 1
            if not cap:
                while j < len(L) and not L[j][2].strip():
                    j += 1
                if j >= len(L):
                    break
                cap, j = L[j][2].strip(), j + 1
            while (j < len(L) and L[j][2].strip() and not ENTRY.match(L[j][2].strip()) and not PART.match(L[j][2].strip())
                   and not STOP.match(L[j][2].strip()) and len(L[j][2].strip()) <= 120):
                cap, j = cap + " " + L[j][2].strip(), j + 1
            out.append((n, cap, i))
            n, i = n + 1, j
            continue
        if t and not PART.match(t) and t.upper() != "SECTION" and out and not m:
            break                                  # first line after the list that is not an entry
        i += 1
    return out, i


def _numline(t, n):
    return re.match(r"^%d\.(?:\s|$|\d|\()" % n, t) is not None


def anchors(L, i0, ents):
    """Line of each listed section's first line (caption or number line), or None."""
    pos, out = i0, []
    for k, (n, cap, _) in enumerate(ents):
        hit = None
        for j in range(pos, len(L)):
            t = L[j][2].strip()
            if not t:
                continue
            if _numline(t, n):
                p = j - 1
                while p >= pos and not L[p][2].strip():
                    p -= 1
                hit = p if p >= pos and _like(L[p][2], cap) else j
                # A variant section caption may score below the similarity cutoff.
                # Bound it on both sides: PART + uppercase title / caption / number.
                if (hit == j and p >= pos + 2 and PART.match(L[p-2][2]) and L[p-1][2].isupper()
                        and len(L[p-1][2]) <= 100 and re.match(r"^[A-Z]", L[p][2])
                        and len(L[p][2]) <= 160 and not L[p][2].isupper()):
                    hit = p
                break
            if len(t) <= 120 and _like(t, cap):
                nx = j + 1
                while nx < len(L) and not L[nx][2].strip():
                    nx += 1
                hit = j
                break
        if hit is None:
            return None
        out.append(hit)
        pos = hit + 1
        while pos < len(L) and (not L[pos][2].strip() or _numline(L[pos][2].strip(), n)):
            pos += 1
    return out


def split(A, s, e, c, lines_of, piece, seq, annex):
    """Pieces for [s, e) or None. lines_of, piece, seq, annex are embedded's helpers."""
    L = lines_of(A, s, e)
    i0 = next((i for i, x in enumerate(L) if ARRANGE.match(x[2].strip())), None)
    if i0 is None:
        return None
    ents, iend = entries(L, i0)
    if len(ents) < 3:
        return None
    an = anchors(L, iend, ents)
    if an is None or len(set(an)) != len(an):
        return None
    out = [piece("note", s, L[iend][0] if iend < len(L) else e, A, role="arrangement")]
    first = an[0]
    heads = []
    for a in an:                                   # a PART heading just before the section
        h = a
        p = a - 1
        while p >= 0 and (not L[p][2].strip() or (L[p][2].strip().isupper() and len(L[p][2].strip()) <= 100
                                                    and not PART.match(L[p][2].strip()))) and a - p <= 4:
            p -= 1
        if p >= 0 and PART.match(L[p][2].strip()) and a - p <= 4:
            h = p
        heads.append(h)
    out.append(piece("preamble", L[iend][0], L[heads[0]][0], A) if heads[0] > iend else None)
    for k, (a, h) in enumerate(zip(an, heads)):
        nxt = heads[k + 1] if k + 1 < len(an) else len(L)
        if h < a:
            out.append(piece("heading", L[h][0], L[a][0], A))
        stop = nxt
        if k + 1 == len(an):
            stop = next((j for j in range(a + 1, len(L)) if SCHED.match(L[j][2].strip())), len(L))
        end = L[stop][0] if stop < len(L) else e
        n = ents[k][0]
        out.append(piece("provision", L[a][0], end, A, label=str(n) + ".", path=["sec:%d" % n]))
        if k + 1 == len(an) and stop < len(L):
            out.append(annex(A, L[stop:], e))
    return seq(out)
