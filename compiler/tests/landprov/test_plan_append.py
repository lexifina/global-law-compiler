"""plan(append=True): existing FILES rows stay byte for byte; new units start after the last shard."""
import gzip
import json
import os

import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from compiler.frontends.landprov import run


def _index(d, acts):
    os.makedirs(d)
    pq.write_table(pa.table({"act_id": [a for a, _ in acts], "corpus_path": [a for a, _ in acts],
                             "official_url": [None] * len(acts), "title": ["t " + a for a, _ in acts]}),
                   os.path.join(d, "acts.parquet"))
    pq.write_table(pa.table({"act_id": [a for a, _ in acts], "provisions": [k for _, k in acts]}),
                   os.path.join(d, "levels.parquet"))
    pf = [(a, "f%d.md" % i, ["art"]) for a, k in acts for i in range(k)]
    pq.write_table(pa.table({"act_id": [x[0] for x in pf], "file": [x[1] for x in pf],
                             "path": [x[2] for x in pf]}), os.path.join(d, "provisions.parquet"))


def _units(p, names, tmp):
    json.dump({"units": [{"unit": n, "index": str(tmp / n), "root": "/x"} for n in names]}, open(p, "w"))


def _rows(scope):
    with gzip.open(os.path.join(scope, "FILES.tsv.gz"), "rb") as f:
        return f.read()


def test_append_keeps_old_rows(tmp_path, monkeypatch):
    monkeypatch.setattr(run, "SHARD_FILES", 3)
    _index(tmp_path / "u1", [("a", 2), ("b", 2), ("c", 1)])
    _index(tmp_path / "u2", [("d", 1), ("e", 4)])
    scope = tmp_path / "scope"
    scope.mkdir()
    _units(tmp_path / "U1.json", ["u1"], tmp_path)
    n, last = run.plan(str(scope), str(tmp_path / "U1.json"))
    before = _rows(scope)
    assert n == 3 and sorted({l.split(b"\t")[0] for l in before.splitlines()}) == [b"0", b"1"]
    _units(tmp_path / "U2.json", ["u1", "u2"], tmp_path)
    n2, _ = run.plan(str(scope), str(tmp_path / "U2.json"), append=True)
    after = _rows(scope)
    assert n2 == 2 and after.startswith(before)
    new = [l.split(b"\t") for l in after[len(before):].splitlines()]
    assert [(x[0], x[1]) for x in new] == [(b"2", b"u2"), (b"3", b"u2")]
    assert json.load(open(scope / "UNITS.json"))["units"][1]["unit"] == "u2"
    # a second append with nothing new changes nothing
    run.plan(str(scope), str(tmp_path / "U2.json"), append=True)
    assert _rows(scope) == after


def test_append_refuses_dropped_unit(tmp_path):
    _index(tmp_path / "u1", [("a", 1)])
    _index(tmp_path / "u2", [("b", 1)])
    scope = tmp_path / "scope"
    scope.mkdir()
    _units(tmp_path / "U1.json", ["u1"], tmp_path)
    run.plan(str(scope), str(tmp_path / "U1.json"))
    _units(tmp_path / "U2.json", ["u2"], tmp_path)
    with pytest.raises(ValueError):
        run.plan(str(scope), str(tmp_path / "U2.json"), append=True)


def test_head_span_counted_outside_body(tmp_path):
    """An act read by spans: an unlabelled span:000 ahead of labelled spans is the head (title, adoption
    note), held as a preamble; plan counts it in stated_pre. An act whose only span is unlabelled keeps it
    as body."""
    d = tmp_path / "u1"
    os.makedirs(d)
    pq.write_table(pa.table({"act_id": ["a", "b"], "corpus_path": ["a.md", "b.md"], "official_url": [None, None],
                             "title": ["t", "t"]}), os.path.join(d, "acts.parquet"))
    pq.write_table(pa.table({"act_id": ["a", "b"], "provisions": [3, 1]}), os.path.join(d, "levels.parquet"))
    pq.write_table(pa.table({"act_id": ["a", "a", "a", "b"], "file": ["a.md"] * 3 + ["b.md"],
                             "path": [["span:000"], ["span:001"], ["span:002"], ["span:000"]],
                             "label_raw": [None, "第一条", "第二条", None]}), os.path.join(d, "provisions.parquet"))
    scope = tmp_path / "scope"
    scope.mkdir()
    _units(tmp_path / "U.json", ["u1"], tmp_path)
    run.plan(str(scope), str(tmp_path / "U.json"))
    rows = {l.split(b"\t")[2]: l.split(b"\t") for l in _rows(scope).splitlines()}
    assert rows[b"a"][4] == b"3" and rows[b"a"][8] == b"1"
    assert rows[b"b"][4] == b"1" and rows[b"b"][8] == b"0"


def test_annex_file_rows_counted_outside_body(tmp_path):
    """Index rows from an appendix file (path ['ann-a'], label None) are held as annex nodes, not
    provisions: plan counts them in stated_pre. Rows from section files stay body."""
    d = tmp_path / "u1"
    os.makedirs(d)
    pq.write_table(pa.table({"act_id": ["a", "b"], "corpus_path": ["a", "b"], "official_url": [None, None],
                             "title": ["t", "t"]}), os.path.join(d, "acts.parquet"))
    pq.write_table(pa.table({"act_id": ["a", "b"], "provisions": [3, 1]}), os.path.join(d, "levels.parquet"))
    pq.write_table(pa.table({"act_id": ["a", "a", "a", "b"],
                             "file": ["sec-1.md", "sec-2.md", "appendix-a.md", "appendix-subpart-b.md"],
                             "path": [["sec-1"], ["sec-2"], ["ann-a"], ["ann-subpart-b"]],
                             "label_raw": ["1", "2", None, None]}), os.path.join(d, "provisions.parquet"))
    scope = tmp_path / "scope"
    scope.mkdir()
    _units(tmp_path / "U.json", ["u1"], tmp_path)
    run.plan(str(scope), str(tmp_path / "U.json"))
    rows = {l.split(b"\t")[2]: l.split(b"\t") for l in _rows(scope).splitlines()}
    assert rows[b"a"][4] == b"3" and rows[b"a"][8] == b"1"
    assert rows[b"b"][4] == b"1" and rows[b"b"][8] == b"1"
