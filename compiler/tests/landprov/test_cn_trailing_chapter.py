"""The next chapter's heading printed at the foot of a CJK article file ("第二章　公平竞争") is a following
structural heading, not article text; a chapter reference that is a sentence stays in the article."""
from _lp_util import build, text, kind


def test_trailing_chapter_heading():
    a = "第九条　国家建立健全信息。\n\n第二章　公平竞争\n"
    out = build({"art-009.md": a.encode(), "art-010.md": "第十条　公平竞争审查。\n".encode()}, 2, unit="2:cn-test")
    p = [x for x in kind(out, "provision") if x["ext"]["file"] == "art-009.md"][0]
    assert "第二章" not in text(out, p)
    h = kind(out, "heading", "structural_heading_following")
    assert len(h) == 1 and text(out, h[0]) == "第二章　公平竞争"


def test_trailing_chapter_with_quote_mark():
    a = "第十八条　本条例由财政部解释。\n第四章”稅款的交納、退補\n"
    out = build({"art-018.md": a.encode()}, 1, unit="2:cn-test")
    h = kind(out, "heading", "structural_heading_following")
    assert len(h) == 1 and text(out, h[0]).startswith("第四章")


def test_chapter_reference_sentence_stays():
    a = "第九条　依照本法规定执行。\n第二章规定的事项，由国务院规定。\n"
    out = build({"art-009.md": a.encode()}, 1, unit="2:cn-test")
    assert not kind(out, "heading", "structural_heading_following")
    assert "第二章规定的事项" in text(out, kind(out, "provision")[0])
