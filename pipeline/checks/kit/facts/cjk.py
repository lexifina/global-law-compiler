"""CJK numeral words read to integers: one reading for every frontend (zh, ja, ko hanja, positional).

Interface (stable):
    cjk_int(s)  -> int | None   a CJK numeral word only (十二, 一百零一, 二〇二三, 两百, 一万二千)
    number(s)   -> int | None   decimal digits of any script (12, １２, ١٢) or a CJK numeral word
    CJK_CHARS   str             every character cjk_int can read
    CJK_RUN     re.Pattern      one maximal run of those characters (for finding a number in a label)

Each reading is exact or fails (None); nothing is guessed and nothing raises on text input.
Rules (all enforced):
  * positional form: digits only, 2..MAX_DIGITS of them, no leading zero (一〇二 -> 102, 二〇二三 -> 2023,
    〇一 -> None); a lone digit is that digit (〇 and 零 -> 0);
  * unit form: inside a section the units 十 < 百 < 千 strictly fall (十十, 十百, 百百, 千千 -> None);
    big units 万/萬 < 亿/億 strictly fall across sections;
  * two digits in a row outside positional form -> None (二三十);
  * a zero (〇 or 零) only right after a unit and before a non-zero digit (一百零一, 一千〇二, 一万零五,
    一千零一十); 一千零十 -> None (the statute form is 一千零一十);
  * 两/兩 (two) only directly before 百, 千, 万/萬 or 亿/億 (两百 -> 200); 二十两 and a lone 两 -> None;
  * 十 with no digit before it means 10 (十二 -> 12, 一百十 -> 110 as well as 一百一十);
  * old forms 壱 弐 参 read as 1 2 3; 廿 卅 and the financial forms 拾 佰 仟 are not read (None);
  * at most MAX_DIGITS decimal digits in the value, checked before int(): longer -> None.
"""
import re
import unicodedata

MAX_DIGITS = 9

DIGIT = {"\u3007": 0, "\u96f6": 0, "\u4e00": 1, "\u4e8c": 2, "\u4e09": 3, "\u56db": 4, "\u4e94": 5,
         "\u516d": 6, "\u4e03": 7, "\u516b": 8, "\u4e5d": 9, "\u58f1": 1, "\u5f10": 2, "\u53c2": 3}
LIANG = {"\u4e24": 2, "\u5169": 2}                      # 两 兩
UNIT = {"\u5341": 10, "\u767e": 100, "\u5343": 1000}    # 十 百 千
BIG = {"\u4e07": 10 ** 4, "\u842c": 10 ** 4, "\u4ebf": 10 ** 8, "\u5104": 10 ** 8}  # 万 萬 亿 億
CJK_CHARS = "".join(DIGIT) + "".join(LIANG) + "".join(UNIT) + "".join(BIG)
CJK_RUN = re.compile("[" + CJK_CHARS + "]+")
_LIMIT = 10 ** MAX_DIGITS


def cjk_int(s):
    """CJK numeral word -> int, or None when malformed or not a CJK numeral word."""
    if not isinstance(s, str) or not s or len(s) > 4 * MAX_DIGITS or any(c not in CJK_CHARS for c in s):
        return None
    if all(c in DIGIT for c in s):                       # positional
        if len(s) > MAX_DIGITS or (len(s) > 1 and DIGIT[s[0]] == 0):
            return None                                   # too long, or a leading zero (〇一)
        return int("".join(str(DIGIT[c]) for c in s))
    total, section, digit = 0, 0, None
    last_unit, last_big = None, None
    n = len(s)
    for k, c in enumerate(s):
        nxt = s[k + 1] if k + 1 < n else None
        if c in DIGIT and DIGIT[c] == 0:
            prev = s[k - 1] if k else None
            if (prev is None or (prev not in UNIT and prev not in BIG) or nxt is None
                    or nxt in UNIT or nxt in BIG or (nxt in DIGIT and DIGIT[nxt] == 0)):
                return None
            continue
        if c in DIGIT or c in LIANG:
            if digit is not None:
                return None
            if c in LIANG and not (nxt in BIG or nxt in ("\u767e", "\u5343")):
                return None
            digit = DIGIT.get(c, 2)
            continue
        if c in UNIT:
            u = UNIT[c]
            if last_unit is not None and u >= last_unit:
                return None
            section += (1 if digit is None else digit) * u
            last_unit, digit = u, None
            continue
        b = BIG[c]                                        # big unit
        if last_big is not None and b >= last_big:
            return None
        section += digit or 0
        if section == 0:
            if k == 0:
                section = 1                               # 万 alone -> 10000
            else:
                return None
        total += section * b
        section, digit, last_unit, last_big = 0, None, None, b
    value = total + section + (digit or 0)
    return value if value < _LIMIT else None


def digits_int(s):
    """Decimal digits of any script (Unicode Nd: ASCII, full-width, Arabic-Indic, Thai ...) -> int, else None."""
    if not isinstance(s, str) or not s or len(s) > MAX_DIGITS:
        return None
    out = []
    for c in s:
        if unicodedata.category(c) != "Nd":
            return None
        out.append(str(unicodedata.decimal(c)))
    return int("".join(out))


def number(s):
    """Digits of any script, or a CJK numeral word -> int; else None. Surrounding space is ignored."""
    if not isinstance(s, str):
        return None
    s = s.strip()
    v = digits_int(s)
    return v if v is not None else cjk_int(s)


_JA_DIGITS = r'[0-9０-９]+'
_JA_PART = rf'(?:{_JA_DIGITS}|[{CJK_CHARS}]+)'
_JA_ITEM = re.compile(
    rf'^(?:-\s+)?(?:({_JA_PART}(?:の{_JA_PART})*)[　 \t]+'
    rf'|([（(]{_JA_DIGITS}[)）](?:の{_JA_PART})+)\s+'
    rf'|[（(]({_JA_DIGITS})[)）](?!の{_JA_PART})\s*)(?=\S)')


def read_japanese_item(t: str) -> tuple[str, str] | None:
    """Read a left-aligned Japanese printed number and its index, not its place in a list.

    Call on one stripped body line, before compatibility normalization. Plain numbers need
    a field space. For a simple parenthesized number the token is the digits inside the
    parentheses; for a chain the entire contiguous token is returned (e.g. （２）の３).
    Arabic digits may be half or full width. Context (table, level, quotation) is external.
    """
    m = _JA_ITEM.match(t)
    if not m:
        return None
    raw = next(v for v in m.groups() if v)
    parts = [number(v.strip('()（）')) for v in raw.split('の')]
    if None in parts:
        return None
    return raw, '_'.join(map(str, parts))
