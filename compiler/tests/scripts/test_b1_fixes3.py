"""Recall tests for Korean supplementary block headings seen in the B1 sample at 14ff0e1
(C03 carried counts below the index: i569, i570, i592, i619)."""
import pytest

from compiler.frontends.scripts import labels as L

CASES = [
    ("부 칙 <김포시의회 조례 지방자치법 개정에 따른 조문정비 등 일괄개정 조례>(2008. 1. 4. 조례 제693호)", "693"),
    ("부 칙 <조례 2336호, 2026. 11. 24.>", "2336"),
    ("부 칙 <조례 재805호, 2015. 12. 7.>", "805"),
    ("부 칙 [2023. 12. 20.]", "2023-12-20"),
    ("부 칙 (보령시 행정기구 및 정원운영에 관한 조례 전부개정조례) <제2098호, 2024. 7. 10.>", "2098"),
    ("부 칙 <조례 제1735호, 2020. 9. 29.> (김포시 위원회 설치 및 운영 기본조례)", "1735"),
    ("부 칙 (2010. 4. 14. 조례 제860호)", "860"),
    ("부 칙 <제1893호, 2021. 12. 31.>", "1893"),
]


@pytest.mark.parametrize("text,label", CASES)
def test_ko_suppl_heading(text, label):
    r = L.parse("ko-Kore/1", text)
    assert r is not None and r.kind == "carried" and r.label == label


def test_ko_article_not_suppl():
    r = L.parse("ko-Kore/1", "제2조(다른 조례의 개정) ㉔ 보령시 행정기구 조례 제2098호")
    assert r is None or r.kind != "carried"


@pytest.mark.parametrize("text,label", [
    ("부 칙 (2003·01·15)", "2003-01-15"),
    ("부 칙 < 96. 11. 26.>", "96-11-26"),
    ("부 칙 (2007. 5. 9.)", "2007-05-09"),
    ("부 칙 <조례 제1209호, 2017ㆍ6ㆍ9>", "1209"),
])
def test_ko_suppl_dated_forms(text, label):
    r = L.parse("ko-Kore/1", text)
    assert r is not None and r.kind == "carried" and r.label == label
