"""Inside a section file, a line that opens with a bare number (a year in a definition, an account code, a
table row) opens a further provision only as the very next number; a designated heading still splits."""
UNIT = {"unit": "s:test-au", "part": "sub", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}


def _prov(files, stated):
    from compiler.frontends.landprov import adapter
    row = {"act_id": "acts/test/2", "corpus_path": "acts/test/2", "title": "t",
           "official_url": "https://example.invalid/a", "stated": stated, "stated_pre": 0, "single_file": False}
    return [n for n in adapter.build_act(UNIT, row, files)["node"] if n["kind"] == "provision"]


def test_year_lines_in_definitions_do_not_split():
    files = {"index.txt": b"sec-001.md\nsec-002.md\n",
             "sec-001.md": b"1 Short title\nThis Act is the Test Act 1923.\n",
             "sec-002.md": ("2 Definitions\nIn this Act\u2014\n1923 Act tenure means a lease under this Act.\n"
                            "2004 Act means the Other Act 2004.\n4110 Reserves\n").encode()}
    assert len(_prov(files, 2)) == 2


def test_next_bare_number_still_splits():
    files = {"index.txt": b"sec-001.md\n",
             "sec-001.md": b"1 Short title\nThis Act is the Test Act.\n2 Commencement\nThis Act commences on assent.\n"}
    assert len(_prov(files, 2)) == 2
