"""A folder act holding only record.json and text.txt (tr local council decisions): text.txt is read as the
whole text; beside other text files a .txt file is read as act text as well."""
UNIT = {"unit": "l:test-tr", "part": "local", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}
TEXT = "T.C.\nBELEDİYE MECLİSİ\nMECLİS KARARI\nKarar No : 197\nMeclisçe oybirliği ile kabul edildi.\n".encode()


def test_reading_order_text_txt_only():
    from compiler.frontends.landprov import adapter
    assert adapter.reading_order({"record.json": b"{}", "text.txt": TEXT}) == (["text.txt"], "label_ordering")
    names, _ = adapter.reading_order({"record.json": b"{}", "text.txt": TEXT, "a1.md": b"x"})
    assert names == ["a1.md", "text.txt"]   # beside other text files a .txt file is act text too (2:pk body.txt)
    assert adapter.reading_order({"record.json": b"{}", "index.txt": b""})[0] == []
    # the fetched source page beside text.txt is not read as the text
    assert adapter.reading_order({"record.json": b"{}", "text.txt": TEXT, "source.html": b"<html/>"})[0] == ["text.txt"]


def test_text_txt_only_act_is_read_whole():
    from compiler.frontends.landprov import adapter
    row = {"act_id": "local/x/2024/197", "corpus_path": "local/x/2024/197", "title": "t",
           "official_url": "https://example.invalid/a.pdf", "stated": 1, "stated_pre": 0}
    out = adapter.build_act(UNIT, row, {"record.json": b"{}", "text.txt": TEXT})
    acq = out["acquisition"]
    assert len(acq) == 1 and acq[0]["path"] == "local/x/2024/197/text.txt"
    assert len([r for r in out["node"] if r.get("kind") == "provision"]) == 1
