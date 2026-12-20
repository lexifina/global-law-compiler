"""Provenance rows (FLAG-70137): each acquisition carries observed_on, the terms read and the rights held;
each rendition names its ordered components and recipe; the shard manifest pins the full commit and a
digest that reloads equal."""
import os, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import pytest
from compiler.ids import keys as K
from compiler.frontends.fmx import adapter, run
from glcv.bundle import Bundle
from compiler.tests.fmx.test_adapter import _build


def test_acquisition_observed_terms_rights():
    b, _ = _build()
    a = b.rows("acquisition")[0]
    assert a["observed_on"] == a["retrieved_at"]
    assert a["observed_on"]
    t = a["terms_ref"]
    assert t["address"].startswith("https://op.europa.eu/") and len(t["sha256"]) == 64 and t["read_on"]
    assert t["held_copy"].endswith("copyright.html")
    assert a["rights"] == dict(hold="yes", process_internally="yes", show_in_explorer="unknown",
                               release_outside="no")


def test_rendition_components_bind_key():
    b, _ = _build()
    r = b.rows("rendition")[0]
    assert r["recipe"] == adapter.RECIPE and r["components"] == [[r["text"], adapter.RECIPE]]
    comps = [tuple(c) for c in r["components"]]
    assert r["rendition_id"] == K.rendition_key(r["expression"], r["format"], comps)


def test_commit_full_from_env(monkeypatch):
    monkeypatch.setenv("GLC_COMMIT", "A" * 40)
    assert run.commit() == "a" * 40
    monkeypatch.setenv("GLC_COMMIT", "769a9e0")
    with pytest.raises(SystemExit):
        run.commit()


def test_commit_full_from_git(monkeypatch):
    monkeypatch.delenv("GLC_COMMIT", raising=False)
    c = run.commit()
    head = subprocess.run(["git", "-C", run.ROOT, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    assert c == (head if len(head) == 40 else None)


def test_commit_none_without_git(monkeypatch, tmp_path):
    monkeypatch.delenv("GLC_COMMIT", raising=False)
    monkeypatch.setattr(run, "ROOT", str(tmp_path))
    assert run.commit() is None


def test_digest_reloads_equal(tmp_path):
    b, _ = _build()
    d = b.digest()
    b.save(str(tmp_path / "s00"))
    assert Bundle.load(str(tmp_path / "s00")).digest() == d and len(d) == 64
