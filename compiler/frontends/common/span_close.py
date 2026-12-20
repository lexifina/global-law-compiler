"""Close a provision's span before the matter that follows it.

Verifier spot checks (B1.7) and the no-text-in-two-nodes check (B1.3) failed in several
families for one reason: a provision's extent ran on past its own words into the next
structural heading, the caption of the next provision, or the act's trailing matter
(history notes, annexes, signature block, transitional part). Seen in JP (第51条 through
第7章), RS (Члан 32 taking the caption of Члан 33), MZ (art-087 taking SUBSECÇÃO III), CR
(articulo-46 taking CAPÍTULO VIII), US-KY (sec:3 taking History/Addendum), TR (art:22 taking
GEÇİCİ MADDE), FR (Art 6 taking ANNEXE, Art 3 taking "Fait le" and the signatures).

    close_span(data, start, end, *, headings=DEFAULT_HEADINGS, trailing=DEFAULT_TRAILING,
               next_label=None, caption_max=80, heading_max=120) -> (cut, reason)

data is the source bytes, [start, end) the provision's extent as the adapter found it.
The first line of the extent (the provision's own label line) is never cut. Each following
line is tested, in order:
  * "heading":  it matches one of `headings` (a structural heading: chapter, section, ...),
    is at most heading_max characters and does not end in "," ";" or ":" (so a sentence
    beginning "Chapter 3 applies ..." on a line of its own is not cut unless it is short);
  * "trailing": it starts with one of `trailing` as a whole word (trailing matter);
  * "caption":  `next_label` is given, the line is short (<= caption_max characters), does
    not end in sentence punctuation, and the next non-blank line matches `next_label`
    (a caption binds forward, to the provision it precedes).
The cut is the byte offset of the start of that line, pulled back over blank lines before
it; reason is the rule's name. With no match, (end, None). The bytes [cut, end) are NOT
dropped: the adapter gives them to the heading, the next provision or the trailing node,
or marks them unparsed, so the exact-source check still holds.

    split_extent(...) -> ((start, cut), (cut, end) or None, reason)   same arguments.

    unowned(start, end, owned) -> [(a, b), ...]
the byte ranges of [start, end) covered by no span in `owned` (an iterable of (a, b)), for
the tail-and-annex check: every byte after the last numbered unit must be in a typed node
(signature, annex, promulgation) or marked unparsed. A non-empty result before emit is a
B1.3 silent loss; give it a node or an unparsed mark.

Patterns are regular expressions on the decoded, left-stripped line; families pass their own.

Added 16 Dec (coach, from the f-gazette B1.3 cases): two keyword options, both off by default
so existing callers keep their spans byte for byte:
  * strip_md=True: a leading markdown heading marker ("#".."######" and a space) is removed
    before the heading and trailing tests, so "## Subpart SS—Texas" or "## PART 1611—..."
    in markdown renditions is tested as "Subpart SS—Texas" (the anchored patterns never
    matched the "#" before). The cut offset is still the start of the raw line.
  * bind_forward=[patterns]: after a cut, lines matching one of these (tested on the raw line)
    that stand just before the cut, blank lines between allowed, move with the cut, e.g. a
    bare label line "### Article" with no number standing over "A N N E X E A".
"""
from __future__ import annotations

import re
from typing import Iterable, Optional, Pattern, Sequence, Union

_NUM = r"(?:[0-9０-９]+|[IVXLCDMivxlcdm]+|[一二三四五六七八九十百千〇]+|PRIMER[OA]?|UNICO|ÚNICO|ÚNICA|UNICA)"
DEFAULT_HEADINGS: tuple[str, ...] = (
    r"第" + _NUM + r"[編章節款目](?:の[0-9０-９一二三四五六七八九十]+)?(?:\s|$)",
    r"(?:CHAPTER|Chapter|PART|Part|TITLE|Title|DIVISION|Division|SUBPART|Subpart)\s+" + _NUM + r"\b",
    r"(?:CHAPITRE|Chapitre|TITRE|Titre|SECTION|Section|SOUS-SECTION|Sous-section)\s+(?:" + _NUM + r"|premier|Ier|1er|PREMIER)\b",
    r"(?:CAPÍTULO|CAPITULO|Capítulo|TÍTULO|TITULO|Título|SECCIÓN|SECCION|Sección)\s+" + _NUM + r"\b",
    r"(?:SUBSECÇÃO|SUBSECÇAO|SECÇÃO|SECÇAO|Secção|Subsecção|SUBSECÇÃO)\s+" + _NUM + r"\b",
    r"(?:ГЛАВА|Глава|ДЕО|Део|ОДЕЉАК|Одељак|РАЗДЕЛ|Раздел)\s+" + _NUM,
    r"(?:\S+\s+)?(?:BÖLÜM|Bölüm|KISIM|Kısım)\s*$",
)
DEFAULT_TRAILING: tuple[str, ...] = (
    "History", "HISTORY", "Addendum", "ADDENDUM",
    "Fait le", "Fait à", "Fait a", "ANNEXE", "Annexe", "ANNEX",
    "附則", "附　則", "附 則", "TRANSITORIOS", "Transitorios", "ARTÍCULOS TRANSITORIOS",
    "GEÇİCİ MADDE", "Geçici Madde",
    "Dado en", "Dada en", "DADO EN", "Comuníquese", "COMUNÍQUESE", "Publíquese", "Regístrese",
    "IN WITNESS WHEREOF", "In witness whereof", "EN FOI DE QUOI", "En foi de quoi", "RESERVATIONS", "RÉSERVES",
)
_MD_HEAD_PREFIX = re.compile(r"^#{1,6}[ \t]+")
_SENTENCE_END = (".", "。", ";", "；", ":", "：", ",", "，", "、")
Pat = Union[str, Pattern]


# Turkish division headings are often printed on two lines, "İKİNCİ" then "BÖLÜM"; the
# ordinal line belongs to the heading, not to the provision before it.
_TR_BARE = re.compile(r"(?:BÖLÜM|Bölüm|KISIM|Kısım)\s*$")
_TR_ORD = re.compile(r"(?:BİRİNCİ|İKİNCİ|ÜÇÜNCÜ|DÖRDÜNCÜ|BEŞİNCİ|ALTINCI|YEDİNCİ|SEKİZİNCİ|DOKUZUNCU"
                     r"|ONUNCU|ON[A-ZÇĞİÖŞÜ]+|YİRMİNCİ|YİRMİ[A-ZÇĞİÖŞÜ]+|Birinci|İkinci|Üçüncü|Dördüncü"
                     r"|Beşinci|Altıncı|Yedinci|Sekizinci|Dokuzuncu|Onuncu)\s*$")
_CLOSERS = (")", "]", "»", '"', "”")


def _running_text(dec, n, t, mend):
    """A heading-like line that is a wrapped cross-reference inside running text: the line
    just before it (no blank line between) ends without sentence punctuation, and the first
    word after the heading token and its number is lower case, as in
    "... (as defined in" / "Section 2-32-455(b) of the Municipal Code) is ..."."""
    prev = dec[n - 1] if n - 1 >= 0 else None
    if not prev or prev.endswith(_SENTENCE_END) or prev.endswith(_CLOSERS):
        return False
    rest = t[mend:]
    i = 0
    while i < len(rest) and (rest[i].isdigit() or rest[i] in " ()-.,–—:[]"
                             or (rest[i].isalpha() and rest[i].islower() and i + 1 < len(rest)
                                 and rest[i + 1] in ")]")):
        i += 1
    rest = rest[i:]
    return bool(rest) and rest[0].isalpha() and rest[0].islower()


def _compile(pats: Iterable[Pat]) -> list[Pattern]:
    return [p if hasattr(p, "match") else re.compile(p) for p in pats]


def _lines(data: bytes, start: int, end: int):
    """(line_start, line_end_without_newline) for the lines of [start, end)."""
    pos = start
    while pos < end:
        nl = data.find(b"\n", pos, end)
        le = end if nl < 0 else nl
        yield pos, le
        pos = le + 1


def _starts_word(line: str, t: str) -> bool:
    if not line.startswith(t):
        return False
    k = len(t)
    return k >= len(line) or not line[k].isalpha() or not t[-1].isalpha()


def close_span(data: bytes, start: int, end: int, *,
               headings: Sequence[Pat] = DEFAULT_HEADINGS,
               trailing: Sequence[str] = DEFAULT_TRAILING,
               next_label: Optional[Pat] = None,
               caption_max: int = 80, heading_max: int = 120,
               strip_md: bool = False,
               bind_forward: Sequence[Pat] = ()) -> tuple[int, Optional[str]]:
    hp = _compile(headings)
    bfp = _compile(bind_forward)
    nlp = _compile([next_label])[0] if next_label is not None else None
    lines = list(_lines(data, start, end))
    if len(lines) <= 1:
        return end, None
    dec = []
    for a, b in lines:
        try:
            dec.append(data[a:b].decode("utf-8").rstrip("\r").lstrip(" \t\u3000"))
        except UnicodeDecodeError:
            dec.append(None)
    raw = dec
    if strip_md:
        dec = [None if t is None else _MD_HEAD_PREFIX.sub("", t) for t in raw]
    for n in range(1, len(lines)):
        t = dec[n]
        if not t:
            continue
        reason = None
        hm = None
        if len(t) <= heading_max and not t.endswith((",", ";", ":", "，", "；", "：")):
            hm = next((m for m in (p.match(t) for p in hp) if m), None)
        if hm is not None and _running_text(dec, n, t, hm.end()):
            hm = None
        if hm is not None:
            reason = "heading"
        elif any(_starts_word(t, w) for w in trailing):
            reason = "trailing"
        elif nlp is not None and len(t) <= caption_max and not t.endswith(_SENTENCE_END) \
                and not nlp.match(t):
            m = n + 1
            while m < len(lines) and not dec[m]:
                m += 1
            if m < len(lines) and dec[m] and nlp.match(dec[m]):
                reason = "caption"
        if reason:
            k = n
            if reason == "heading" and _TR_BARE.match(t) and dec[n - 1] and _TR_ORD.match(dec[n - 1]) \
                    and n - 1 >= 1:
                k = n - 1
            while True:
                while k - 1 >= 1 and not dec[k - 1]:
                    k -= 1
                if bfp and k - 1 >= 1 and raw[k - 1] and any(p.match(raw[k - 1]) for p in bfp):
                    k -= 1
                    continue
                break
            return lines[k][0], reason
    return end, None


def split_extent(data: bytes, start: int, end: int, **kw):
    cut, reason = close_span(data, start, end, **kw)
    if reason is None:
        return (start, end), None, None
    return (start, cut), (cut, end), reason


def unowned(start: int, end: int, owned) -> list[tuple[int, int]]:
    gaps, pos = [], start
    for a, b in sorted((max(a, start), min(b, end)) for a, b in owned):
        if b <= pos:
            continue
        if a > pos:
            gaps.append((pos, a))
        pos = max(pos, b)
    if pos < end:
        gaps.append((pos, end))
    return gaps
