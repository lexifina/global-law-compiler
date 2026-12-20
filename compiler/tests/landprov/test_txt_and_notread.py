"""A .txt text file (not index.txt) is act text: body.txt is the whole act (2:pk folders hold body.txt and
record.json only); a file that is not UTF-8 (a PDF beside its .md) is a not-read row whose document is the
source's own id (sha256), with the acquisition kept in ext."""
UNIT = {"unit": "2:test-pk", "part": "2", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}
BODY = "THE X ORDINANCE, 2005\n\n1. Short title.- This Ordinance may be called the X Ordinance.\n\n" \
       "2. Definitions.- In this Ordinance, unless the context otherwise requires.\n"


def test_body_txt_is_whole_act():
    from compiler.frontends.landprov import adapter
    assert adapter.file_role("body.txt") == "whole"
    row = {"act_id": "text/pk-1", "corpus_path": "text/pk-1", "title": "t", "official_url": None,
           "stated": 2, "stated_pre": 0}
    out = adapter.build_act(UNIT, row, {"body.txt": BODY.encode(), "record.json": b"{}"})
    assert out.get("tree"), "a body.txt folder is not empty"
    # the engine's splitter decides the provisions of a whole-text file (the 2:pk index states 339 rows for
    # 309 acts): the tree holds at least one provision and every body byte is inside the tree
    assert sum(1 for n in out["node"] if n["kind"] == "provision") >= 1
    root = [n for n in out["node"] if not n.get("parent_key")][0]
    assert root["segments"][0][1:3] == [0, len(BODY.encode())]
    assert out["rendition"][0]["format"] == "plain_text"
    assert out["acquisition"][0]["media_type"] == "text/plain"


def test_index_txt_is_not_text():
    from compiler.frontends.landprov import adapter
    names, _ = adapter.reading_order({"index.txt": b"a.md\n", "a.md": b"1. x\n", "meta.json": b"{}"})
    assert names == ["a.md"]


def test_pdf_notread_document_is_source_id():
    from compiler.frontends.landprov import adapter
    pdf = b"%PDF-1.4\n\xff\xfe\x00binary"
    row = {"act_id": "a/2", "corpus_path": "a/2", "title": "t", "official_url": None, "stated": 1, "stated_pre": 0}
    out = adapter.build_act(UNIT, row, {"x.md": "1. Teksts.\n".encode(), "x.pdf": pdf})
    nr = out["notread"]
    assert len(nr) == 1 and nr[0]["document"] == adapter.sha(pdf)
    assert nr[0]["ext"]["acquisition"].startswith("acq:")
    assert {s["source_sha256"] for s in out["source"]} >= {nr[0]["document"]}
