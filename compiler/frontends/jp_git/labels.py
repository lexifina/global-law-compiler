"""Printed labels of the Japanese law corpus (pilot P5): native grammar.

The exact printed label is kept as read (label_raw); the label key is the
canonical form: numbers in ASCII digits, each branch number (の / ノ) joined
with "_", ranges written A..B. 第一条 -> 1, 第三条の二 -> 3_2, 第一条ノ三 -> 1_3,
第１８２条の６ -> 182_6, 第三十八条から第八十四条まで -> 38..84,
第一条乃至第三条 -> 1..3, 第三十四条及第三十五条 -> 34+35.
A label that cannot be read is None, never guessed.
"""
from __future__ import annotations

import re
import unicodedata

KDIG = {"〇": 0, "零": 0, "一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6,
        "七": 7, "八": 8, "九": 9}
KUNIT = {"十": 10, "百": 100, "千": 1000}
KCLS = "〇零一二三四五六七八九十百千"
NUM = r"[" + KCLS + r"]+|[0-9０-９]+"
UNITS = "条章節款目編"
_ART = re.compile(r"第(?P<n>" + NUM + r")条(?P<br>(?:[のノ](?:" + NUM + r"))*)")
_RANGE = re.compile(r"(?P<a>第(?:" + NUM + r")条(?:[のノ](?:" + NUM + r"))*)から"
                    r"(?P<b>第(?:" + NUM + r")条(?:[のノ](?:" + NUM + r"))*)まで")
_ONE = r"第(?:" + NUM + r")条(?:[のノ](?:" + NUM + r"))*"
_JOIN = re.compile(r"(?P<a>" + _ONE + r")(?:および|及び|及ビ|及)(?P<b>" + _ONE + r")")
_NAISHI = re.compile(r"(?P<a>" + _ONE + r")乃至(?P<b>" + _ONE + r")")
_DIV = re.compile(r"第(?P<n>" + NUM + r")(?P<u>[編章節款目])(?P<br>(?:の(?:" + NUM + r"))*)")
IROHA = "イロハニホヘトチリヌルヲワカヨタレソツネナラムウヰノオクヤマケフコエテアサキユメミシヱヒモセス"


def num(s: str) -> int | None:
    """Kanji (positional or with 十百千) or ASCII / full-width digits -> int."""
    if not s:
        return None
    t = unicodedata.normalize("NFKC", s)
    if t.isdigit():
        return int(t)
    if any(c not in KDIG and c not in KUNIT for c in s):
        return None
    if not any(c in KUNIT for c in s):          # positional: 二〇二 -> 202
        return int("".join(str(KDIG[c]) for c in s))
    # Unit form: each unit (千 百 十) at most once, in strictly descending
    # order, each preceded by at most one digit 1-9; 〇 not allowed here.
    # 十十, 十百, 百百 and 二三十 are malformed -> None (FLAG-10156).
    total, cur, last = 0, None, 10 ** 9
    for c in s:
        if c in KDIG:
            if cur is not None or KDIG[c] == 0:
                return None
            cur = KDIG[c]
        else:
            u = KUNIT[c]
            if u >= last:
                return None
            total += (1 if cur is None else cur) * u
            cur, last = None, u
    return total + (cur or 0)


def _branches(br: str) -> list[int] | None:
    out = []
    for p in re.split(r"[のノ]", br)[1:]:
        v = num(p)
        if v is None:
            return None
        out.append(v)
    return out


def art_key(label: str) -> str | None:
    """Key of one article label (第N条[のM]...) or a range (A..B)."""
    m = _RANGE.fullmatch(label)
    if m:
        a, b = art_key(m.group("a")), art_key(m.group("b"))
        return None if a is None or b is None else a + ".." + b
    m = _NAISHI.fullmatch(label)
    if m:
        a, b = art_key(m.group("a")), art_key(m.group("b"))
        return None if a is None or b is None else a + ".." + b
    m = _JOIN.fullmatch(label)
    if m:
        a, b = art_key(m.group("a")), art_key(m.group("b"))
        return None if a is None or b is None else a + "+" + b
    m = _ART.fullmatch(label)
    if not m:
        return None
    n, br = num(m.group("n")), _branches(m.group("br"))
    if n is None or br is None:
        return None
    return "_".join(str(x) for x in [n, *br])


def lead_article(line: str):
    """(label_raw, key, end) when the line opens with an article label followed by the
    full-width space (or end of line); None otherwise. Ranges are taken first."""
    for rx in (_RANGE, _NAISHI, _JOIN, _ART):
        m = rx.match(line)
        if m and (m.end() == len(line) or line[m.end()] in "　 "):
            raw = m.group(0)
            k = art_key(raw)
            if k is not None:
                return raw, k, m.end()
    return None


def division(line: str):
    """(label_raw, unit, key) of a division heading body such as 第五章の四　…"""
    m = _DIV.match(line)
    if not m or not (m.end() == len(line) or line[m.end()] in "　 "):
        return None
    n, br = num(m.group("n")), _branches(m.group("br"))
    if n is None or br is None:
        return None
    return m.group(0), m.group("u"), "_".join(str(x) for x in [n, *br])


def point_key(raw: str) -> str | None:
    """Item labels: 一, 八の二, イ, （１）, （ｉ）, １ -> canonical key."""
    s = raw
    paren = s.startswith("（") and s.endswith("）")
    if paren:
        s = s[1:-1]
    parts = re.split(r"[のノ]", s) if not (len(s) == 1 and s in IROHA) else [s]
    out = []
    for p in parts:
        v = num(p)
        if v is not None:
            out.append(str(v))
        elif len(p) == 1 and p in IROHA:
            out.append(p)
        elif p and unicodedata.normalize("NFKC", p).isalpha() and unicodedata.normalize("NFKC", p).isascii():
            out.append(unicodedata.normalize("NFKC", p).lower())
        else:
            return None
    k = "_".join(out)
    return "(" + k + ")" if paren else k
