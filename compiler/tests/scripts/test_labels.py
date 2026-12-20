"""Acceptance cases for the scripts family labels (blind labels: from printed text only)."""
import pytest
from scripts import labels as L
from scripts import numerals as N

CASES = [
    ("ja-Jpan/1", "第八百十七条の十", "provision", "art", "817_10"),
    ("ja-Jpan/1", "第三条の二", "provision", "art", "3_2"),
    ("ja-Jpan/1", "第一条ノ三", "provision", "art", "1_3"),
    ("ja-Jpan/1", "第１８２条", "provision", "art", "182"),
    ("ja-Jpan/1", "第二章の二", "division", "chp", "2_2"),
    ("ja-Jpan/1", "別表第一", "annex", "sch", "1"),
    ("ja-Jpan/1", "第一条から第三条まで", "provision", "art", "1..3"),
    ("ko-Kore/1", "제1조의2", "provision", "art", "1_2"),
    ("ko-Kore/1", "제 3 장", "division", "chp", "3"),
    ("ko-Kore/1", "①", "paragraph", "par", "1"),
    ("zh-Hans/1", "第二十三条", "provision", "art", "23"),
    ("zh-Hans/1", "第一百零二条", "provision", "art", "102"),
    ("zh-Hant/1", "第十條之一", "provision", "art", "10_1"),
    ("zh-Hant/1", "第 15-1 條", "provision", "art", "15-1"),
    ("zh-Hant/1", "第 一 編 總則", "division", "pt", "1"),
    ("el-Grek/1", "Άρθρο 103", "provision", "art", "103"),
    ("el-Grek/1", "Άρθρο 5Α", "provision", "art", "5%CE%B1"),
    ("el-Grek/1", "Άρθρο 22 Μη διακριτική μεταχείριση", "provision", "art", "22"),
    ("el-Grek/1", "Άρθρο 4 Η επιτροπή συγκροτείται", "provision", "art", "4"),
    ("el-Grek/1", "Άρθρο 5 Α", "provision", "art", "5%CE%B1"),
    ("el-Grek/1", "άρθρο 27.", "provision", "art", "27"),
    ("el-Grek/1", "Άρθρο 12 bis", "provision", "art", "12bis"),
    ("ar-Arab/1", "المادة (12)", "provision", "art", "12"),
    ("ar-Arab/1", "مادة 5 مكرر", "provision", "art", "5bis"),
    ("ar-Arab/1", "مادة ١٤", "provision", "art", "14"),
    ("ar-Arab/1", "المادة الأولى", "provision", "art", "1"),
    ("ar-Arab/1", "المادة الحادية عشرة", "provision", "art", "11"),
    ("ar-Arab/1", "المادة الثالثة والعشرون", "provision", "art", "23"),
    ("ar-Arab/1", "الفصل الثاني", "division", "chp", "2"),
    ("fa-Arab/1", "ماده ۱۲ مکرر", "provision", "art", "12bis"),
    ("fa-Arab/1", "تبصره ۱", "note", "note", "1"),
    ("he-Hebr/1", "סעיף 5א", "provision", "sec", "5%D7%90"),
    ("he-Hebr/1", "פרק ג׳", "division", "chp", "%D7%92"),
    ("hy-Armn/1", "Հոդված 12.1", "provision", "art", "12.1"),
    ("ka-Geor/1", "მუხლი 21²", "provision", "art", "21_2"),
    ("ka-Geor/1", "თავი IV", "division", "chp", "iv"),
    ("ru-Cyrl/1", "Статья 225.2", "provision", "art", "225.2"),
    ("ru-Cyrl/1", "Статья 5¹", "provision", "art", "5_1"),
    ("ru-Cyrl/1", "Глава 3", "division", "chp", "3"),
    ("uk-Cyrl/1", "Стаття 7", "provision", "art", "7"),
    ("sr-Cyrl/1", "Члан 12а", "provision", "art", "12%D0%B0"),
    ("kk-Cyrl/1", "1-бап", "provision", "art", "1"),
    ("th-Thai/1", "มาตรา ๙๐/๑๔ ทวิ", "provision", "sec", "90_14bis"),
    ("th-Thai/1", "มาตรา ๔ ฉ", "provision", "sec", "4sexies"),
    ("th-Thai/1", "หมวด ๒", "division", "chp", "2"),
    ("dv-Thaa/1", "ފަސްވަނަ ބާބު", "division", "chp", "5"),
    ("dv-Thaa/1", "(ހ)", "point", "item", "%DE%80"),
]

UNKNOWN = [("ru-Cyrl/1", "Статья пятая"), ("ja-Jpan/1", "第XX条"), ("th-Thai/1", "มาตรา"),
           ("ka-Geor/1", "თავი IIII"), ("ar-Arab/1", "المادة الفلانية"), ("ko-Kore/1", "조문"),
           ("zh-Hans/1", "第条"), ("dv-Thaa/1", "ބާބު"), ("he-Hebr/1", "חוק"), ("el-Grek/1", "")]


@pytest.mark.parametrize("gid,raw,kind,step,label", CASES)
def test_label(gid, raw, kind, step, label):
    r = L.parse(gid, raw)
    assert r is not None and (r.kind, r.step, r.label) == (kind, step, label)
    assert L.roundtrip_ok(gid, raw, r.label)


@pytest.mark.parametrize("gid,raw", UNKNOWN)
def test_unknown_is_none(gid, raw):
    assert L.parse(gid, raw) is None and L.canon(gid, raw) is None
    assert not L.roundtrip_ok(gid, raw, None)


def test_bidi_and_nbsp_ignored():
    assert L.canon("ar-Arab/1", "\u200fمادة\u00a05") == "5"
    assert L.canon("he-Hebr/1", "\u202bסעיף 5\u202c") == "5"


def test_range_end():
    r = L.parse("ja-Jpan/1", "第一条から第三条まで")
    assert r.end == "3" and r.label.split("..")[0] == "1"


def test_sort_key_numeric():
    assert L.sort_key("18za") > L.sort_key("18z")
    assert L.sort_key("10") > L.sort_key("9")
    assert L.sort_key("90_14bis") > L.sort_key("90_14")
    assert L.sort_key("1..3") == L.sort_key("1")


def test_escape_roundtrip():
    for lab in ("5%D7%90", "12%D0%B0", "%DE%80"):
        assert L.escape(L.unescape(lab)) == lab
    assert not L.roundtrip_ok("he-Hebr/1", "סעיף 5א", "5%25D7%2590")


def test_labels_ascii_only():
    for gid, raw, *_ in CASES:
        lab = L.canon(gid, raw)
        assert lab.isascii() and lab == L.escape(L.unescape(lab)) and " " not in lab


def test_numerals():
    assert N.cjk_int("八百十七") == 817 and N.cjk_int("一万二千") == 12000
    assert N.cjk_int("一〇二") == 102 and N.cjk_int("X") is None
    assert N.digits_int("١٤") == 14 and N.digits_int("۱۲") == 12 and N.digits_int("๙๐") == 90
    assert N.roman_ok("iv") and not N.roman_ok("iiii")


def test_render():
    assert L.render([("art", "3_2", False), ("par", "1", True)]) == "art:3_2/par:_1"


def test_every_grammar_has_rules():
    assert len(L.SCRIPTS) == 28 and all(L.GRAMMARS[g] for g in L.SCRIPTS)
