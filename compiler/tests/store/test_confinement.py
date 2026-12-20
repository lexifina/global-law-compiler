"""Every write stays inside the store root. Nothing else on the machine is touched."""
import os

import pytest

from compiler.store import Store, StoreError
from helpers import listing, make_manifest, release


@pytest.mark.parametrize("bad", ["../escape", "a/../../b", "/abs/path", "", ".", "..", "a\x00b", "a/./b", "a//b"])
def test_release_ids_that_leave_the_root_are_rejected(store, outside, bad):
    before = listing(outside)
    m = make_manifest(store, "ok", {"u": 1})
    m["release"] = bad
    with pytest.raises(StoreError):
        store.stage_release(m)
    assert listing(outside) == before


def test_a_whole_life_cycle_changes_nothing_outside_the_root(store, outside):
    before = listing(outside)
    release(store, "r1", {"u": 1, "v": 1})
    release(store, "r2", {"u": 2, "v": 1})
    release(store, "r3", {"u": 3, "v": 1})
    store.rollback()
    store.gc(grace_seconds=0)
    store.verify()
    assert listing(outside) == before


def test_a_symlink_planted_inside_the_root_is_not_followed(store, outside):
    before = listing(outside)
    os.rmdir(store.root / "drafts")
    os.symlink(outside / "results", store.root / "drafts")
    with pytest.raises(StoreError):
        store.write_draft("r1", "statements.jsonl", b"x")
    assert listing(outside) == before


def test_root_must_not_sit_inside_a_protected_tree(root):
    for name in ("index", "results", "engine", "corpora"):
        with pytest.raises(StoreError):
            Store.init(root.parent / name / "ast-store", protected=(root.parent / name,))


def test_store_refuses_a_root_that_is_not_a_store(root):
    root.mkdir(parents=True)
    (root / "something.txt").write_text("not a store")
    with pytest.raises(StoreError):
        Store(root)
    with pytest.raises(StoreError):
        Store.init(root)          # never adopts a folder that already holds other files


def test_temporary_files_are_removed_after_a_failed_write(store, monkeypatch):
    import compiler.store.core as core
    monkeypatch.setattr(core.os, "link", lambda *a, **k: (_ for _ in ()).throw(OSError("disk error")))
    with pytest.raises(OSError):
        store.put_blob(b"will fail")
    monkeypatch.undo()
    assert list((store.root / "tmp").iterdir()) == []
    assert store.stats()["objects"] == 0
