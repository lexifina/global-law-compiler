"""A PDF is never read as text, even when its bytes happen to decode as UTF-8 (an ASCII-only PDF: header,
objects, %%EOF). It is recognised by its name (.pdf) or its signature (%PDF-) before any text decoding and
kept as a source with a not-read row whose document is the source's sha256 (FLAG-10199)."""
UNIT = {"unit": "2:test-in", "part": "2", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}
ASCII_PDF = b"%PDF-1.4\n1 0 obj\n<< /Type /Catalog >>\nendobj\ntrailer\n<< /Root 1 0 R >>\n%%EOF\n"
ROW = {"act_id": "sources", "corpus_path": "sources", "title": "t", "official_url": None, "stated": 1, "stated_pre": 0}


def test_ascii_pdf_alone_is_not_read():
    from compiler.frontends.landprov import adapter
    out = adapter.build_act(UNIT, ROW, {"262080.pdf": ASCII_PDF})
    assert not out.get("text"), "no text row for a PDF"
    assert not [n for n in out.get("node", []) if n["kind"] == "provision"]
    nr = out["notread"]
    assert len(nr) == 1 and nr[0]["document"] == adapter.sha(ASCII_PDF)
    assert nr[0]["reason"] in {"layout_unrecognised", "no_text_layer"}
    assert {s["source_sha256"] for s in out["source"]} == {adapter.sha(ASCII_PDF)}
    assert out["acquisition"][0]["media_type"] == "application/pdf"


def test_pdf_signature_under_other_name_is_not_read():
    from compiler.frontends.landprov import adapter
    out = adapter.build_act(UNIT, ROW, {"x.md": "1. Text.\n".encode(), "y.bin.md": ASCII_PDF})
    assert len(out["notread"]) == 1 and out["notread"][0]["document"] == adapter.sha(ASCII_PDF)
    assert {t["source_sha256"] for t in out["text"]} == {adapter.sha("1. Text.\n".encode())}


def test_text_beside_pdf_still_read():
    from compiler.frontends.landprov import adapter
    out = adapter.build_act(UNIT, ROW, {"a.md": "1. Short title.\n\n2. Definitions.\n".encode(), "a.pdf": ASCII_PDF})
    assert out.get("tree") and len(out["text"]) == 1
    assert [n["document"] for n in out["notread"]] == [adapter.sha(ASCII_PDF)]
