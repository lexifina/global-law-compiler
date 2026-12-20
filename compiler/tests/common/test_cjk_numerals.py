"""common/cjk_numerals: both drafting styles over 1..99,999, positional years, and the malformed words on
which the five earlier readers (jp_git.num, landprov.kan, landact.ja_int, scripts.cjk_int,
marker_screen._to_int) disagreed when compared on 16 Dec 2026."""
import pytest

from frontends.common.cjk_numerals import CJK_RUN, MAX_DIGITS, cjk_int, digits_int, number

D = "〇一二三四五六七八九"


def ja(n):
    """Japanese statute style: 百五, 千十, 一万二千 (no zero filler, no 一 before 十 百 千)."""
    out = ""
    w, n = divmod(n, 10000)
    if w:
        out += ja(w) + "万"
    for u, ch in ((1000, "千"), (100, "百"), (10, "十")):
        q, n = divmod(n, u)
        if q:
            out += ("" if q == 1 else D[q]) + ch
    return out + (D[n] if n else "")


def zh(n):
    """Chinese statute style: 一百零一, 一千零一十, 十二, 一万零五 (zero filler, 一 before 十 inside)."""
    def sec(m, lead):
        s, out, zero = str(m).rjust(4, "0"), "", False
        for p, c in enumerate(s):
            d, u = int(c), 3 - p
            if d == 0:
                zero = zero or bool(out) or not lead
                continue
            if zero and (out or not lead):
                out += "零"
            zero = False
            unit = {3: "千", 2: "百", 1: "十", 0: ""}[u]
            out += unit if (d == 1 and u == 1 and lead and not out) else D[d] + unit
        return out
    w, r = divmod(n, 10000)
    if not w:
        return sec(r, True)
    return sec(w, True) + "万" + (sec(r, False) if r else "")


@pytest.mark.parametrize("style", [ja, zh])
def test_every_number_1_to_99999_both_styles(style):
    bad = [(n, style(n), cjk_int(style(n))) for n in range(1, 100000) if cjk_int(style(n)) != n]
    assert bad == [], bad[:5]


@pytest.mark.parametrize("s,v", [
    ("十二", 12), ("百五", 105), ("一百零一", 101), ("一千〇二", 1002), ("一千零一十", 1010),
    ("一百十", 110), ("一百一十", 110), ("二〇二三", 2023), ("一〇二", 102), ("〇", 0), ("零", 0),
    ("两百", 200), ("兩千", 2000), ("两万", 20000), ("一万", 10000), ("万", 10000), ("十万", 100000),
    ("二百五十万", 2500000), ("九十九万", 990000), ("一万零五", 10005), ("一万零五百", 10500),
    ("一億二千万", 120002000 - 2000), ("壱", 1), ("弐", 2), ("参", 3),
])
def test_well_formed(s, v):
    assert cjk_int(s) == v


@pytest.mark.parametrize("s", [
    "", "十十", "十百", "百百", "千千", "二三十", "二十两", "两", "两十", "零一", "〇一", "一百零", "一千零十",
    "一百零零一", "万万", "一万万", "一万二万", "万億", "廿", "卅", "拾", "佰", "仟", "12", "１２", "Ⅳ", "第一条",
    "一" * (MAX_DIGITS + 1), "九" * 40,
])
def test_malformed_is_none(s):
    assert cjk_int(s) is None


def test_never_raises_on_odd_input():
    for s in (None, 12, b"\xe4\xb8\x80", "十\u200b二", " 十二 "):
        assert cjk_int(s) is None


def test_number_reads_digits_of_any_script_then_words():
    assert number("12") == 12 and number("１２") == 12 and number("١٢") == 12 and number("๑๒") == 12
    assert number(" 十二 ") == 12 and number("x") is None and number("") is None
    assert digits_int("1" * (MAX_DIGITS + 1)) is None


def test_value_bound():
    assert cjk_int("九億九千九百九十九万九千九百九十九") == 999999999
    assert cjk_int("十億") is None


def test_run_finds_the_number_in_a_label():
    assert [cjk_int(m) for m in CJK_RUN.findall("第一百零一条之二")] == [101, 2]
    assert [cjk_int(m) for m in CJK_RUN.findall("第十二条の三")] == [12, 3]
