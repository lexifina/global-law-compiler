"""Page furniture and closing matter shared by the adapters (coach proposal, 16 Dec).

Three adapters wrote the same idea separately, each for its own sources:
  * glc-f-pdf 5117fb80 pdffam/adapter.py furniture_lines: page numbers and running heads;
  * glc-f-repo-act 760cf355 repoact/passes.py signature_tail: a rule line, then unmarked lines;
  * glc-f-gazette 3a2969a5 gazette/adapter.py fr_tail: the US Federal Register signing lines.
This module is those three, made independent of any adapter's line or chunk format, plus the
place-and-date line that opens a signature block in many civil-law acts ("Napoli, 15 giugno
2007", "Warszawa, dnia 5 maja 2010 r.", "Budapest, 2007. június 1.", "Brasília, 5 de maio de
2010; 189º da Independência", "Berlin, den 3. Mai 2010", "Fait à Paris, le 3 mai 2010").

Interface (lines are str without their newline; indexes are line numbers):
    PAGE_NO                                   page-number line ("12", "- 12 -", "Page 3 of 9", "str. 4")
    running_furniture(lines, page_of, *, is_label=None, max_len=120, min_pages=3, edge=2) -> set[int]
        page numbers and running heads: a short line, digits aside, at a page edge (the first or
        last `edge` non-blank lines of a page) on >= min_pages pages. is_label(t) lines never are.
        page_of is a sequence (page of each line) or a callable(i).
    rule_line(t) -> bool                      "---", "***", "___" (3 or more) alone on the line
    place_date_line(t, langs=None) -> bool    the place-and-date line, for langs (default: all)
    sign_line(t) -> bool                      an English signing formula ("Issued in ", "Dated: ", ...)
    signature_start(lines, a, b, *, marked=None, langs=None, window=12, line_max=110) -> int | None
        the first line of the closing matter of the provision on lines [a, b), or None:
        (1) a rule line after which no line is marked; else (2) in the last `window` lines, the
        earliest place-date or signing line that only short, unmarked lines follow. Line a (the
        provision's own label line) is never returned.
    trailing_for(*langs) -> tuple[str, ...]   extra words for span_close(trailing=...).
The adapter keeps the bytes it closes off: it gives them to a furniture or signature node, so the
exact-source check (B1.2) and the no-text-in-two-nodes check (B1.3) still hold.
"""
from __future__ import annotations

import re
from typing import Callable, Iterable, Optional, Sequence, Union

PAGE_NO = re.compile(
    r"^\s*(?:[-–—]\s*)?(?:(?:p[áa]g(?:ina)?|page|seite|str|стр|strona|oldal)\.?\s*)?\d{1,4}"
    r"(?:\s*(?:/|de|of|von|из|z)\s*\d{1,4})?(?:\s*[-–—])?\s*$", re.I)

_RULE = re.compile(r"^\s*(?:-{3,}|\*{3,}|_{3,})\s*$")
_MD_HEAD = re.compile(r"^#{1,6}\s")
_LABEL = re.compile(
    r"^\s*(?:Art(?:icle|icolo|ículo|igo|ikel|ykuł)?\.?|§|Section|Sec\.|Článek|Čl\.|Члан|Статья|Madde|Pasal|Điều)"
    r"\s*\d", re.I)

# Turkish acts have no closing place-date line: the date is the "Kabul Tarihi" header field
# (turkey-law sample: 20 of 400 files carry it, 0 tail lines end in a date), so no "tr" entry.
_PLACE = r"[^\W\d_](?:[^\W\d_]|['’.\- ]){1,40}?"   # letters only: no digits in a place name
_MONTHS = {
    "it": "gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|settembre|ottobre|novembre|dicembre",
    "pl": "stycznia|lutego|marca|kwietnia|maja|czerwca|lipca|sierpnia|września|października|listopada|grudnia",
    "hu": "január|február|március|április|május|június|július|augusztus|szeptember|október|november|december",
    "pt": "janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro",
    "es": "enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre",
    "de": "Januar|Jänner|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember",
    "fr": "janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre",
    "en": "January|February|March|April|May|June|July|August|September|October|November|December",
    "nl": "januari|februari|maart|april|mei|juni|juli|augustus|september|oktober|november|december",
    # Levantine (Syriac-derived) and Egyptian month names, with and without hamza
    "ar": "كانون الثاني|شباط|[اآ]ذار|نيسان|[اأ]يار|حزيران|تموز|[اآ]ب|[اأ]يلول|تشرين الاول|تشرين الأول|تشرين الثاني"
          "|كانون الاول|كانون الأول|يناير|فبراير|مارس|[اأ]بريل|مايو|يونيو|يوليو|[اأ]غسطس|سبتمبر|[اأ]كتوبر|نوفمبر|ديسمبر",
    # Russian and Ukrainian genitive month names
    "ru": "января|февраля|марта|апреля|мая|июня|июля|августа|сентября|октября|ноября|декабря",
    "uk": "січня|лютого|березня|квітня|травня|червня|липня|серпня|вересня|жовтня|листопада|грудня",
}


def _pd(lang: str) -> str:
    m = _MONTHS[lang]
    day = r"\d{1,2}(?:º|°|\.)?"
    body = {
        "it": rf"(?:Dato a |Data a )?{_PLACE}, (?:addì |li |lì )?{day} (?:{m}) \d{{4}}",
        "pl": rf"{_PLACE}, (?:dnia )?{day} (?:{m}) \d{{4}}(?: r\.)?",
        "hu": rf"{_PLACE}, \d{{4}}\. (?:{m}) \d{{1,2}}\.?(?: napján)?",
        "pt": rf"{_PLACE}, (?:em )?{day} de (?:{m}) de \d{{4}}(?:[;,].*)?",
        "es": rf"(?:Dado en |Dada en )?{_PLACE}, (?:a )?{day} de (?:{m}) de \d{{4}}(?:[;,].*)?",
        "de": rf"{_PLACE}, (?:den |am )?\d{{1,2}}\. ?(?:{m}) \d{{4}}",
        "fr": rf"(?:Fait à |Fait a |Donné à |Donne a )?{_PLACE}, le {day}(?:er)? (?:{m}) \d{{4}}",
        "nl": rf"(?:Gegeven te )?{_PLACE}, (?:de |den )?{day} (?:{m}) \d{{4}}",
        "ar": rf"(?:صدر في )?{_PLACE},? في:? ?{day} (?:{m}) (?:سنة )?\d{{4}}(?: ?م)?",
        # ru: place and date on separate lines ("Москва, Кремль" / "<d> <month> <yyyy> года" / "№ N-ФЗ");
        # a bare "г. <City>" is NOT matched (it occurs in addresses and budget lists)
        "ru": rf"(?:Москва, Кремль|(?:{_PLACE}, )?{day} (?:{m}) \d{{4}} (?:года|г\.)(?:,? № \S+)?)",
        # uk: place, date and number on one line ("м. Київ 5 квітня 2001 року № 2341-III")
        "uk": rf"(?:м\. {_PLACE},? )?{day} (?:{m}) \d{{4}} року(?:,? № \S+)?",
        "en": rf"(?:Done at |Given at |Dated at )?{_PLACE}, (?:this |the )?\d{{1,2}}(?:st|nd|rd|th)?(?: day of)? (?:{m}),? \d{{4}}",
    }[lang]
    return rf"^\s*{body}[.;]?\s*$"


_PD = {k: re.compile(_pd(k), re.I if k != "de" else 0) for k in _MONTHS}
_PD_NUM = re.compile(rf"^\s*{_PLACE}(?:,? في:?|,) (?:dnia |den |am |le |the |em |a )?\d{{1,2}}[./]\d{{1,2}}[./]\d{{4}}(?: r\.)?\.?\s*$")

# Lebanese closings split the place and the date over two lines ("صدر عن بيروت" / "في 28/2/1956"):
# a bare "في <d/m/y>" line is a place-date only for Arabic (repo-act fdb1c89 s00, n:lb).
_PD_BARE = {"ar": re.compile(r"^\s*في:? \d{1,2}[./]\d{1,2}[./]\d{4}\s*$")}

# Words that open signer matter after a rule line but are not safe as trailing cuts in body text:
# "صدر عن" (issued by / at), "الامضاء" (signature:) in Lebanese decrees and decisions.
SIGNER_MARKS = {"ar": ("صدر عن", "الامضاء", "الإمضاء")}

SIGN = re.compile(r"^\s*(?:Issued in |By direction of |By order of |By the Commission|Dated: |Signed (?:at|in) )")

_TRAILING = {
    "it": ("Dato a ", "Data a "), "pl": (), "hu": ("ZÁRADÉK", "Záradék"), "pt": ("Palácio dos Bandeirantes",), "es": ("Dado en", "Dada en", "Publíquese", "Comuníquese"),
    "de": ("Die verfassungsmäßigen Rechte", "Das vorstehende Gesetz wird hiermit ausgefertigt"),
    "fr": ("Fait à", "Fait le", "Par le Président", "Promulguons", "Donné à", "A N N E X E"),
    # th: royal-gazette countersignature line ("countersigned by royal command"), f-gazette B1.3
    "th": ("ผู้รับสนองพระราชโองการ",),
    "ar": ("صدر في",),
    # cs: municipal-decree signer lines (repo-act B1.3, CZ #448 Článek 5); lv: none yet
    "cs": ("starosta", "místostarosta", "Starosta", "Místostarosta"),
    "nl": ("Kondigen deze wet af", "Kondigen dit decreet af", "Gegeven te"), "en": ("IN WITNESS WHEREOF", "Done at", "Given under my hand"),
}


def rule_line(t: str) -> bool:
    return bool(_RULE.match(t))


def place_date_line(t: str, langs: Optional[Iterable[str]] = None) -> bool:
    if len(t) > 160 or _LABEL.match(t):
        return False
    keys = list(langs) if langs else list(_PD)
    return (any(_PD[k].match(t) for k in keys) or bool(_PD_NUM.match(t))
            or any(_PD_BARE[k].match(t) for k in keys if k in _PD_BARE))


def sign_line(t: str) -> bool:
    return bool(SIGN.match(t))


def signer_marks(*langs: str) -> tuple[str, ...]:
    """Signer-matter openers for `langs` (all languages when none are given)."""
    out: list[str] = []
    for k in (langs or tuple(SIGNER_MARKS)):
        out.extend(SIGNER_MARKS.get(k, ()))
    return tuple(out)


def trailing_for(*langs: str) -> tuple[str, ...]:
    out: list[str] = []
    for k in langs:
        out.extend(_TRAILING[k])
    return tuple(out)


def _default_marked(t: str) -> bool:
    return bool(_LABEL.match(t) or _MD_HEAD.match(t))


def running_furniture(lines: Sequence[str], page_of: Union[Sequence[int], Callable[[int], int]], *,
                      is_label: Optional[Callable[[str], bool]] = None, max_len: int = 120,
                      min_pages: int = 3, edge: int = 2) -> set[int]:
    pg = page_of if callable(page_of) else (lambda i: page_of[i])
    lab = is_label or _default_marked
    by_page: dict[int, list[int]] = {}
    for i, t in enumerate(lines):
        if t.strip():
            by_page.setdefault(pg(i), []).append(i)
    edges: set[int] = set()
    for ix in by_page.values():
        edges.update(ix[:edge] + ix[-edge:])
    key = lambda t: re.sub(r"\d+", "#", t.strip().lower())
    seen: dict[str, set[int]] = {}
    for i in edges:
        t = lines[i].strip()
        if len(t) <= max_len and not lab(t):
            seen.setdefault(key(t), set()).add(pg(i))
    out = set()
    for i in edges:
        t = lines[i].strip()
        if lab(t):
            continue
        if PAGE_NO.match(t) or (len(t) <= max_len and len(seen.get(key(t), ())) >= min_pages):
            out.add(i)
    return out


def signature_start(lines: Sequence[str], a: int, b: int, *, marked: Optional[Callable[[str], bool]] = None,
                    langs: Optional[Iterable[str]] = None, window: int = 12, line_max: int = 110) -> Optional[int]:
    mk = marked or _default_marked
    b = min(b, len(lines))
    for i in range(a + 1, b):
        if rule_line(lines[i]):
            if not any(mk(x) for x in lines[i + 1:b]):
                return i
            break
    lg = list(langs) if langs else None
    best = None
    for i in range(b - 1, max(a, b - window - 1), -1):
        t = lines[i].strip()
        if not t:
            continue
        if place_date_line(t, lg) or sign_line(t):
            best = i
            continue
        if len(t) > line_max or mk(t):
            break
    return best
