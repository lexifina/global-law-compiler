"""B1.1: eligibility decided before the draw, one harness commit, published cuts kept (FLAG-20179, FLAG-70113)."""
import hashlib, json, os
import pytest
from p6courts import b1, run


def test_harness_rejects_short_or_unknown_commit(tmp_path):
    assert b1.harness_mismatch(str(tmp_path), "c06f2ff")[0].startswith("GLCV_COMMIT is not a full commit")
    assert b1.harness_mismatch(str(tmp_path), "")[0].startswith("GLCV_COMMIT is not a full commit")
    assert "not in the repository" in b1.harness_mismatch(str(tmp_path), "0" * 40)[0]


def test_harness_reports_changed_extra_and_missing(tmp_path, monkeypatch):
    blobs = {"a.py": b"A\n", "b.py": b"B\n"}

    class P:
        def __init__(self, rc=0, out=b""):
            self.returncode, self.stdout = rc, out

    def fake_run(cmd, capture_output=True, text=False):
        if "cat-file" in cmd:
            return P(0)
        if "show" in cmd:
            return P(0, blobs[cmd[-1].rsplit("/", 1)[1]])
        raise AssertionError(cmd)
    monkeypatch.setattr(b1.subprocess, "run", fake_run)
    monkeypatch.setattr(b1, "git", lambda *a: "compiler/tests/glcv/a.py\ncompiler/tests/glcv/b.py")
    (tmp_path / "a.py").write_bytes(b"A\n")
    (tmp_path / "c.py").write_bytes(b"C\n")
    assert sorted(b1.harness_mismatch(str(tmp_path), "1" * 40)) == ["extra c.py", "missing b.py"]
    (tmp_path / "b.py").write_bytes(b"B changed\n")
    (tmp_path / "c.py").unlink()
    assert b1.harness_mismatch(str(tmp_path), "1" * 40) == ["differs b.py"]
    (tmp_path / "b.py").write_bytes(b"B\n")
    assert b1.harness_mismatch(str(tmp_path), "1" * 40) == []


def test_eligibility_reads_bytes_not_parser(tmp_path, monkeypatch):
    (tmp_path / "x.xml").write_bytes(b"<x/>")
    d = hashlib.sha256(b"<x/>").hexdigest()
    monkeypatch.setattr(run.adapter, "emit", lambda *a, **k: (_ for _ in ()).throw(AssertionError("parser ran")))
    monkeypatch.setattr(run, "record", lambda court, r: dict(r))
    monkeypatch.setattr(run, "nl_ledger", lambda: {d: ["ECLI:NL:HR:2020:1"]})
    monkeypatch.setattr(run, "nl_receipt", lambda rec, dig: rec.get("ok") and dig == d)
    assert b1.eligibility("nl-hr", str(tmp_path), {"path": "x.xml", "ok": True}) is None
    assert b1.eligibility("nl-hr", str(tmp_path), {"path": "x.xml"}) == "intake ledger names another identifier for these bytes"
    assert b1.eligibility("nl-hr", str(tmp_path), {"path": "gone.xml"}) == "file not held"
    assert b1.eligibility("de-bverwg", str(tmp_path), {"path": "x.xml"}) == b1.NO_EVIDENCE
    assert b1.eligibility("de-bverwg", str(tmp_path), {"path": "x.xml", "commit": "abc"}) is None
    monkeypatch.setattr(run, "nl_ledger", lambda: {})
    assert b1.eligibility("nl-hr", str(tmp_path), {"path": "x.xml"}) == "bytes not in the intake ledger"


def test_ineligible_rows_kept_in_order_with_reasons(tmp_path, monkeypatch):
    (tmp_path / "decisions.csv").write_text("decision_id\n")
    rows = [{"decision_id": i} for i in ("a", "b", "c", "d")]
    monkeypatch.setattr(b1, "COURTS", ("de-bverwg",))
    monkeypatch.setattr(run, "listing", lambda corpora, court: (str(tmp_path), rows))
    monkeypatch.setattr(b1, "eligibility", lambda c, hd, r: None if r["decision_id"] in "ac" else "file not held")
    inel = []
    items, src = b1.items_all(None, inel)
    assert [r["decision_id"] for _, _, r in items] == ["a", "c"]
    assert inel == [("de-bverwg/b", "file not held"), ("de-bverwg/d", "file not held")]
    assert src["de-bverwg"]["eligible"] == 2 and src["de-bverwg"]["ineligible"] == {"file not held": 2}


def test_draw_is_seeded_and_never_substitutes():
    items = list(range(5000))
    assert b1.draw(items) == b1.draw(items) == sorted(b1.random.Random(b1.SEED).sample(range(5000), 2000))


def test_publish_is_atomic_and_keeps_previous_cut(tmp_path):
    b1.publish(str(tmp_path), "s00", "d0")
    assert json.load(open(tmp_path / "CURRENT.json"))["shards"] == {"s00": "d0"}
    assert not (tmp_path / "PREVIOUS.json").exists()
    b1.publish(str(tmp_path), "s01", "d1")
    assert json.load(open(tmp_path / "CURRENT.json"))["shards"] == {"s00": "d0", "s01": "d1"}
    assert json.load(open(tmp_path / "PREVIOUS.json"))["shards"] == {"s00": "d0"}
    assert not [f for f in os.listdir(tmp_path) if f.endswith(".new")]


def test_shard_digest_ignores_manifest(tmp_path):
    (tmp_path / "tables").mkdir()
    (tmp_path / "tables" / "t.jsonl").write_text("{}\n")
    a = b1.shard_digest(str(tmp_path))
    (tmp_path / "manifest.json").write_text("{}")
    assert b1.shard_digest(str(tmp_path)) == a
    (tmp_path / "tables" / "t.jsonl").write_text("{}\n{}\n")
    assert b1.shard_digest(str(tmp_path)) != a
