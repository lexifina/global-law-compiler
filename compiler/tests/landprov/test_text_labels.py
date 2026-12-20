"""FLAG-60124: a provision whose address gives no label reads it from its own first line
('SECTION 1.', 'Section 2.', 'SEC. 3.', 'Sec. 4.') and records label_source=text. Coach 50184: every stats
row that is not a passing tree carries a reason."""
from compiler.frontends.landprov import adapter, labels, run

UNIT = {"unit": "2:test-us", "part": "nat2", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}


def test_text_label_forms():
    assert labels.text_label("SECTION 1. FINDING.") == ("sec:1", "SECTION 1.")
    assert labels.text_label("Section 12. Short title.") == ("sec:12", "Section 12.")
    assert labels.text_label("SEC. 3. PAYMENT.") == ("sec:3", "SEC. 3.")
    assert labels.text_label("Sec. 4A. Definitions.") == ("sec:4-a", "Sec. 4A.")   # 4A is its own section, not Sec. 4
    assert labels.text_label("Sectional heading 5.") is None
    assert labels.text_label("The Congress finds.") is None


def test_line_label_unchanged_for_section_word():
    # the split of an act into provisions does not change: line_label still does not read 'SECTION n.'
    assert labels.line_label("SECTION 1. FINDING.") is None


def test_whole_text_provision_reads_its_label():
    files = {"index.txt": b"text.md\n", "text.md": b"SECTION 1. SHORT TITLE. This Act may be cited as X.\n"}
    row = {"act_id": "a", "corpus_path": "a", "title": "t", "official_url": None, "stated": 1, "stated_pre": 0}
    out = adapter.build_act(UNIT, row, files)
    p = [n for n in out["node"] if n["kind"] == "provision"]
    assert len(p) == 1 and p[0].get("label_raw") == "SECTION 1." and p[0]["label_source"] == "text"


def test_reasons():
    assert run.held_reason({"reason": "repeated_occurrence_same_bytes"}) == "held_repeated_occurrence_same_bytes"
    assert run.emit_reason({"route": "emit", "sha_ok": True, "replay": "pass", "validator": "pass"}) is None
    r = run.emit_reason({"route": "emit", "sha_ok": True, "replay": "pass", "validator": "fail",
                         "failed_checks": ["C03_sibling_overlap"]})
    assert r == "failed_validator:C03_sibling_overlap"
    assert run.emit_reason({"route": "emit", "sha_ok": None, "replay": "unknown", "validator": "pass"}) \
        == "failed_sha_ok+replay"
    assert run.emit_reason({"route": "empty"}) == "empty_no_text"


def test_section_files_both_labelled():
    files = {"index.txt": b"pre.md\nsec-1.md\nsec-2.md\n", "pre.md": b"An Act for the relief of X.\n",
             "sec-1.md": b"SECTION 1. FINDING. (a) The Congress finds.\n",
             "sec-2.md": b"SEC. 2. PAYMENT. (a) Not later than 30 days.\n"}
    row = {"act_id": "b", "corpus_path": "b", "title": "t", "official_url": None, "stated": 3, "stated_pre": 1}
    p = [n for n in adapter.build_act(UNIT, row, files)["node"] if n["kind"] == "provision"]
    assert [n.get("label_raw") for n in p] == ["SECTION 1.", "SEC. 2."]
    assert all(n["label_source"] == "text" for n in p)


def test_caption_about_another_section_is_not_a_label():
    """FLAG-60124, the other side: a first line that names a section without printing the provision's
    own number ('SECTION 8 RENT ADJUSTMENTS' is a caption about section 8 of another act) stays unlabelled.
    Forms measured on the second generation of us-sal-split (68 + 7 lines of this kind)."""
    for line in ("## SECTION 8 RENT ADJUSTMENTS",
                 "## SECTION 401(H) ACCOUNTS",
                 "## SECTION 1010 OF THE CONTROLLED SUBSTANCES IMPORT AND EXPORT ACT.",
                 "Sec. 2 of act of 29th April 1802, ch. 31, repealed.",
                 "## SEC FUNCTIONS.",
                 "## SECTION REDESIGNATION.",
                 "## DETERMINATION OF BUDGETARY EFFECTS."):
        assert labels.text_label(line) is None, line


def test_caption_about_another_section_gives_no_label_on_the_provision():
    files = {"index.txt": b"pre.md\nheading-00001.md\n", "pre.md": b"## An Act\n\nTo amend X.\n",
             "heading-00001.md": b"## SECTION 8 RENT ADJUSTMENTS\n\nThe Secretary shall adjust rents.\n"}
    row = {"act_id": "c", "corpus_path": "c", "title": "t", "official_url": None, "stated": 2, "stated_pre": 1}
    out = adapter.build_act(UNIT, row, files)
    p = [n for n in out["node"] if n["kind"] == "provision"]
    assert p and all(n.get("label_raw") is None for n in p)
    assert all(n.get("label_source") != "text" for n in p)
