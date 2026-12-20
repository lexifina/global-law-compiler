"""Numerals of non-Latin scripts read to integers (family grammar scripts/1).

Only three kinds of reading exist, and each is exact or fails (None): decimal digits of any script
(Unicode category Nd, plus circled and parenthesised digits), CJK numeral words, and ordinal words
from the small local tables below. Nothing is guessed; an unknown word gives None."""
import unicodedata

if __package__ == 'scripts':  # standalone grammar tools on the frontends path
    from common.label_numbers import roman_canonical
else:
    from ..common.label_numbers import roman_canonical

CJK = {"\u3007": 0, "\u96f6": 0, "\u4e00": 1, "\u4e8c": 2, "\u4e09": 3, "\u56db": 4, "\u4e94": 5,
       "\u516d": 6, "\u4e03": 7, "\u516b": 8, "\u4e5d": 9, "\u4e24": 2, "\u5169": 2,
       "\u58f1": 1, "\u5f10": 2, "\u53c2": 3}
CJK_UNIT = {"\u5341": 10, "\u767e": 100, "\u5343": 1000}
CJK_BIG = {"\u4e07": 10000, "\u842c": 10000, "\u5104": 100000000, "\u4ebf": 100000000}
CJK_CHARS = "".join(CJK) + "".join(CJK_UNIT) + "".join(CJK_BIG)
# A designation number has at most MAX_DIGITS digits. A longer run is not read as a number (None):
# conversion is bounded before int(), and no interpreter limit is changed.
MAX_DIGITS = 9


def to_ascii(s):
    """Every decimal digit of any script becomes its ASCII digit; other characters stay."""
    out = []
    for ch in s:
        if unicodedata.category(ch) == "Nd":
            out.append(str(unicodedata.decimal(ch)))
        else:
            out.append(ch)
    return "".join(out)


def digits_int(s):
    """u0e51u0e59 -> 19, u2460 -> 1, u246a -> 11, full-width uff12 -> 2; None if not all digits."""
    if not s:
        return None
    if len(s) == 1 and unicodedata.category(s) == "No":
        v = unicodedata.numeric(s, None)
        return int(v) if v is not None and v == int(v) and v > 0 else None
    if len(s) > MAX_DIGITS:
        return None
    t = to_ascii(s)
    return int(t) if t.isascii() and t.isdigit() else None


def cjk_int(s):
    """CJK numeral word -> int: u516bu767eu5341u4e03 -> 817, u4e8cu5341u4e09 -> 23,
    u4e00u3007u4e8c (positional) -> 102. None when any character is not a CJK numeral."""
    if not s or len(s) > 4 * MAX_DIGITS or any(ch not in CJK_CHARS for ch in s):
        return None
    if all(ch in CJK for ch in s):              # positional: 一〇二
        if len(s) > MAX_DIGITS:
            return None
        return int("".join(str(CJK[ch]) for ch in s)) if len(s) > 1 or s in CJK else None
    # Units must strictly descend inside a section (u5341 < u767e < u5343) and big units must strictly
    # descend across sections; a repeated or rising unit (u5341u5341, u5341u767e, u767eu767e) is malformed: None.
    total, section, digit = 0, 0, None
    last_unit, last_big = None, None
    for k, ch in enumerate(s):
        if ch in CJK and CJK[ch] == 0:
            # zero filler only between a unit and a following digit: 102 written with a zero after the hundred
            if (k == 0 or (s[k - 1] not in CJK_UNIT and s[k - 1] not in CJK_BIG) or k + 1 == len(s)
                    or s[k + 1] not in CJK or CJK[s[k + 1]] == 0):
                return None
            continue
        if ch in CJK:
            if digit is not None:              # two digits in a row outside positional form
                return None
            digit = CJK[ch]
        elif ch in CJK_UNIT:
            u = CJK_UNIT[ch]
            if last_unit is not None and u >= last_unit:
                return None
            section += (1 if digit is None else digit) * u
            last_unit, digit = u, None
        else:
            b = CJK_BIG[ch]
            if last_big is not None and b >= last_big:
                return None
            section += digit or 0
            if section == 0 and k > 0:         # big unit right after another unit with nothing between
                return None
            total += (section or 1) * b
            section, digit, last_unit, last_big = 0, None, None, b
    return total + section + (digit or 0)


def number(s):
    """Digits of any script, or a CJK numeral word -> int; else None."""
    s = s.strip()
    v = digits_int(s)
    return v if v is not None else cjk_int(s)


def roman_ok(s):
    """An ASCII Roman numeral (either case), 1..3999."""
    return s.isascii() and len(s) <= 15 and not s.upper().startswith("MMMM") and roman_canonical(s)
