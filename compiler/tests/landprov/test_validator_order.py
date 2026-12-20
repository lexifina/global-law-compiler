"""C03_ord and C02_content_model on built acts: a contents block and the notes beside it keep byte order
among the children of the instrument, and an amendment note printed under a chapter heading is a note of
the chapter (a container has no own words)."""
from compiler.frontends.landprov import adapter, run

UNIT = {"unit": "l:x", "part": "local", "root": None, "licence": "t", "corpus_repo": "t",
        "retrieved_from": "x", "commit": "0" * 40}


def checks_of(text):
    one = adapter.build_act(UNIT, {"act_id": "a", "corpus_path": "a", "title": "t", "stated": 1, "stated_pre": 0},
                            {"a.md": ("---\ntitle: t\n---\n" + text).encode("utf-8")}, run="t")
    return one, run.verify_one(one, "t")


BODY = ("○甲規程\n平成16年4月1日\n訓令第11号\n甲規程の全部を改正する。\n目次\n"
        "第1章　総則(第1条―第2条)\n第2章　雑則(第3条)\n附則\n"
        "第1章　総則\n(令4条23・章名追加)\n(目的)\n第1条　甲\n第2条　乙\n"
        "第2章　雑則\n第3条　丙\n附　則\nこの規程は、公布の日から施行する。\n")


def test_contents_and_heading_note_pass_ord_and_content_model():
    one, v = checks_of(BODY)
    assert "C03_ord" not in v["failed_checks"] and "C02_content_model" not in v["failed_checks"]
    assert v["denominators"]["C03_ord"][1] > 0
    notes = [n for n in one["node"] if (n.get("ext") or {}).get("role") == "heading_note"]
    assert len(notes) == 1
