"""Margin headings (side titles) printed apart from the number they caption.

Commonwealth-style prints set a section's heading in the margin. Text extraction puts it
- on its own lines just before the next section's number line ('Interpretation' then '## Sec. 2'), so a
  splitter that opens sections at the number leaves it at the end of the previous section (form
  'detached', BM);
- at the right end of the section's first body line after a run of spaces ('... cited as the-
  <spaces> Short title.'), its last words sometimes on a line of their own after it ('Power to order' ...
  'trees to be cut.') or its first words detached before the number line ('Rates within' ... '## Section
  5.' ... '<spaces> one mile of limits.') (form 'side', DM);
- on a line of its own right after a number line that carries the first words of the text ('## Section 1.
  The By-Law may be cited as the -', then 'Short title.') (form 'after', DM).
Each belongs to the section it captions. A caption is read only as a series over the document: one short
line is not evidence (it can be the last words of a provision).

Pure functions over the lines of one text (0-based line indexes, byte offsets within a line); no node keys.
"""
from __future__ import annotations

import re

_DESIGNATION = (r"#{1,6}\s*(?:(?:sec(?:tion)?|s|reg(?:ulation)?|rule|clause|by-?law|para(?:graph)?|art(?:icle)?)"
                r"\.?\s*)?\d{1,3}[A-Z]{0,2}\.?")
# A number line holding only the designation: '## Sec. 2', '## Section 5.', '## Regulation 3', '## 4.'
NUMBER_LINE = re.compile(r"^" + _DESIGNATION + r"\s*$", re.I)
# A number line followed by the first words of the text: '## Section 1. The By-Law may be cited as the -'
NUMBER_HEAD = re.compile(r"^" + _DESIGNATION + r"(?:\s+\S.*)?$", re.I)
# Words that open a division, an attachment or a closing, never a section caption.
NOT_CAPTION = re.compile(
    r"^(?:part|chapter|division|sub-?division|schedule|title\b|book|appendix|annex|form\b|table\b|section\s+\d|"
    r"article\s+\d|arrangement|contents|explanatory|note\b|notes\b|made\b|dated\b|done\b|given\b|passed\b|"
    r"signed\b|by order|by command|minister\b|mayor\b|chairman\b|president\b|clerk\b|secretary\b|attorney\b|"
    r"confirmed\b|approved\b|gazetted\b|page\s*\d|p\u00e1gina|seção|secção|sección|seccion|capítulo|capitulo|"
    r"título|titulo|chapitre|titre\b|abschnitt|kapitel|hoofdstuk|afdeling|rozdział|dział|глава|раздел|"
    r"d[aoe]s?\s|del\s|de la\s|de los\s|de las\s|(?-i:[IVXLC]+\s*[-\u2013\u2014.)])|[a-z]\)|\(?\d)", re.I)
_END = (".", ";", ":", ",", "-", "—", "–", "‐")
_SIDE = re.compile(r"(?<=\S)( {3,})(\S(?:[^ ]| (?! ))*?)\s*$")


def caption_words(text: str, period: bool = False) -> bool:
    """A margin caption: short, opens with a capital, no sentence or list punctuation at the end (a period
    only where the print closes captions with one), no figures of a date or an amount, not a division,
    attachment or closing line."""
    t = text.strip()
    if not 2 <= len(t) <= 100 or not t[0].isupper() or NOT_CAPTION.match(t):
        return False
    if t.endswith(_END) and not (period and t.endswith(".") and not t.endswith("..")):
        return False
    if re.search(r"\d{3,}|\$|£|€|https?:|www\.", t) or t.count(",") > 2:
        return False
    return len(t.split()) <= 12


def detached(lines, a: int, lo: int, period: bool = False):
    """The caption block [i, j) printed on its own just before number line a, inside (lo, a): one to three
    non-blank lines, a blank line on each side, and other text of the previous unit before it."""
    j = a
    while j > lo and not lines[j - 1].strip():
        j -= 1
    if j == a or a - j > 2:
        return None
    i = j
    while i > lo and lines[i - 1].strip():
        i -= 1
    if i <= lo or j - i > 3 or lines[i - 1].strip():
        return None
    if not any(t.strip() for t in lines[lo:i]):
        return None
    if not caption_words(" ".join(t.strip() for t in lines[i:j]), period):
        return None
    return i, j


def side(line: str, lower: bool = False, gap: int = 3):
    """(start, end) byte offsets of a side note at the right end of a body line, else None. The note is
    set off by at least `gap` spaces after at least 10 characters of text."""
    m = _SIDE.search(line)
    if not m or len(m[1]) < gap:
        return None
    t = m[2]
    if len(t) > 45 or len(line[:m.start(2)].strip()) < 10 or re.search(r"\S {3,}\S", line[:m.start(1)]):
        return None                     # a table row or columns: more than one wide gap on the line
    if not (caption_words(t, True) or lower and t[0].islower() and caption_words(t[0].upper() + t[1:], True)):
        return None
    s = len(line[:m.start(2)].encode())
    return s, s + len(t.encode())


def _span(line: str):
    t = line.rstrip()
    return len(t.encode()) - len(t.lstrip().encode()), len(t.encode())


def _next(lines, k: int, end: int):
    """The next non-blank line after k inside (k, end), else None."""
    for i in range(k + 1, min(end, len(lines))):
        if lines[i].strip():
            return i
    return None


def _tail(lines, f: int, end: int, text: str):
    """The last words of a side note printed on a line of their own after its first line f: a short line
    in lower case closing with a period, then more text of the section."""
    if text.rstrip().endswith("."):
        return []
    n = _next(lines, f, end)
    if n is None or n - f > 2:
        return []
    t = lines[n].strip()
    if not (t[:1].islower() and t.endswith(".") and len(t) <= 30 and len(t.split()) <= 5):
        return []
    if _next(lines, n, end) is None:
        return []
    return [(n, *_span(lines[n]))]


def series(lines, units, total=None):
    """Margin captions of a document, read as a series.

    units: (a, end, lo) for consecutive sections: a = the number line, end = the next section's number line
    (or the end of the text), lo = the first line of the unit before (its own words start after it).
    Returns {a: ('detached', i, j) | ('side', [(line, s, e), ...], first) | ('after', i)}: the caption of
    each section. total: the number of sections of the document with a number line (default: len(units)).
    Empty unless at least two sections and at least half of all sections carry the same form (side
    notes: at least one set off by six spaces or more). A section with a side caption starts at `first`
    (its detached first words, else its number line)."""
    forms = {"detached": {}, "side": {}, "after": {}}
    wide = 0
    for a, end, lo in units:
        bare = bool(NUMBER_LINE.match(lines[a].strip()))
        d = detached(lines, a, lo)
        f = _next(lines, a, end) if bare else a
        s = side(lines[f]) if f is not None else None
        if s:
            note = lines[f].encode()[s[0]:s[1]].decode()
            forms["side"][a] = ("side", [(f, *s)] + _tail(lines, f, end, note), a)
            wide += bool(side(lines[f], gap=6))
            continue
        if f is not None and d:
            s2 = side(lines[f], lower=True)
            if s2 and lines[f].encode()[s2[0]:s2[0] + 1].islower():
                # the caption's first words were detached before the number line, the rest beside the text
                frag = [(i, *_span(lines[i])) for i in range(d[0], d[1])]
                forms["side"][a] = ("side", frag + [(f, *s2)], d[0])
                wide += bool(side(lines[f], lower=True, gap=6))
                continue
        if d:
            forms["detached"][a] = ("detached", *d)
        n = None if bare else _next(lines, a, end)
        if (n is not None and n - a == 2 and n + 1 < len(lines)
                and (not lines[n + 1].strip() or lines[n + 1].lstrip()[:1].islower())
                and _next(lines, n, end) is not None and caption_words(lines[n], True)
                and len(lines[n].split()) <= 6):
            forms["after"][a] = ("after", n)
    total = max(total or 0, len(units))
    for name in ("side", "after", "detached"):
        got = forms[name]
        heads = [lines[a].strip() for a in got]
        if len(set(heads)) < len(heads):
            continue                    # the same number twice: not a run of sections (a table head, a quotation)
        if len(got) >= 2 and 2 * len(got) >= total and (name != "side" or wide >= 1):
            if name != "detached":
                # the same print closes its captions with a period: one printed on its own before the
                # number line is the next section's, as in the detached form
                for a, end, lo in units:
                    if a not in got and (d := detached(lines, a, lo, period=True)):
                        got[a] = ("detached", *d)
            return got
    return {}


def lead_heading(text_line: str) -> bool:
    """A markdown heading line that is a caption, not a designation ('## Vedtak', '## Beslutning'): no figure,
    no roman number, one to six words."""
    m = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", text_line)
    if not m:
        return False
    t = m[1].strip(" *_")
    if not t or re.search(r"\d", t) or re.fullmatch(r"[IVXLCDM]+\.?", t) or not t[0].isupper():
        return False
    if NOT_CAPTION.match(t) or t.endswith((";", ",", ":")):
        return False
    return 1 <= len(t.split()) <= 6
