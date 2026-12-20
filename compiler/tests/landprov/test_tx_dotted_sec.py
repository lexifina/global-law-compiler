"""Texas code sections carry dotted numbers ("Sec. 1101.652."): the label keeps every part, so two files of
one code (sec-1101-652.md, sec-1101-653.md) get distinct addresses and the printed label in full."""
UNIT = {"unit": "s:test-tx", "part": "state", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}
A = "Sec. 1101.652. GROUNDS FOR SUSPENSION. (a) The commission may suspend a license.\n"
B = "Sec. 1101.653. ADDITIONAL GROUNDS. The commission may revoke a license.\n"


def test_dotted_label():
    from compiler.frontends.landprov import labels
    assert labels.line_label(A) == ("sec:1101.652", "Sec. 1101.652.")
    assert labels.line_label("Sec. 12. SHORT TITLE.") == ("sec:12", "Sec. 12.")
    assert labels.line_label("SEC. 3A. DEFINITIONS.")[0] == "sec:3-a"
    assert labels.line_label("Sec. 51.002A. NOTICE.")[0] == "sec:51.2-a"


def test_dotted_files_distinct():
    from compiler.frontends.landprov import adapter
    row = {"act_id": "code/occupations-code", "corpus_path": "code/occupations-code", "title": "t",
           "official_url": None, "stated": 2, "stated_pre": 0}
    out = adapter.build_act(UNIT, row, {"sec-1101-652.md": A.encode(), "sec-1101-653.md": B.encode()})
    prov = [n for n in out["node"] if n["kind"] == "provision"]
    assert sorted(n["label_raw"] for n in prov) == ["Sec. 1101.652.", "Sec. 1101.653."]
    # keys are minted later (mint.py) from each provision's candidate address: two distinct candidates
    cands = [n["ext"].get("provision_candidate") for n in prov]
    assert len(set(cands)) == 2 and all(cands)


def test_dotted_split_in_order():
    from compiler.frontends.landprov import adapter
    lines = (A + "\n" + B).split("\n")
    cuts = adapter.split_points(lines, ["sec:1101.652"], set())
    assert [c[1][0] for c in cuts] == ["sec:1101.653"]
    # a lower number later in the file does not open a section
    assert adapter.split_points((B + "\n" + A).split("\n"), ["sec:1101.653"], set()) == []
