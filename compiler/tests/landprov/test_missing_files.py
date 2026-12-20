"""C08: index rows in files the corpus folder no longer holds are a coverage gap (explained) only when they
account for the whole shortfall; any other shortfall stays strict."""
import os

import pyarrow as pa
import pyarrow.parquet as pq

from compiler.frontends.landprov import adapter, run

UNIT = {"unit": "2:test-cl", "part": "national", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}


def _ix(d, names):
    os.makedirs(d, exist_ok=True)
    pq.write_table(pa.table({"act_id": ["acts/r/2026"] * len(names),
                             "file": ["acts/r/2026/" + n for n in names],
                             "path": [["art:%d" % i] for i in range(len(names))]}),
                   os.path.join(d, "provisions.parquet"))
    run._IXF.clear()


def _one(held, stated):
    files = {n: ("Resolución %s\\n\\nSe resuelve aprobar.\\n" % n).encode() for n in held}
    row = {"act_id": "acts/r/2026", "corpus_path": "acts/r/2026", "title": "t",
           "official_url": None, "stated": stated, "stated_pre": 0, "single_file": False}
    return adapter.build_act(UNIT, row, files), row, files


def test_missing_files_explain_the_gap(tmp_path):
    ix = str(tmp_path / "ix")
    _ix(ix, ["e1-2026.md", "e2-2026.md", "e3-2026.md"])
    one, row, files = _one(["e1-2026.md", "e3-2026.md"], 3)
    assert one["_stats"]["provisions"] == 2
    run._explain_missing(one, row, files, ix)
    ia = one["index_act"][0]
    assert ia["explanation"].startswith("coverage gap") and "e2-2026.md" in ia["explanation"]


def test_other_shortfall_stays_strict(tmp_path):
    ix = str(tmp_path / "ix")
    _ix(ix, ["e1-2026.md", "e2-2026.md", "e3-2026.md"])
    one, row, files = _one(["e1-2026.md", "e3-2026.md"], 4)     # one row more than the missing file holds
    run._explain_missing(one, row, files, ix)
    assert not one["index_act"][0].get("explanation")
    one, row, files = _one(["e1-2026.md", "e2-2026.md", "e3-2026.md"], 3)
    run._explain_missing(one, row, files, ix)
    assert not one["index_act"][0].get("explanation")
