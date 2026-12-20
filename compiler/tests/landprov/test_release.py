"""A landing folder with no repository commit is bound to the index build that read it (META.json
built_at) as its release; a unit with a commit gets none; the acquisition row carries the release and
no invented retrieval time."""
import json

import pyarrow as pa
import pyarrow.parquet as pq

from compiler.frontends.landprov import run, units


def _unit(tmp, name, meta):
    ix = tmp / "local/index" / name
    ix.mkdir(parents=True)
    (ix / "META.json").write_text(json.dumps(meta))
    pq.write_table(pa.table({"official_url": ["https://a"]}), ix / "acts.parquet")
    pq.write_table(pa.table({"file": ["a/1.md"]}), ix / "provisions.parquet")
    root = tmp / "local/corpora" / (name + "-law")
    root.mkdir(parents=True)
    (root / "corpus.json").write_text(json.dumps({"source": "read from https://example.invalid"}))
    return str(root), str(ix)


def test_release_from_index_build(tmp_path):
    root, ix = _unit(tmp_path, "xx-r", {"corpus_commit": None, "built_at": "2026-12-14T01:47:03Z"})
    e = units.entry("l:xx-r", root, base=str(tmp_path))
    assert e["release"] == "index %s built_at 2026-12-14T01:47:03Z (META.json)" % ix
    r = run.unit_rec(e)
    assert r["release"] == e["release"] and r["commit"] is None


def test_no_release_with_commit_or_without_instant(tmp_path):
    root, _ = _unit(tmp_path, "xx-c", {"corpus_commit": "abc123", "built_at": "2026-12-14T01:47:03Z"})
    e = units.entry("l:xx-c", root, base=str(tmp_path))
    assert e["release"] is None and run.unit_rec(e)["release"] is None
    root, _ = _unit(tmp_path, "xx-d", {"corpus_commit": None, "built_at": "2026-12-14"})
    assert units.entry("l:xx-d", root, base=str(tmp_path))["release"] is None


def test_frozen_entry_without_release_unchanged():
    e = {"unit": "l:old", "licence": "x", "upstream_repo_head": None}
    assert run.unit_rec(e)["release"] is None
