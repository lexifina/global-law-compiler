"""C08: an indexed act whose corpus folder exists but holds no files is a coverage gap with an explanation,
never a silent empty tree."""
import json
import os

from compiler.frontends.landprov import run


def test_empty_folder_is_explained(tmp_path, monkeypatch):
    root = tmp_path / "corpus"
    (root / "acts" / "s" / "1997").mkdir(parents=True)
    scope = tmp_path / "scope"
    scope.mkdir()
    unit = {"unit": "l:test-de", "part": "local", "root": str(root), "index": str(tmp_path / "ix"),
            "licence": "test", "corpus_repo": "test"}
    monkeypatch.setattr(run, "units_meta", lambda sc: {"l:test-de": unit})
    monkeypatch.setattr(run, "tax_profiles", lambda: {})
    monkeypatch.setattr(run, "STAGE", None)
    row = {"unit": "l:test-de", "act_id": "acts/s/1997", "corpus_path": "acts/s/1997", "stated": 6,
           "stated_pre": 1, "title": "t", "official_url": None}
    monkeypatch.setattr(run, "rows_of", lambda sc, sh: [row])
    seen = {}
    monkeypatch.setattr(run.adapter, "build_act", lambda *a, **k: seen.setdefault("called", True))
    run.build_shard(str(scope), 7, "test-run")
    assert "called" not in seen
    p = scope / "s07" / "stats.jsonl"
    st = [json.loads(x) for x in open(p)]
    assert st[0]["route"] == "gap" and "holds no files" in st[0]["errors"][0]


def test_empty_folder_constant():
    assert run.EMPTY_FOLDER.startswith("coverage gap")


def test_manifest_carries_branch_and_commit_from_pins(tmp_path, monkeypatch):
    """The baseline compares each store manifest's top-level commit with the bundle commit."""
    root = tmp_path / "corpus"
    (root / "acts" / "s" / "1997").mkdir(parents=True)
    scope = tmp_path / "scope"
    scope.mkdir()
    unit = {"unit": "l:test-de", "part": "local", "root": str(root), "index": str(tmp_path / "ix"),
            "licence": "test", "corpus_repo": "test"}
    monkeypatch.setattr(run, "units_meta", lambda sc: {"l:test-de": unit})
    monkeypatch.setattr(run, "tax_profiles", lambda: {})
    monkeypatch.setattr(run, "STAGE", None)
    row = {"unit": "l:test-de", "act_id": "acts/s/1997", "corpus_path": "acts/s/1997", "stated": 6,
           "stated_pre": 1, "title": "t", "official_url": None}
    monkeypatch.setattr(run, "rows_of", lambda sc, sh: [row])
    run.build_shard(str(scope), 3, "test-run", pins={"branch": "b-x", "commit": "c" * 40})
    m = json.load(open(scope / "s03" / "manifest.json"))
    assert m["commit"] == "c" * 40 and m["branch"] == "b-x" and m["pins"]["commit"] == "c" * 40
