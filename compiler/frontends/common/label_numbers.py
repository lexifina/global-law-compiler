"""Label numbers and calendar values shared by the frontends.

One implementation of three helpers now written separately on several branches:

* roman_value: the integer of a Roman-numeral designation. Copies: glc-f-land-prov 4797884
  landprov/labels.py:100 (lower-case i v x l c), glc-p8-pdf 40478b0 un_pdf/adapter.py roman
  (upper-case I V X L C), glc-f-pdf e124ec5 pdffam/labels.py:157 label_number (I..M).
  The result equals each copy on every string it accepts; a string with a letter outside the
  chosen alphabet gives None instead of an exception.
* calendar_day: a YYYY-MM-DD value naming a day that exists. Copies: glc-p2-ee 562ea99
  ee_git/versions.py calendar_ok, glc-p3-eu 641b8b3 fmx/adapter.py calendar_ok.
* utc_instant: a YYYY-MM-DDTHH:MM:SS[.f]Z value naming a real day and time, else None; a day
  alone is never widened to a time. Copies: glc-f-land-act 7e5872a landact/provenance.py utc
  (fraction 1-9 digits), glc-f-land-prov b06f2db landprov/units.py utc (any fraction length).

roman_value keeps the copies' additive-subtractive reading, which also reads non-canonical forms
("IIII" -> 4, "IC" -> 99). roman_canonical tells whether a numeral is in canonical form, for a
builder that wants to flag such labels rather than read them.
"""
from __future__ import annotations

import datetime
import re

ROMAN_SMALL = "IVXLC"
ROMAN_FULL = "IVXLCDM"
_VAL = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_value(s, letters: str = ROMAN_SMALL, fold_case: bool = True):
    """Integer of the numeral s, or None when s is empty or has a letter outside letters."""
    if not isinstance(s, str) or not s:
        return None
    t = s.upper() if fold_case else s
    if any(c not in letters for c in t):
        return None
    v = [_VAL[c] for c in t]
    return sum(-a if i + 1 < len(v) and a < v[i + 1] else a for i, a in enumerate(v))


def to_roman(n: int) -> str:
    out = []
    for val, sym in ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
                     (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= val:
            out.append(sym)
            n -= val
    return "".join(out)


def roman_canonical(s, letters: str = ROMAN_FULL) -> bool:
    v = roman_value(s, letters)
    return v is not None and v > 0 and to_roman(v) == s.upper()


_DAY = re.compile(r"\d{4}-\d{2}-\d{2}")


def calendar_day(v) -> bool:
    """True when v is a YYYY-MM-DD string naming a day that exists (2026-02-29 is False)."""
    if not isinstance(v, str) or not _DAY.fullmatch(v) or not v.isascii():
        return False
    try:
        datetime.date.fromisoformat(v)
    except ValueError:
        return False
    return True


def utc_instant(v, frac_max: int | None = 9):
    """v when it is a UTC instant with a real day and time, else None.
    frac_max: most fraction digits accepted (None: any number)."""
    if not isinstance(v, str) or not v.isascii():
        return None
    frac = r"(\.\d+)?" if frac_max is None else r"(\.\d{1,%d})?" % frac_max
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}" + frac + "Z", v):
        return None
    try:
        datetime.datetime.strptime(v[:19], "%Y-%m-%dT%H:%M:%S")
    except ValueError:
        return None
    return v
