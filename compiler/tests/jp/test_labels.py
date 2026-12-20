"""Independent labelled cases for the Japanese native label grammar (P5)."""
import pytest

from jp_git import labels as L

ART = [
    ("第一条", "1"), ("第三条の二", "3_2"), ("第一条ノ三", "1_3"),
    ("第１８２条の６", "182_6"), ("第１８２条", "182"), ("第十条", "10"),
    ("第二十一条", "21"), ("第百条", "100"), ("第千条", "1000"),
    ("第三百五十八条の二の三", "358_2_3"), ("第千百十一条", "1111"),
    ("第三十八条から第八十四条まで", "38..84"),
    ("第二十九条から第三十一条まで", "29..31"),
    ("第一条乃至第三条", "1..3"), ("第三十四条及第三十五条", "34+35"),
    ("第五条の二及び第五条の三", "5_2+5_3"), ("第七条及ビ第八条", "7+8"),
]


@pytest.mark.parametrize("raw,key", ART)
def test_art_key(raw, key):
    assert L.art_key(raw) == key


@pytest.mark.parametrize("raw", ["第条", "第一章", "一条", "第一条ノ", "第A条",
                                 "第三条の二項", "附則", "", "第一十条x"])
def test_non_labels(raw):
    assert L.art_key(raw) is None


@pytest.mark.parametrize("line,raw,key", [
    ("第八条　削除", "第八条", "8"),
    ("第二十九条から第三十一条まで　削除", "第二十九条から第三十一条まで", "29..31"),
    ("第三十四条及第三十五条　削除", "第三十四条及第三十五条", "34+35"),
    ("第三十六条　使用者は、", "第三十六条", "36"),
    ("第１８２条の６　前条", "第１８２条の６", "182_6"),
    ("第五条", "第五条", "5"),
])
def test_lead_article(line, raw, key):
    r = L.lead_article(line)
    assert r is not None and r[0] == raw and r[1] == key
    assert r[2] == len(raw)


@pytest.mark.parametrize("line", ["第三条の規定により", "前条の場合", "２　前項", "第一章　総則"])
def test_lead_article_rejects(line):
    assert L.lead_article(line) is None


@pytest.mark.parametrize("line,unit,key", [
    ("第一章　総則", "章", "1"), ("第六章の二　寄宿舎", "章", "6_2"),
    ("第二節　雑則", "節", "2"), ("第一款　通則", "款", "1"), ("第三編　債権", "編", "3"),
])
def test_division(line, unit, key):
    r = L.division(line)
    assert r is not None and r[1] == unit and r[2] == key


@pytest.mark.parametrize("raw,key", [
    ("一", "1"), ("八の二", "8_2"), ("イ", "イ"), ("ロ", "ロ"), ("（１）", "(1)"),
    ("（ｉ）", "(i)"), ("１", "1"), ("十二", "12"), ("（二）", "(2)"),
])
def test_point_key(raw, key):
    assert L.point_key(raw) == key


def test_num_forms():
    assert L.num("二〇二") == 202
    assert L.num("百一") == 101
    assert L.num("１２") == 12
    assert L.num("一一十") is None
    assert L.num("") is None


# FLAG-10156: repeated or rising multipliers are malformed, never normalised.
@pytest.mark.parametrize("bad", ["第十十条", "第十百条", "第百百条", "第千千条",
                                 "第十千条", "第二三十条", "第百〇五条",
                                 "第三条の十十", "第十十条から第二十条まで"])
def test_malformed_orders_abstain(bad):
    assert L.art_key(bad) is None


@pytest.mark.parametrize("good,key", [("第二十条", "20"), ("第百十条", "110"),
                                      ("第二百条", "200"), ("第八百十七条", "817"),
                                      ("第千二百三十四条", "1234"), ("第一〇二条", "102"),
                                      ("第１８２条の６", "182_6")])
def test_descending_controls(good, key):
    assert L.art_key(good) == key
