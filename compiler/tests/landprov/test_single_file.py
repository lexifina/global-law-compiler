"""An act held as one file (corpus_path names a .md file, cn sub/local units): the file is read as the whole
text of the act and its acquisition path is the file's own path."""
UNIT = {"unit": "s:test-cn", "part": "sub", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}
TEXT = ("# 某市某条例\n\n（2021年10月19日通过）\n\n第一条 为了规范管理，制定本条例。\n\n"
        "第二条 本条例适用于本市。\n\n第三条 本条例自公布之日起施行。\n").encode()


def test_single_file_act():
    from compiler.frontends.landprov import adapter
    row = {"act_id": "acts/x/2021/law-1", "corpus_path": "acts/x/2021/law-1.md", "title": "t",
           "official_url": "https://example.invalid/a.pdf", "stated": 3, "stated_pre": 0, "single_file": True}
    out = adapter.build_act(UNIT, row, {"law-1.md": TEXT})
    acq = out["acquisition"]
    assert len(acq) == 1 and acq[0]["path"] == "acts/x/2021/law-1.md"
    prov = [r for r in out["node"] if r.get("kind") == "provision"]
    assert len(prov) == 3
    # a folder act with the same file name keeps the folder path and its file role
    row2 = dict(row, corpus_path="acts/x/2021/law-1", single_file=False)
    out2 = adapter.build_act(UNIT, row2, {"law-1.md": TEXT})
    assert out2["acquisition"][0]["path"] == "acts/x/2021/law-1/law-1.md"
