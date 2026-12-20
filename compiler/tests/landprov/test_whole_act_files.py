"""Whole-act files in a folder unit (Japanese municipal reiki, Taiwanese city law): one file holds a whole
regulation. The body splits at article lines (第N条 / 第 N 條), or at point lines (一、) when no article line
is present; the ordinary range stops at the first 附則 or annex line; 附則 opens a division (original) or a
carried block (附則（…）, the amending act's supplementary provisions); 別表/様式 open an annex; a 目次
block is a contents note, never a provision (B1.7)."""
from compiler.frontends.landprov import adapter

UNIT = {"unit": "l:test-jp", "part": "l", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}
ROW = {"act_id": "acts", "corpus_path": "acts", "title": "t", "official_url": None, "stated": 4, "stated_pre": 0}
A = ("---\ntitle: 甲\n---\n○甲条例\n\n（目的）\n第１条　この条例は、目的を定める。\n\n第２条　市長は、定める。\n\n"
     "附　則\nこの条例は、公布の日から施行する。\n\n附　則（平成２年条例第３号）\nこの条例は、施行する。\n\n"
     "別表第１（第２条関係）\n区分　金額\n").encode()
B = "---\ntitle: 乙\n---\n第１条　乙。\n第２条　乙二。\n".encode()


def _build(files):
    return adapter.build_act(UNIT, ROW, files)


def _kinds(out, kind):
    return [n for n in out["node"] if n["kind"] == kind]


def _text(out, n):
    t = {x["text_sha256"] if "text_sha256" in x else x.get("sha256"): x for x in out["text"]}
    return n["segments"]


def test_two_files_split_at_articles():
    out = _build({"a.md": A, "b.md": B})
    main = [n for n in _kinds(out, "provision") if n["parent_key"] == out["tree"][0]["root_key"]]
    assert [n["label_raw"] for n in main] == ["第１条", "第２条", "第１条", "第２条"]
    keys = [n["ext"]["provision_candidate"] for n in _kinds(out, "provision")]
    assert len(keys) == len(set(keys)), "file prefix keeps keys distinct"
    assert len([n for n in _kinds(out, "note") if n["parent_key"] == out["tree"][0]["root_key"]]) == 2


def test_caption_joins_its_article():
    out = _build({"a.md": A})
    p1 = _kinds(out, "provision")[0]
    s, e = p1["segments"][0][1], p1["segments"][0][2]
    assert A[s:e].decode().startswith("（目的）\n第１条")


def test_supplementary_and_annex():
    out = _build({"a.md": A})
    div, car, anx = _kinds(out, "division"), _kinds(out, "carried"), _kinds(out, "annex")
    assert len(div) == 1 and len(car) == 1 and len(anx) == 1
    under = {n["parent_key"] for n in _kinds(out, "provision")}
    assert div[0]["node_key"] in under and car[0]["node_key"] in under
    assert out["_stats"]["supplementary"] == 2 and out["_stats"]["annex"] == 1


def test_contents_block_is_note():
    t = ("---\ntitle: 丙\n---\n目次\n第１条　目的\n第２条　定義\n\n第１条　この条例は、定める。\n"
         "第２条　この条例で、定める。\n").encode()
    out = _build({"c.md": t})
    p = _kinds(out, "provision")
    assert len(p) == 2
    s = p[0]["segments"][0][1]
    assert t[s:].decode().startswith("第１条　この条例は")


def test_tw_article_heading_and_points():
    o = "## 第 1 條\n本自治條例依法制定之。\n\n## 第 2 條\n本自治條例自公布日施行。\n".encode()
    out = _build({"FL1.md": o})
    assert len(_kinds(out, "provision")) == 2
    r = "---\ntitle: 要點\n---\n一、為辦理事項，特訂定本要點。\n二、本要點之主管機關。\n三、施行。\n".encode()
    out = _build({"FL2.md": r})
    assert len(_kinds(out, "provision")) == 3


def test_replay_exact():
    o1, o2 = _build({"a.md": A, "b.md": B}), _build({"a.md": A, "b.md": B})
    assert o1["tree"][0]["tree_id"] == o2["tree"][0]["tree_id"]
    assert [n["node_key"] for n in o1["node"]] == [n["node_key"] for n in o2["node"]]


def test_spans_cover_file_once():
    out = _build({"a.md": A})
    root = out["tree"][0]["root_key"]
    top = sorted((n for n in out["node"] if n["parent_key"] == root), key=lambda n: n["ord"])
    ends = [(n["segments"][0][1], n["segments"][0][2]) for n in top]
    for (s1, e1), (s2, e2) in zip(ends, ends[1:]):
        assert e1 <= s2
