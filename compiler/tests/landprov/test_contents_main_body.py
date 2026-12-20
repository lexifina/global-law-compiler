"""B1.4: Japanese contents blocks, reference lines, joint article lines and the main-body count."""
from compiler.frontends.landprov import adapter, labels

UNIT = {"unit": "l:x", "part": "local", "root": None, "licence": "t", "corpus_repo": "t",
        "retrieved_from": "x", "commit": "0" * 40}


def build(text):
    out = adapter.build_act(UNIT, {"act_id": "a", "corpus_path": "a", "title": "t", "stated": 1, "stated_pre": 0},
                            {"a.md": ("---\ntitle: t\n---\n" + text).encode("utf-8")})
    return out, out["_stats"]


def labs(out):
    return [n.get("label_raw") for n in out["node"] if n["kind"] == "provision"]


def test_reference_line_is_not_an_article():
    lines = ["第1条　目的", "第2条　定義", "第38条第1項第1号", "第3条　雑則"]
    got = [l[0] for _, l in adapter._article_lines(lines, 0)]
    assert got == ["art:1", "art:2", "art:3"]


def test_term_after_designation_opens_article():
    # 第11条第1号被保険者は: article 11 whose text begins with the term 第1号被保険者
    lines = ["第10条町長は", "第11条第1号被保険者は，毎年", "第12条上勝町は"]
    assert [l[0] for _, l in adapter._article_lines(lines, 0)] == ["art:10", "art:11", "art:12"]


def test_joint_line_counts_its_articles():
    body = "第18条　甲\n第19条及び第20条　削除\n第21条　乙\n"
    out, st = build(body)
    assert st["provisions_main"] == 3 and st["articles_main"] == 4
    j = [n for n in out["node"] if n.get("label_raw") == "第19条"]
    assert j and j[0]["ext"]["covers"] == ["art:19", "art:20"]


def test_range_joint_line():
    assert adapter._joint_covers(("art:3", "第3条"), "から第5条まで　削除") == ["art:3", "art:4", "art:5"]
    assert adapter._joint_covers(("art:3", "第3条"), "　削除") is None


def test_contents_with_preamble_entry_first():
    lines = ["目次", "前文", "第1章　総則(第1条)", "第2章　雑則(第2条)", "附則", "前文", "本文", "第1章　総則",
             "第1条　甲", "第2章　雑則", "第2条　乙"]
    t, j = adapter._contents(lines, 0)
    assert t == 0 and lines[j] == "第1章　総則"


def test_chapter_without_space():
    assert labels.line_label("第1章上勝町が行う介護保険")[0] == "chap:1"
    assert labels.line_label("第1章の規定により") is None or labels.line_label("第1章の規定により")[0] != "chap:1"


def test_supplementary_not_in_main_body():
    body = "第1条　甲\n第2条　乙\n附則\n第1条　施行\n第2条　経過\n附則(令和5年6月1日規則第15号)\nこの規則は施行する。\n"
    out, st = build(body)
    assert st["provisions_main"] == 2 and st["articles_main"] == 2
    sup = [n for n in out["node"] if n["kind"] == "provision" and n["ext"].get("part") == "supplementary"]
    assert len(sup) >= 2
