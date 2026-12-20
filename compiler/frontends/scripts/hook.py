"""Hook for the family adapters (glc-f-scripts): which designation grammar a unit's text uses.

The non-Latin units are parsed by the family adapter that owns their layout (repo-prov,
repo-act, land-act, land-prov, gazette, pdf); this module only chooses the grammar and reads a
heading line. It fails closed: an unknown language, a script that does not match the language's
grammar, or a mixed sample gives None, and the caller keeps its own (Latin) rules."""
from __future__ import annotations

import re
import unicodedata

from . import labels

# language -> (grammar id, script the grammar reads)
LANG = {
    "ru": ("ru-Cyrl/1", "CYRILLIC"), "uk": ("uk-Cyrl/1", "CYRILLIC"), "bg": ("bg-Cyrl/1", "CYRILLIC"),
    "mk": ("mk-Cyrl/1", "CYRILLIC"), "sr": ("sr-Cyrl/1", "CYRILLIC"), "kk": ("kk-Cyrl/1", "CYRILLIC"),
    "ky": ("ky-Cyrl/1", "CYRILLIC"), "tg": ("tg-Cyrl/1", "CYRILLIC"), "be": ("ru-Cyrl/1", "CYRILLIC"),
    "ka": ("ka-Geor/1", "GEORGIAN"), "hy": ("hy-Armn/1", "ARMENIAN"), "he": ("he-Hebr/1", "HEBREW"),
    "ar": ("ar-Arab/1", "ARABIC"), "fa": ("fa-Arab/1", "ARABIC"), "dv": ("dv-Thaa/1", "THAANA"),
    "th": ("th-Thai/1", "THAI"), "ja": ("ja-Jpan/1", "CJK"), "ko": ("ko-Kore/1", "HANGUL"),
    "el": ("el-Grek/1", "GREEK"), "zh": ("zh-Hans/1", "CJK"),
    "my": ("my-Mymr/1", "MYANMAR"), "lo": ("lo-Laoo/1", "LAO"), "km": ("km-Khmr/1", "KHMER"),
    "ne": ("ne-Deva/1", "DEVANAGARI"), "hi": ("hi-Deva/1", "DEVANAGARI"),
    "bn": ("bn-Beng/1", "BENGALI"), "mn": ("mn-Cyrl/1", "CYRILLIC"), "am": ("am-Ethi/1", "ETHIOPIC"),
}
# be shares the Russian grammar only for the words both use (статья/артыкул differ): not mapped.
LANG.pop("be")
HANT_UNITS = ("tw", "hk", "mo")
_SCRIPT_PREFIX = {"CJK": ("CJK", "HIRAGANA", "KATAKANA"), "HANGUL": ("HANGUL", "CJK")}


def script_of(ch):
    if not ch.isalpha():
        return None
    try:
        name = unicodedata.name(ch)
    except ValueError:
        return None
    if name.startswith("LATIN"):
        return "LATIN"
    for s in ("CYRILLIC", "GEORGIAN", "ARMENIAN", "HEBREW", "ARABIC", "THAANA", "THAI", "GREEK",
              "HANGUL", "HIRAGANA", "KATAKANA", "CJK", "MYANMAR", "LAO", "KHMER", "DEVANAGARI",
              "BENGALI", "ETHIOPIC"):
        if name.startswith(s):
            return s
    return "OTHER"


def script_share(sample, script):
    """Share of the letters in sample written in the grammar's script (CJK counts kana; Hangul
    counts Hanja), or None when the sample has fewer than 50 letters."""
    pref = _SCRIPT_PREFIX.get(script, (script,))
    n = hit = 0
    for ch in sample:
        s = script_of(ch)
        if s is None:
            continue
        n += 1
        hit += s in pref
    return None if n < 50 else hit / n


def _unit_cc(unit):
    if not unit:
        return ""
    tail = unit.split(":", 1)[-1]
    return tail.split("-", 1)[0].lower()


def grammar_for(langs, unit=None, sample=None, min_share=0.6):
    """Grammar id for a unit, or None. langs: the census languages of the unit. With one non-Latin
    language that has a grammar, and (when a sample is given) at least min_share of its letters in
    that grammar's script, the grammar is returned. Chinese in tw/hk/mo units reads zh-Hant/1."""
    cand = [lg for lg in (langs or []) if lg in LANG]
    if len(cand) != 1:
        return None
    if len(set(langs)) > 1 and sample is None:
        return None   # several languages: decide per file from its own text
    gid, script = LANG[cand[0]]
    if cand[0] == "zh" and _unit_cc(unit) in HANT_UNITS:
        gid = "zh-Hant/1"
    if sample is not None:
        share = script_share(sample, script)
        if share is None or share < min_share:
            return None
    return gid


_MD = re.compile(r"^[#*>\s]+|\*+")


def designation(gid, line):
    """Read the designation at the start of one heading line (markdown marks dropped) -> Label or
    None. gid None gives None."""
    if gid is None or gid not in labels.GRAMMARS:
        return None
    s = _MD.sub("", line).strip()
    return labels.parse(gid, s) if s else None


# Bangladesh Code style: the heading line carries only the title and the first body line opens
# with the section number and a danda ("41| (1) ..." in Bengali digits). lead_designation reads
# that number from the FIRST body line of a section file only; it is not a heading reader. A
# leading footnote mark and the bracket that opens amended text ("[^88][27| ...") are skipped.
_LEAD = {"bn-Beng/1": re.compile("^\\s*(?:\\[\\^\\d+\\])?\\[?\\s*(?P<n>[\u09e6-\u09ef]+)(?P<y>[\u0995-\u09b9])?\\s*[\u09f7\u0964]")}


def lead_designation(gid, first_body_line):
    """Section number printed at the start of a section's first body line -> Label or None."""
    rx = _LEAD.get(gid)
    m = rx.match(first_body_line or "") if rx else None
    if not m:
        return None
    n = labels.num(m.group("n"))
    if n is None:
        return None
    lab = n + (labels.escape(m.group("y")) if m.group("y") else "")
    return labels.Label("provision", "sec", lab, m.group(0).strip())
