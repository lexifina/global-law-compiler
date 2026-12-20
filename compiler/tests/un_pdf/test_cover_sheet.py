"""FLAG-10195: the depositary's document information sheet on page 1 is a publisher note of its own,
never an operative paragraph and never merged with the instrument text that follows it."""

EN = "The parties shall apply this agreement from the first day of the year and the other party.\n"
SHEET = ("DOCUMENT INFORMATION\n\nFILE NAME : Ch_III_10\n\n  VOLUME : VOL-1\n\n"
         "  CHAPTER : Chapter III. Privileges and Immunities\n\n    TITLE : 10. Optional Protocol\n")
SHEET_NO_COLON = "DOCUMENT INFORMATION\nFILE NME    Ch_XII_l\n  VOLUME    VDLM-BM-72\n  CHAPTER   Chapter XII.\n"


def _ex(pages):
    from compiler.frontends.un_pdf import extract
    return extract.split(("\f".join(pages) + "\f").encode())


def _plan(pages):
    from compiler.frontends.un_pdf import adapter
    ex = _ex(pages)
    return ex, adapter.plan(ex["text"], ex["page_map"])


def test_detects_sheet_with_and_without_colons():
    from compiler.frontends.un_pdf import adapter
    for sh in (SHEET, SHEET_NO_COLON):
        ex = _ex([sh, "Article 1\n" + EN])
        assert adapter.cover_sheet(ex["text"], ex["page_map"])


def test_not_a_sheet():
    from compiler.frontends.un_pdf import adapter
    for p1 in ("Article 1\n" + EN, "DOCUMENT INFORMATION\n" + EN, EN + "DOCUMENT INFORMATION\nFILE NAME : x\n"):
        ex = _ex([p1, "Article 2\n" + EN])
        assert not adapter.cover_sheet(ex["text"], ex["page_map"])


def test_sheet_is_own_note_before_articles():
    ex, parts = _plan([SHEET, "PREAMBLE\n" + EN + EN, "Article 1\n" + EN + "Article 2\n" + EN])
    k, s, e, info, r = parts[0]
    assert (k, s, e, info, r) == ("note", 0, ex["page_map"][0][2], "publisher_sheet", 0)
    assert [p[0] for p in parts[1:]] == ["note", "provision", "provision"]
    assert parts[0][1] == 0 and parts[-1][2] == len(ex["text"])
    assert all(a[2] == b[1] for a, b in zip(parts, parts[1:]))


def test_sheet_alone_on_page_then_article_text():
    ex, parts = _plan([SHEET, "Article 1\n" + EN + "Article 2\n" + EN])
    assert parts[0][0] == "note" and parts[0][3] == "publisher_sheet"
    assert [p[0] for p in parts[1:]] == ["provision", "provision"]


def test_without_sheet_plan_unchanged():
    ex, parts = _plan(["PREAMBLE\n" + EN, "Article 1\n" + EN + "Article 2\n" + EN])
    assert [p[0] for p in parts] == ["note", "provision", "provision"]
    assert all(p[3] != "publisher_sheet" for p in parts)


class _Keys:
    def node_key(self, tid, path):
        return "n:" + tid + ":" + ".".join(map(str, path))

    def tree_id(self, *a):
        return "t:x"


def _emit(pages):
    from compiler.frontends.un_pdf import adapter
    ex = _ex(pages)
    ex.update(blank=ex["blank"])
    out = {"_blobs": {}}
    rec = {"id": "unts-test-1", "path": "unts-test-1.pdf", "identifiers": {},
           "document_source": {"url": "https://example.invalid/x.pdf", "retrieved_date_utc": "2026-12-14"}}
    tid, stat = adapter.emit(out, rec, b"%PDF", _Keys(), "run:x", ex=ex)
    return out["node"], stat


def test_shallow_tree_sheet_is_note_not_paragraph():
    nodes, stat = _emit([SHEET, EN + EN, EN + EN])
    assert stat.get("shallow")
    first = nodes[1]
    assert first["kind"] == "note" and first["ext"].get("publisher_sheet") is True
    assert "label_source" not in first
    assert all(n["kind"] == "paragraph" for n in nodes[2:])


def test_article_tree_sheet_note_flag():
    nodes, stat = _emit([SHEET, "Article 1\n" + EN + "Article 2\n" + EN])
    notes = [n for n in nodes if n["kind"] == "note"]
    assert notes and notes[0]["ext"].get("publisher_sheet") is True and notes[0]["ord"] == 1
    assert stat["provisions"] == 2
