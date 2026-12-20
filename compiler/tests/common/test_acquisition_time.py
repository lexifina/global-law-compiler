import json

from compiler.frontends.common import acquisition_time as at

def test_utc_rejects_day_and_bad_time():
    assert at.utc("2026-12-14T16:02:59Z") == "2026-12-14T16:02:59Z"
    assert at.utc("2026-12-14T16:02:59.25Z")
    for v in ("2026-12-14", "2026-02-30T00:00:00Z", "2026-12-14T25:00:00Z", "2026-12-14T16:02:59", None, 5):
        assert at.utc(v) is None

def test_crawl_time_order(tmp_path):
    (tmp_path / "corpus.json").write_text(json.dumps(
        {"crawl": {"started": "2026-12-14T10:00:00Z", "updated": "2026-12-14T16:02:59Z"}}))
    assert at.crawl_time(tmp_path) == ("2026-12-14T16:02:59Z", "corpus.json crawl.updated")
    (tmp_path / "corpus.json").write_text(json.dumps({"crawl": {"checked_on": "2026-12-14"},
                                                       "read_utc": "2026-12-13T01:00:00Z"}))
    assert at.crawl_time(tmp_path) == ("2026-12-13T01:00:00Z", "corpus.json read_utc")

def test_day_only_and_missing(tmp_path):
    assert at.crawl_time(tmp_path) == (None, None)
    (tmp_path / "corpus.json").write_text(json.dumps({"checked_on": "2026-12-14"}))
    assert at.crawl_time(tmp_path) == (None, None)

def test_index_release(tmp_path):
    ix = tmp_path / "ix"
    ix.mkdir()
    (ix / "META.json").write_text(json.dumps({"built_at": "2026-12-15T14:17:11Z"}))
    assert at.index_release(str(ix)) == "index %s built_at 2026-12-15T14:17:11Z (META.json)" % ix
    assert at.index_release(str(ix), {"built_at": "2026-12-15T14:17:11Z", "corpus_commit": "ab" * 20}) is None
    assert at.index_release(str(ix), {"built_at": "2026-12-15"}) is None

def test_acquisition_gap_only_when_nothing(tmp_path):
    root = tmp_path / "c"
    root.mkdir()
    row = at.acquisition(str(root))
    assert row["retrieval_gap"] and not (row["commit"] or row["release"] or row["retrieved_at"])
    ix = tmp_path / "ix"
    ix.mkdir()
    (ix / "META.json").write_text(json.dumps({"built_at": "2026-12-15T14:17:11Z"}))
    row = at.acquisition(str(root), str(ix))
    assert row["release"] and row["retrieval_gap"] is None
    row = at.acquisition(str(root), str(ix), commit="cd" * 20)
    assert row["commit"] and row["release"] is None and row["retrieval_gap"] is None
