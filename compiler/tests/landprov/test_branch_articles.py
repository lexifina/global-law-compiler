"""Branch articles (第14条の2 after 第14条) open provisions of their own: a leaf never holds two ascending
article designations (marker_screen.collapsed on the B1 sample: 1,001 of 1,072 collapsed leaves were 条の2)."""
from compiler.frontends.landprov import adapter, run

UNIT = {"unit": "l:x", "part": "local", "root": None, "licence": "t", "corpus_repo": "t",
        "retrieved_from": "x", "commit": "0" * 40}

BODY = ("○乙条例\n平成10年3月1日\n条例第2号\n"
        "(目的)\n第1条　甲\n第2条　乙\n第2条の2　乙の二\n第2条の3　乙の三\n第3条　丙\n"
        "附　則\nこの条例は、公布の日から施行する。\n")


def test_branch_articles_are_provisions():
    one = adapter.build_act(UNIT, {"act_id": "a", "corpus_path": "a", "title": "t", "stated": 5, "stated_pre": 0},
                            {"a.md": ("---\ntitle: t\n---\n" + BODY).encode("utf-8")}, run="t")
    data = BODY.encode("utf-8")
    texts = []
    for n in one["node"]:
        if n["kind"] == "provision":
            seg = n["segments"][0]
            texts.append(("---\ntitle: t\n---\n" + BODY).encode("utf-8")[seg[1]:seg[2]].decode("utf-8"))
    heads = [t.lstrip("(目的)\n").split("\u3000")[0] for t in texts if "条" in t[:8] or "(目的)" in t]
    assert any(t.startswith("第2条の2") for t in texts)
    assert any(t.startswith("第2条の3") for t in texts)
    assert not any("第2条の2" in t and t.startswith("第2条　") for t in texts)
    assert sum(1 for t in texts if "第" in t[:6] and "条" in t[:8]) >= 5
