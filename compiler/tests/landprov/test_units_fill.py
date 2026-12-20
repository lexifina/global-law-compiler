"""A UNITS.json entry kept from an earlier plan (plan --keep) that lacks the release field gets it from
the same index META (built_at only gives a release); values it carries stay; a missing index gives
release None with a reason, never a guessed value."""
import json

import pyarrow as pa
import pyarrow.parquet as pq

from compiler.frontends.landprov import units


def _unit(tmp, name, meta):
    ix = tmp / "local/index" / name
    ix.mkdir(parents=True)
    (ix / "META.json").write_text(json.dumps(meta))
    pq.write_table(pa.table({"official_url": ["https://a"]}), ix / "acts.parquet")
    pq.write_table(pa.table({"file": ["a/1.md"]}), ix / "provisions.parquet")
    root = tmp / "local/corpora" / (name + "-law")
    root.mkdir(parents=True)
    return str(root), str(ix)


def test_kept_entry_gets_release(tmp_path):
    root, ix = _unit(tmp_path, "lv-x", {"corpus_commit": None, "built_at": "2026-12-14T01:47:03Z"})
    old = {"unit": "l:lv-x", "root": root, "index": ix, "licence": "kept", "acts": 99}
    doc, _ = units.build([], "j", base=str(tmp_path), keep=[old])
    e = doc["units"][0]
    assert e["release"] == "index %s built_at 2026-12-14T01:47:03Z (META.json)" % ix
    assert e["licence"] == "kept" and e["acts"] == 99
    assert "release" not in old


def test_kept_entry_with_commit_gets_none(tmp_path):
    root, _ = _unit(tmp_path, "lv-y", {"corpus_commit": "abc", "built_at": "2026-12-14T01:47:03Z"})
    doc, _ = units.build([], "j", base=str(tmp_path), keep=[{"unit": "l:lv-y", "root": root}])
    assert doc["units"][0]["release"] is None


def test_kept_entry_index_missing(tmp_path):
    e = units.fill({"unit": "l:gone", "root": str(tmp_path / "nope")}, base=str(tmp_path))
    assert e["release"] is None and e["release_reason"].startswith("index not readable")


def test_complete_entry_untouched():
    e = {k: "v" for k in units.FILLED}
    assert units.fill(e) is e
