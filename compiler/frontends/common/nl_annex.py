"""Dutch annex captions after a decision or an enacted text ("Bijlage", "Bijlage II", "BIJLAGE 3 - Tarieven").

One reading for the adapters that end a disposition or a last article at an appended annex
(p6courts 29bdc09f, courts/families/fam_nl._APPENDIX, gazette and landact orphan_pieces, multilang labels).

Rules (taken from p6courts 29bdc09f and fam_nl, measured there):
- a caption is a whole line: "Bijlage" with an optional Roman or Arabic number and, in the loose form,
  a title after ":", "-", "–" or "|", or "bij ...:"; an optional register number ("12-3. ") may precede it;
- a caption counts only AFTER the disposition or the last provision has begun (`after`): the same words in
  the reasons are a quotation, and "Bijlage bij de overeenkomst" or "Zie de bijlage" inside a sentence is a
  reference, not a caption;
- a notice line ("Bijlage: tekst artikel 36.") directly before a caption is a closing note of the
  disposition, not part of the annex;
- from the caption on, every line belongs to the annex until the text ends (nested headings stay inside).

Pure functions over decoded lines; no I/O. Byte offsets stay with the caller.
"""
from __future__ import annotations

import re

__all__ = ["STRICT", "LOOSE", "NOTICE", "caption", "notice", "annex_start", "roles"]

_WS = r"[ \t\xa0]"
# p6courts 29bdc09f: re.fullmatch(r"Bijlage(?: [IVX]+)?", t)
STRICT = re.compile(r"(?:BIJLAGE|Bijlage)(?: (?P<num>[IVXLC]+))?")
# courts/families/fam_nl._APPENDIX (main d893c06b), whole-line form
LOOSE = re.compile(_WS + r"*(?:\d+(?:-\d+)*\." + _WS + r"+)?"
                   r"(?P<title>(?:BIJLAGE|Bijlage)(?: (?P<num>[IVXLC]+|\d{1,3})"
                   r"(?:" + _WS + r"*[:–-] [^\n]+)?|: [^\n]+| [-|–] [^\n]+| bij [^\n]+:)?)" + _WS + r"*")
# a closing notice that names the annex but is not its caption ("Bijlage: tekst artikel 36.")
NOTICE = re.compile(r"(?:Bijlage|BIJLAGE)(?:n)?:" + _WS + r"+\S[^\n]*[.)]" + _WS + r"*")


def caption(line: str, *, loose: bool = False):
    """The match of a whole-line annex caption, or None. `loose` adds titles, Arabic numbers and register
    numbers (fam_nl); the strict form is the bare caption used by p6courts."""
    t = line.strip().strip("*_#").strip()
    if not t:
        return None
    if loose:
        m = LOOSE.fullmatch(line.rstrip("\n").strip("*_#"))
        if m and NOTICE.fullmatch(t):
            return None                     # "Bijlage: tekst artikel 36." is a notice, never a caption
        return m
    return STRICT.fullmatch(t)


def notice(line: str) -> bool:
    """True for a notice line that announces the annex ("Bijlage: tekst artikel 36.")."""
    return bool(NOTICE.fullmatch(line.strip().strip("*_").strip()))


def annex_start(lines: list[str], after: int, *, loose: bool = False) -> int | None:
    """Index of the first caption at or after `after` (the first line of the disposition or last provision),
    or None. Lines before `after` are never read."""
    for i in range(max(after, 0), len(lines)):
        if caption(lines[i], loose=loose):
            return i
    return None


def roles(lines: list[str], after: int, *, loose: bool = False) -> list[str]:
    """One role per line: 'body' (up to the annex), 'note' (a notice directly before the caption, blank lines
    between them allowed), 'heading' (the caption) and 'annex' (every later line, blank or not)."""
    out = ["body"] * len(lines)
    a = annex_start(lines, after, loose=loose)
    if a is None:
        return out
    j = a - 1
    while j >= after and not lines[j].strip():
        j -= 1
    if j >= after and notice(lines[j]):
        out[j] = "note"
    out[a] = "heading"
    for k in range(a + 1, len(lines)):
        out[k] = "annex"
    return out
