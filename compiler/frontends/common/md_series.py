"""Numbered markdown headings that open provisions (failure class F1, wave 2).

A file marks its provisions with markdown headings ('## 1.', '## Článok 1', '## Члан 1', '## 1-modda.',
'### 1 §', '## Section 2', '## Art. 1º'), yet a family splitter can hold the whole act as one provision,
or leave the next provision's heading inside the one before it. This module reads those headings and
the count they continue; each family decides where to apply it.

marker(line, md=True) -> Mark | None
    A heading line read as a provision marker: level (number of '#', 0 for a plain line when md=False),
    kind (a normalised designator: 'art', 'sec', 'par' for '§', 'clan', 'pasal', ..., '' for a bare
    number), number and suffix. Division words (chapter, part, title, Díl, Hoofdstuk ...), annex words,
    quoted headings ('## “Sec. 162-202.'), multi-level numbers ('## 1.1', '## 9-10.01'), padded print
    markers ('## §    4.') and markers read on in lower case ('## Pasal 2 ayat (2)') are not markers.
    A bare number needs its stop ('## 1.' or '## 1)'): '## 72' is a page number.
follows(prev, cur, gap=0) -> bool
    cur continues the count after prev: n+1 (up to n+1+gap), or the same number with the next letter
    suffix (3 -> 3a -> 3b -> 4).
whole_series(lines, start, annex_line=None, plain=False) -> list[(line, Mark)] | None
    For a text held as one provision: the provision headings, being one (level, kind) count that starts at
    1 (or I), ascends one by one (3, 3a, 4) and has at least two members (where an article designator is
    printed, only article counts: '§ 1º' under 'Art. 1º' is a paragraph); the same number again is a
    repeated heading. Several kinds counting from 1: the longest count wins, ties refuse. A later count of
    the same kind restarting at 1 needs an annex line (annex_line(text)) before it, returned as
    (line, None) and ending the series; otherwise that kind is not read.
missed(lines, a, b, opener, nxt=None) -> list[line]
    Inside one provision [a, b) whose first line reads as `opener`: the heading lines of the same kind (and
    the same level when the opener is a heading) that continue its count one by one, only when the number
    `nxt` of the next provision of that kind continues theirs (no inference from one neighbour).
Nothing here edits text: families slice their own byte ranges at the returned lines.
"""
from __future__ import annotations

import re
from typing import NamedTuple, Optional

_HEAD = re.compile(r"^(#{1,6})[ \t]+(\S.*?)\s*$")
_PLAIN = re.compile(r"^[ \t]*(?:\*\*)?[ \t]*(\S.*?)\s*$")
_QUOTE = "“”„«»‘’\"'"
_ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}

# provision designators -> kind
_KINDS = {
    "art": "art", "art.": "art", "article": "art", "artículo": "art", "articulo": "art", "artigo": "art",
    "articolo": "art", "artikel": "art", "artikkel": "art", "artykuł": "art", "articolul": "art",
    "artikla": "art", "artiklan": "art", "članak": "clan", "član": "clan", "člen": "clan", "чл.": "clan",
    "член": "clan", "члан": "clan", "článok": "clanok", "článek": "clanok", "статья": "st", "стаття": "st",
    "стаття.": "st", "pasal": "pasal", "điều": "dieu", "section": "sec", "sec.": "sec", "regulation": "reg",
    "reg.": "reg", "rule": "rule", "clause": "clause", "paragraph": "para", "paragraf": "par", "§": "par",
    "neni": "neni", "madde": "madde", "maddə": "madde", "mukhli": "mukhli", "მუხლი": "mukhli",
    "hoddes": "art",
}
# number-first designators: '1-modda.', '1 §', '1 straipsnis.', '1. pants', '1. gr.', '1 artikla'
_SUFFIX_KINDS = {"modda": "modda", "§": "par", "straipsnis": "straipsnis", "pants": "pants", "gr.": "gr",
                 "gr": "gr", "pykälä": "par", "cikk": "cikk", "artikla": "art"}
_DIVISION = re.compile(
    r"(?i)^(?:chapter|part|title|titre|título|titulo|capítulo|capitulo|chapitre|kapitel|kapitola|hoofdstuk|"
    r"afdeling|titel|deel|díl|dil|hlava|oddiel|oddíl|rozdział|rozdzial|dział|dzial|bab|bagian|glava|глава|"
    r"раздел|розділ|главa|kreu|pjesa|book|livre|libro|buch|abschnitt|unterabschnitt|sección|seccion|"
    r"subsección|teil|division|subdivision|schedule|annex|annexe|anexo|anlage|anhang|appendix|bijlage|"
    r"příloha|priloha|príloha|załącznik|zalacznik|lampiran|allegato|prilog|прилог|приложение|додаток)\b")
_NUM = r"(?P<n>[1-9][0-9]{0,3})(?P<s>[a-z]{0,2})(?![0-9])|(?P<r>[IVXLC]{1,7})(?![A-Za-z0-9])"
_FIRST = re.compile(r"^(?P<w>§|[^\W\d_][^\W\d_.,]{0,13}\.?,?)[ \t ]*(?:" + _NUM + r")"
                    r"(?P<o>[ \t]?[º°ºo](?![A-Za-z]))?(?P<t>[ \t]*[.:)\-–—,]|[ \t]|$)")
_AFTER = re.compile(r"^(?P<n>[1-9][0-9]{0,3})(?P<s>[a-z]?)(?:[ \t]*-[ \t]*|\.?[ \t]+)(?P<w>modda|§|straipsnis|pants|"
                    r"gr\.?|pykälä|cikk|artikla)(?=[.:\s]|$)", re.I)
_BARE = re.compile(r"^(?:" + _NUM + r")(?P<t>[.)])(?=[ \t]|$)")


ARTICLE_KINDS = {"art", "clan", "clanok", "st", "pasal", "dieu", "madde", "modda", "straipsnis", "pants", "gr",
                 "neni", "mukhli", "cikk"}


class Mark(NamedTuple):
    level: int        # '#' count; 0 for a plain line
    kind: str
    n: int
    suffix: str
    label: str        # the heading text without '#'
    printed: str      # the marker as printed ('Článok 1', '1-modda', '§ 3a', '1')


def _roman(r: str) -> Optional[int]:
    v = [_ROMAN[c] for c in r]
    total = sum(-x if i + 1 < len(v) and x < v[i + 1] else x for i, x in enumerate(v))
    return total if 0 < total < 400 and _to_roman(total) == r else None


def _to_roman(n: int) -> str:
    out = ""
    for v, s in ((100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out += s
            n -= v
    return out


def marker(line: str, md: bool = True) -> Optional[Mark]:
    if md:
        m = _HEAD.match(line)
        if not m:
            return None
        level, text = len(m.group(1)), m.group(2)
    else:
        if line.lstrip().startswith("#"):
            return marker(line, True)
        m = _PLAIN.match(line)
        if not m:
            return None
        level, text = 0, m.group(1)
    text = text.strip("*").strip()
    if not text or text[0] in _QUOTE or _DIVISION.match(text):
        return None
    f = _AFTER.match(text)
    if f and text[f.end():].lstrip(" .:")[:1].islower():
        return None                               # '2 straipsnis pagrindinės ...': read on in lower case
    if f:
        kind = _SUFFIX_KINDS.get(f.group("w").lower().rstrip(".") if f.group("w") != "§" else "§")
        if kind is None:
            kind = _SUFFIX_KINDS.get(f.group("w").lower())
        return Mark(level, kind or f.group("w").lower(), int(f.group("n")), f.group("s").lower(), text,
                    text[:f.end()].rstrip(" .:"))
    f = _FIRST.match(text)
    w = f.group("w") if f else ""
    kind = (_KINDS.get(w.lower()) or _KINDS.get(w.lower().rstrip(".,")) or _KINDS.get(w.lower().rstrip(","))) if f else None
    if kind is not None:                          # an unknown word ('I' of 'II. Allgemeines') falls to the bare reading
        if re.search(r"[ \t\u00a0]{2}", text[len(w):f.start("n") if f.group("n") else f.start("r")]):
            return None                           # '§    4.': a padded two-column print marker, left to its readers
        rest = text[f.end():]
        if rest.lstrip()[:1].islower():
            return None                           # 'Pasal 2 ayat (2)', '§ 2. ust. 2': a reference, not a heading
        if f.group("t") in ("-", "–", "—") and re.match(r"[ \t]*[0-9]", rest):
            return None                           # '9-10.01', 'Sec. 20-141-11': a code number
        if f.group("t") == "." and re.match(r"[0-9]", rest):
            return None                           # 'Section 2.1.3': a multi-level number
        n = int(f.group("n")) if f.group("n") else _roman(f.group("r"))
        if n is None:
            return None
        return Mark(level, kind, n, (f.group("s") or "").lower(), text, text[:f.end()].rstrip(" .:)-–—,"))
    if level == 0:
        return None                               # plain lines need a designator
    f = _BARE.match(text)
    if f and not text[f.end():].lstrip()[:1].islower():
        n = int(f.group("n")) if f.group("n") else _roman(f.group("r"))
        if n is None:
            return None
        return Mark(level, "" if f.group("n") else "roman", n, (f.group("s") or "").lower(), text,
                    text[:f.end()].rstrip(".)"))
    return None


_DIV_LINE = re.compile(
    r"(?i)^(?:chapter|part|title|titre|título|titulo|capítulo|capitulo|capitolul|chapitre|kapitel|kapitola|hoofdstuk|"
    r"afdeling|titel|deel|díl|hlava|oddiel|oddíl|rozdział|dział|bab|bagian|glava|глава|раздел|розділ|kreu|pjesa|"
    r"book|livre|libro|buch|abschnitt|sección|seccion|section|teil|division|skyrius|dalis|nodaļa|luku|fejezet)"
    r"[ \t]+(?:[0-9]{1,3}|[IVXLC]{1,7})\b")
_ROMAN_HEAD = re.compile(r"^[IVXLC]{1,7}\.[ \t]+[^\W\d_a-z]{2}[^a-z]*$")


def division_line(line: str) -> bool:
    """'Capitolul I DISPOZIŢII GENERALE', '## Chapter 2', 'II. ПОСЕБАН ДЕО': a division heading line."""
    t = line.strip().lstrip("#").strip().strip("*").strip()
    return bool(t) and len(t) <= 160 and bool(_DIV_LINE.match(t) or _ROMAN_HEAD.match(t))


def _plain_heading(line: str, m: Mark) -> bool:
    """A plain designator line opens a provision when its marker has a stop or words after it: 'Члан 1.',
    'Articolul 2     Scopuri'; a bare 'Art. 2' or a listed 'Art. 1,' (a list of amended articles) does not."""
    t = line.strip().strip("*").strip()
    rest = t[len(m.printed):].strip() if t.startswith(m.printed) else t
    return bool(rest) and not rest.startswith(",")


def _skey(s: str) -> int:
    return 0 if not s else sum((ord(c) - 96) * 27 ** (len(s) - 1 - i) for i, c in enumerate(s))


def follows(prev: Mark, cur: Mark, gap: int = 0) -> bool:
    if cur.n == prev.n:
        return _skey(cur.suffix) == _skey(prev.suffix) + 1
    return prev.n < cur.n <= prev.n + 1 + gap and not cur.suffix


def _key(m: Mark):
    return (m.n, _skey(m.suffix))


def whole_series(lines, start, annex_line=None, plain=False):
    """Provision headings of a text held as one provision (see the module docstring). plain: lines without
    '#' that open with a designator word ('Artículo I', 'Articolul 2     Scopuri') count too, as their own
    level-0 kind."""
    cands = [(i, m) for i in range(start, len(lines))
             if (lines[i].startswith("#") or plain) and (m := marker(lines[i], md=lines[i].startswith("#")))]
    if any(m.kind in ARTICLE_KINDS for _, m in cands):
        # 'Art. 1º' over '§ 1º' ... '§ 5º': where an article designator is printed, other counts are its parts
        cands = [(i, m) for i, m in cands if m.kind in ARTICLE_KINDS]
    cands = [(i, m) for i, m in cands if m.level or _plain_heading(lines[i], m)]
    if len(cands) < 2:
        return None
    found = []
    for key in sorted({(m.level, m.kind) for _, m in cands}):
        chains = []
        for i, m in (x for x in cands if (x[1].level, x[1].kind) == key):
            if chains and _key(m) == _key(chains[-1][-1][1]):
                continue                          # the same number again: a repeated heading, not a provision
            if chains and follows(chains[-1][-1][1], m):
                chains[-1].append((i, m))
            elif m.n == 1 and not m.suffix:
                chains.append([(i, m)])           # a count restarting at 1
            else:
                chains = None                     # a count that neither continues nor restarts: refuse
                break
        if not chains or len(chains[0]) < 2 or (chains[0][0][1].n != 1):
            continue
        out = list(chains[0])
        if len(chains) > 1:                       # a second count needs an annex line before it
            ann = next((k for k in range(out[-1][0] + 1, chains[1][0][0])
                        if annex_line is not None and annex_line(lines[k].strip().lstrip("#").strip())), None)
            if ann is None:
                continue
            out.append((ann, None))
        found.append(out)
    if not found:
        return None
    size = sorted((sum(1 for _, m in f if m is not None) for f in found), reverse=True)
    if len(size) > 1 and size[0] == size[1]:
        return None                               # two kinds count alike: no reading
    return max(found, key=lambda f: sum(1 for _, m in f if m is not None))


def missed(lines, a, b, opener: Mark, nxt: Optional[Mark] = None):
    """Heading lines inside [a+1, b) that continue the opener's count (see the module docstring)."""
    out, cur = [], opener
    for i in range(a + 1, min(b, len(lines))):
        if not lines[i].startswith("#"):
            continue
        m = marker(lines[i])
        if not m or m.kind != opener.kind or (opener.level and m.level != opener.level):
            continue
        if not follows(cur, m):
            continue
        if nxt is not None and not _key(m) < _key(nxt):
            continue
        out.append(i)
        cur = m
    return out if out and nxt is not None and follows(cur, nxt) else []
