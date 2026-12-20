"""A folder holding one text file named text-<hex>.md (de local units: the file is the whole Satzung, index
paths pre, par:1, par:2 in that one file) is read as the whole act and split by the engine's splitter;
other stems keep their roles."""
UNIT = {"unit": "l:test-de", "part": "local", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}
TEXT = ("---\ntitle: \"Satzung\"\nnumber: \"text-8877be9310\"\n---\n\nSatzung über die Form\n"
        "Aufgrund des § 4 der Gemeindeordnung hat der Gemeinderat folgende Satzung beschlossen:\n\n\n"
        "## §1\n\nDie öffentlichen Bekanntmachungen erfolgen im Mitteilungsblatt.\n\n\n"
        "## §2\n\nVorstehende Satzung tritt am Tage nach ihrer Bekanntmachung in Kraft.\n").encode()


def test_roles():
    from compiler.frontends.landprov import adapter
    assert adapter.file_role("text-8877be9310.md") == "whole"
    assert adapter.file_role("text.md") == "whole"
    assert adapter.file_role("text-intro.md") == "provision"
    assert adapter.file_role("8877be9310.md") == "provision"
    assert adapter.file_role("scjn-12.md") == "provision"


def test_text_hash_file_is_whole_act():
    from compiler.frontends.landprov import adapter
    row = {"act_id": "acts/satzung/1961", "corpus_path": "acts/satzung/1961", "title": "t",
           "official_url": "https://example.invalid/a", "stated": 3, "stated_pre": 1, "single_file": False}
    out = adapter.build_act(UNIT, row, {"text-8877be9310.md": TEXT})
    kinds = [r.get("kind") for r in out["node"]]
    assert kinds.count("provision") == 2, kinds
    assert "preamble" in kinds
