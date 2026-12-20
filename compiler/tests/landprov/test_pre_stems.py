"""long-title.md (au-qld, au-nsw) and encabezado.md (ar-b) carry the index path ['pre']: plan counts them in
stated_pre, so the adapter holds them as preamble nodes, never as provisions."""
UNIT = {"unit": "s:test-au", "part": "sub", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}


def _build(pre_name):
    from compiler.frontends.landprov import adapter
    files = {"index.txt": f"{pre_name}\ns-1.md\ns-2.md\n".encode(),
             pre_name: b"An Act to make provision for testing.\n",
             "s-1.md": b"# 1 Short title\n\nThis Act is the Test Act.\n",
             "s-2.md": b"# 2 Commencement\n\nThis Act commences on assent.\n"}
    row = {"act_id": "acts/test/1", "corpus_path": "acts/test/1", "title": "t",
           "official_url": "https://example.invalid/a", "stated": 3, "stated_pre": 1, "single_file": False}
    return adapter.build_act(UNIT, row, files)


def test_long_title_and_encabezado_are_preamble():
    from compiler.frontends.landprov import adapter
    for name in ("long-title.md", "encabezado.md"):
        assert adapter.file_role(name) == "preamble"
        out = _build(name)
        kinds = [r.get("kind") for r in out["node"]]
        assert kinds.count("provision") == 2, (name, kinds)
        assert "preamble" in kinds
    assert adapter.file_role("s-1.md") == "provision"
