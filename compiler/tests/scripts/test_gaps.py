"""Cycle-3 cases: CJK unit-order controls (cross-tested with the Japanese pilot) and the gap grammars."""
import pytest
from scripts import labels as L
from scripts import numerals as N

ORDER_BAD = ["十十", "十百", "百百", "千千", "万万", "一万一万", "百千", "千万万", "二十十"]
ORDER_OK = [("一万百五十六", 10156), ("一万零一百五十六", 10156), ("一〇一五六", 10156), ("八百十七", 817),
            ("一千二百三十四万五千六百七十八", 12345678), ("十万", 100000), ("百万", 1000000),
            ("一億二千万", 120000000), ("二十三", 23), ("十", 10)]


@pytest.mark.parametrize("s", ORDER_BAD)
def test_cjk_rising_or_repeated_unit_is_none(s):
    assert N.cjk_int(s) is None


@pytest.mark.parametrize("s,v", ORDER_OK)
def test_cjk_descending_units(s, v):
    assert N.cjk_int(s) == v


def test_article_with_malformed_number_is_unknown():
    for raw in ("第十十条", "第十百条", "第百百条"):
        assert L.parse("ja-Jpan/1", raw) is None and L.parse("zh-Hans/1", raw) is None


GAPS = [
    ("he-Hebr/1", "פסקה (2)", "paragraph", "par", "2"),
    ("hy-Armn/1", "ՀԱՏՎԱԾ II", "division", "pt", "ii"),
    ("hy-Armn/1", "Հատված 3", "division", "pt", "3"),
    ("hy-Armn/1", "§ 1.2", "division", "subchp", "1.2"),
    ("th-Thai/1", "บรรพ ๑", "division", "bk", "1"),
    ("th-Thai/1", "๔. ผู้ซึ่ง", "point", "item", "4"),
    ("th-Thai/1", "(๑๒) ให้", "point", "item", "12"),
    ("bg-Cyrl/1", "ЧАСТ II", "division", "pt", "ii"),
    ("bg-Cyrl/1", "Част 3", "division", "pt", "3"),
    ("mk-Cyrl/1", "Амандман XXXVI", "provision", "amdt", "xxxvi"),
    ("ru-Cyrl/1", "статья 225.2", "provision", "art", "225.2"),
    ("uk-Cyrl/1", "стаття 5", "provision", "art", "5"),
    ("ko-Kore/1", "부칙 <법률 제12345호, 2014. 1. 1.>", "carried", "suppl", "12345"),
    ("ko-Kore/1", "부칙", "carried", "suppl", ""),
    ("ja-Jpan/1", "附則（平成一一年一二月二二日法律第一六〇号）抄", "carried", "suppl", "h11-160"),
    ("ja-Jpan/1", "附則（令和四年六月一七日法律第六八号）", "carried", "suppl", "r4-68"),
    ("ja-Jpan/1", "附則（昭和元年一二月二五日勅令第一号）", "carried", "suppl", "s1-1"),
    ("ja-Jpan/1", "附則", "carried", "suppl", ""),
    ("ja-Jpan/1", "附則別表第二", "annex", "sch", "2"),
    ("ja-Jpan/1", "様式第三", "annex", "form", "3"),
    ("ja-Jpan/1", "別図第二", "figure", "fig", "2"),
    ("ja-Jpan/1", "図2", "figure", "fig", "2"),
    ("dv-Thaa/1", "މާއްދާ 27", "provision", "art", "27"),
    ("dv-Thaa/1", "27. ދައުލަތުގެ", "provision", "art", "27"),
]


@pytest.mark.parametrize("gid,raw,kind,step,label", GAPS)
def test_gap_label(gid, raw, kind, step, label):
    r = L.parse(gid, raw)
    assert r is not None and (r.kind, r.step, r.label) == (kind, step, label), r
    assert L.escape(L.unescape(r.label)) == r.label


GAP_NONE = [
    ("ja-Jpan/1", "附則第一条の規定"),       # a citation in running text, not a heading
    ("ko-Kore/1", "부칙의 규정에 따라"),
    ("th-Thai/1", "4. Latin digits"),         # Thai items use Thai digits only
    ("dv-Thaa/1", "27. Latin text"),
    ("bg-Cyrl/1", "Част IIII"),
    ("mk-Cyrl/1", "Амандман 3"),
]


@pytest.mark.parametrize("gid,raw", GAP_NONE)
def test_gap_unknown(gid, raw):
    assert L.parse(gid, raw) is None


def test_render_unnumbered():
    assert L.render([("suppl", "", False), ("art", "1", False)]) == "suppl/art:1"
