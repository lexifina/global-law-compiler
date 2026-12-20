"""Latin ordinal suffixes of inserted provisions (5 bis, 10ter, 183quater), shared by the frontends.

One table now kept separately on eight branches, with different coverage, so the same
"Artículo 5 septies" is a label on one branch and body text on another:
  glc-f-gazette 3b6d275 gazette/desig.py:30 (bis..sexies) and :121 (Thai, to decies);
  glc-f-pdf 76a5040 pdffam/labels.py:14 (bis..sexies, quáter);
  glc-f-land-prov-2 900671c landprov/labels.py:25 (es: bis, ter, quáter only);
  glc-p8-pdf 8b8ee6c un_pdf/adapter.py:42 (bis..decies);
  glc-p9-lang e22b1b1 multilang/labels.py:14 (bis..vicies, semel);
  glc-f-scripts 8d98daa scripts/tables.py:8 (bis..quinquiesdecies, Thai, Arabic مكرر);
  glc-p6-courts c0d26c3 p6courts/cites.py:9 (bis..decies).
VALUE maps every spelling to its ordinal (bis 2 ... vicies 20, semel 1). CANON maps a spelling
variant to one form (nonies -> novies, quáter -> quater, quindecies -> quinquiesdecies, ...).
Changing the spelling a builder writes into a key changes that key: adopt CANON only with a
key-effect check at the next bundle. SUFFIX matches the longest form first ("terdecies" is not
"ter" + "decies") and never inside a longer word ("bisher", "terme", "Bisection").
Not for German or Dutch text: there "bis" is "to" (§§ 5 bis 7) and is a range, not a suffix.
"""
from __future__ import annotations

import re
import unicodedata

_ORD = [
    ("semel", 1), ("bis", 2), ("ter", 3), ("quater", 4), ("quinquies", 5), ("sexies", 6),
    ("septies", 7), ("octies", 8), ("novies", 9), ("decies", 10), ("undecies", 11),
    ("duodecies", 12), ("terdecies", 13), ("quaterdecies", 14), ("quinquiesdecies", 15),
    ("sexiesdecies", 16), ("septiesdecies", 17), ("octiesdecies", 18), ("noviesdecies", 19),
    ("vicies", 20),
]
_VARIANTS = {
    "nonies": "novies", "quáter": "quater", "quindecies": "quinquiesdecies",
    "sexdecies": "sexiesdecies", "septdecies": "septiesdecies", "octodecies": "octiesdecies",
    "novodecies": "noviesdecies", "novendecies": "noviesdecies", "undevicies": "noviesdecies",
}
CANON = {w: w for w, _ in _ORD}
CANON.update(_VARIANTS)
_VAL = dict(_ORD)
VALUE = {w: _VAL[CANON[w]] for w in CANON}
WORDS = tuple(sorted(CANON, key=len, reverse=True))

# Thai (Pali/Sanskrit) suffixes, as in gazette and scripts; Arabic "repeated" spellings = bis.
TH = {"ทวิ": "bis", "ตรี": "ter", "จัตวา": "quater", "เบญจ": "quinquies", "ฉ": "sexies",
      "สัตต": "septies", "อัฏฐ": "octies", "นว": "novies", "ทศ": "decies"}
AR_BIS = ("\u0645\u0643\u0631\u0631", "\u0645\u0643\u0631\u0631\u0627", "\u0645\u0643\u0631\u0631\u0627\u064b",
          "\u0645\u0643\u0631\u0631\u064b\u0627", "\u0645\u0643\u0631\u0631\u0629")

_ALT = "|".join(re.escape(w) for w in WORDS).replace("quáter", "qu[aá]ter")
SUFFIX = r"(?:%s)(?![^\W\d_])" % _ALT       # no letter may follow
SUFFIX_RE = re.compile(SUFFIX, re.I)


def suffix_pattern(sep: str = r"[ \t]?") -> str:
    """Regex text for an optional separator then one suffix, for use after a number."""
    return r"(?:%s%s)" % (sep, SUFFIX)


def _fold(w: str) -> str:
    return unicodedata.normalize("NFC", w).strip().lower()


def canonical(word: str):
    """The one spelling of a Latin, Thai or Arabic suffix word, else None."""
    w = _fold(word)
    if w in CANON:
        return CANON[w]
    w2 = w.replace("á", "a")
    if w2 in CANON:
        return CANON[w2]
    if word.strip() in TH:
        return TH[word.strip()]
    if unicodedata.normalize("NFC", word.strip()) in {unicodedata.normalize("NFC", a) for a in AR_BIS}:
        return "bis"
    return None


def value(word: str):
    """The ordinal of a suffix word (bis -> 2, quindecies -> 15), else None."""
    c = canonical(word)
    return _VAL.get(c) if c else None


def split_number(label: str):
    """'183quater' -> ('183', 'quater'); '5 bis' -> ('5', 'bis'); '12' -> ('12', None);
    a trailing word that is not a suffix -> None."""
    # whole non-space remainder, then an exact canonical word: Thai vowels, Arabic
    # tanween and a decomposed acute are combining marks a letter class would drop.
    m = re.fullmatch(r"\s*(\d+)\s?(\S+)?\s*", label)
    if not m:
        return None
    if m.group(2) is None:
        return m.group(1), None
    c = canonical(m.group(2))
    return (m.group(1), c) if c else None
