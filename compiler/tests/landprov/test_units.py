"""units.py: manifest entries from a small fixture index and corpus; sealed roots skipped; --keep
carries planned entries unchanged."""
import json
import os

import pyarrow as pa
import pyarrow.parquet as pq

from compiler.frontends.landprov import units


def _unit(tmp, name, root_name, licence=True, sealed=False):
    ix = tmp / "local/index" / name
    ix.mkdir(parents=True)
    (ix / "META.json").write_text(json.dumps({"corpus_repo": root_name, "corpus_commit": None,
                                              "built_at": "2026-12-15T02:00:00Z",
                                              "config": {"history": "dated"}}))
    pq.write_table(pa.table({"official_url": ["https://a", None]}), ix / "acts.parquet")
    pq.write_table(pa.table({"file": ["a/1.md", "a/1.md", "b/1.md"]}), ix / "provisions.parquet")
    root = tmp / "local/corpora" / root_name
    root.mkdir(parents=True)
    (root / "corpus.json").write_text(json.dumps({"source": "https://example.invalid/x"}))
    if licence:
        (root / "LICENSE").write_text("terms")
    if sealed:
        (root / "SEALED.md").write_text("sealed")
    return str(root)


def test_entry_counts_and_provenance(tmp_path):
    root = _unit(tmp_path, "xx-a", "xx-a-law")
    e = units.entry("l:xx-a", root, base=str(tmp_path))
    assert (e["acts"], e["provision_rows"], e["files"], e["acts_without_url"]) == (2, 3, 2, 1)
    assert e["licence"] == "see %s/LICENSE" % root and e["retrieved_from"] == "https://example.invalid/x"
    assert e["config"]["root"] == root and e["history"] == "dated" and e["part"] == "local"


def test_no_licence_is_recorded_as_none(tmp_path):
    root = _unit(tmp_path, "xx-b", "xx-b-law", licence=False)
    e = units.entry("l:xx-b", root, base=str(tmp_path))
    assert e["licence"] == "not recorded by the corpus; retrieved from https://example.invalid/x"


def test_sealed_skipped_and_keep_carried(tmp_path):
    r1 = _unit(tmp_path, "xx-a", "xx-a-law")
    r2 = _unit(tmp_path, "xx-s", "xx-s-law", sealed=True)
    kept = [{"unit": "2:old", "root": "/x"}]
    doc, skipped = units.build([{"u": "l:xx-a", "root": r1}, {"u": "l:xx-s", "root": r2},
                                {"u": "2:old", "root": "/x"}], "j", base=str(tmp_path), keep=kept)
    assert skipped == ["l:xx-s"]
    assert [e["unit"] for e in doc["units"]] == ["2:old", "l:xx-a"]
    # carried with every value it had; a missing release is added (None with a reason here: no index)
    assert {k: doc["units"][0][k] for k in kept[0]} == kept[0] and doc["units"][0]["release"] is None
    assert units.is_sealed("/data/lint/jud/corpora/coe-ecthr")


def test_retrieval_time_from_crawl_and_manifest(tmp_path):
    root = _unit(tmp_path, "xx-t", "xx-t-law")
    cj = {"source": "https://example.invalid/x",
          "crawl": {"started": "2026-12-14T14:57:48Z", "updated": "2026-12-14T16:15:15Z"}}
    with open(os.path.join(root, "corpus.json"), "w") as f:
        json.dump(cj, f)
    with open(os.path.join(root, "manifest.jsonl"), "w") as f:
        f.write(json.dumps({"path": "a/1.md", "source_retrieved": "2026-12-14T15:00:00Z"}) + "\n")
        f.write(json.dumps({"path": "b/1.md", "source_retrieved": "2026-12-14"}) + "\n")   # a day: not a time
    e = units.entry("l:xx-t", root, base=str(tmp_path))
    assert e["retrieved_at"] == "2026-12-14T16:15:15Z" and e["retrieved_at_basis"] == "corpus.json crawl.updated"
    assert e["file_times"]["files"] == 1 and e["file_times"]["key"] == "source_retrieved"
    times, h, _ = units.file_times(root)
    assert times == {"a/1.md": "2026-12-14T15:00:00Z"} and h == e["file_times"]["sha256"]


def test_no_time_is_never_invented(tmp_path):
    root = _unit(tmp_path, "xx-n", "xx-n-law")
    with open(os.path.join(root, "corpus.json"), "w") as f:
        json.dump({"source": "s", "checked_on": "2026-12-15", "crawl": {"started": "2026-12-15 10:00",
                                                                        "updated": "2026-02-30T00:00:00Z"}}, f)
    e = units.entry("l:xx-n", root, base=str(tmp_path))
    assert e["retrieved_at"] is None and e["file_times"] is None
    assert units.utc("2026-12-15") is None and units.utc("2026-12-15T24:00:00Z") is None


def test_acquisition_takes_file_time_then_unit_time():
    from compiler.frontends.landprov import adapter
    u = {"unit": "l:xx", "licence": "l", "retrieved_from": "https://x", "retrieved_at": "2026-12-14T16:15:15Z",
         "file_times": {"a/1.md": "2026-12-14T15:00:00Z"}}
    out = {}
    adapter._acq(out, u, "a/1.md", b"x")
    adapter._acq(out, u, "a/2.md", b"y")
    a1, a2 = out["acquisition"]
    assert a1["retrieved_at"] == "2026-12-14T15:00:00Z" and a2["retrieved_at"] == "2026-12-14T16:15:15Z"
    out = {}
    adapter._acq(out, dict(u, commit="abc"), "a/1.md", b"x")
    assert "retrieved_at" not in out["acquisition"][0]     # a commit names the bytes; no time added
    out = {}
    adapter._acq(out, {"unit": "l:xx", "retrieved_from": "https://x"}, "a/1.md", b"x")
    assert "retrieved_at" not in out["acquisition"][0]     # none recorded: left absent (C01 stays red)


def test_read_utc_and_instant_checked_on(tmp_path):
    root = _unit(tmp_path, "xx-r", "xx-r-law")
    with open(os.path.join(root, "corpus.json"), "w") as f:
        json.dump({"source": "s", "read_utc": "2026-12-15T12:16:06Z", "checked_on": "2026-12-15T13:00:00Z"}, f)
    e = units.entry("l:xx-r", root, base=str(tmp_path))
    assert (e["retrieved_at"], e["retrieved_at_basis"]) == ("2026-12-15T12:16:06Z", "corpus.json read_utc")
    with open(os.path.join(root, "corpus.json"), "w") as f:
        json.dump({"source": "s", "crawl": {"checked_on": "2026-12-15T17:22:08Z"}}, f)
    assert units.crawl_time(root) == ("2026-12-15T17:22:08Z", "corpus.json crawl.checked_on")
