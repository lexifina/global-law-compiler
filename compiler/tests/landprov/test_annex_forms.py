"""Annex lines of Japanese reiki form lists (B1.3/B1.7 rank 760): every printed form heading opens its own
annex, including a form with sub-forms (第29号様式甲乙, 第9号様式の2甲), a joint heading
(第25号様式から第27号様式まで, 第12号様式及び第13号様式) and a heading with its deletion on the same
line (第27号様式　削除, 第39号様式(第77条)　削除). A sentence that merely names a form is never an annex line."""
import pytest
from compiler.frontends.landprov import adapter

YES = ["第28号様式", "第29号様式甲乙", "第29号様式甲(第62条)", "第9号様式の2甲(第22条関係)",
       "第25号様式から第27号様式まで", "第12号様式及び第13号様式\u3000削除", "第27号様式\u3000削除",
       "第39号様式(第77条)\u3000削除", "別表第1の2(第3条関係)", "様式第3号", "別表", "別記様式(第2条関係)"]
NO = ["第29号様式甲乙によるものとする。", "第28号様式の支払証を交付する", "小切手振出済通知書", "第62条"]


@pytest.mark.parametrize("line", YES)
def test_annex_line_yes(line):
    assert adapter.ANNEX_LINE.match(line), line


@pytest.mark.parametrize("line", NO)
def test_annex_line_no(line):
    assert not adapter.ANNEX_LINE.match(line), line


UNIT = {"unit": "l:test-jp", "part": "l", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}
ROW = {"act_id": "acts", "corpus_path": "acts", "title": "t", "official_url": None, "stated": 2, "stated_pre": 0}
F = ("---\ntitle: 規則\n---\n第１条　この規則は、定める。\n\n第２条　市長は、定める。\n\n附　則\nこの規則は、施行する。\n\n"
     "第24号様式\n債権内訳書\n第25号様式から第27号様式まで\n削除\n第28号様式\n支払証\n"
     "第29号様式甲乙\n小切手振出済通知書\n第30号様式\n小切手償還請求書\n").encode()


def test_each_form_is_its_own_annex():
    out = adapter.build_act(UNIT, ROW, {"a.md": F})
    anx = [n for n in out["node"] if n["kind"] == "annex"]
    assert len(anx) == 5
    assert out["_stats"]["annex"] == 5
    assert len([n for n in out["node"] if n["kind"] == "provision" and n.get("label_raw")]) >= 2
