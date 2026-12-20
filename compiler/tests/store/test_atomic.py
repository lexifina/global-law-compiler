"""The switch is one rename of one file: a reader sees the old state or the new, never a mix."""
import json
import os
import threading

import pytest

import compiler.store.core as core
from compiler.store import Store, StoreError
from helpers import release, make_manifest


def test_pointer_is_one_file_holding_both_names(store):
    release(store, "r1", {"u": 1})
    release(store, "r2", {"u": 2})
    raw = json.loads((store.root / "current").read_text())
    assert raw["current"]["release"] == "r2" and raw["previous"]["release"] == "r1"


def test_crash_before_the_rename_leaves_the_old_state(store, monkeypatch):
    release(store, "r1", {"u": 1})
    before = (store.root / "current").read_bytes()
    m = make_manifest(store, "r2", {"u": 2})
    store.stage_release(m)
    store.sign_off("r2", role="fixture-verifier", statement="synthetic fixture")

    def boom(src, dst, *a, **k):
        raise OSError("simulated crash before the rename")

    monkeypatch.setattr(core.os, "replace", boom)
    with pytest.raises(OSError):
        store.promote("r2")
    monkeypatch.undo()
    assert (store.root / "current").read_bytes() == before
    assert Store(store.root).release("current").id == "r1"
    # the interrupted promotion can simply be run again
    store.promote("r2")
    assert store.release("current").id == "r2"


def test_crash_during_rollback_leaves_the_old_state(store, monkeypatch):
    release(store, "r1", {"u": 1})
    release(store, "r2", {"u": 2})
    before = (store.root / "current").read_bytes()
    monkeypatch.setattr(core.os, "replace", lambda *a, **k: (_ for _ in ()).throw(OSError("crash")))
    with pytest.raises(OSError):
        store.rollback()
    monkeypatch.undo()
    assert (store.root / "current").read_bytes() == before


def test_reader_pinned_before_promotion_keeps_reading_the_old_release(store):
    m1 = release(store, "r1", {"u": 1})
    pinned = store.release("current")
    release(store, "r2", {"u": 2})
    assert pinned.id == "r1"
    assert pinned.tree_key("u") == m1["units"]["u"]["tree"]
    assert pinned.read("u", "nodes", check=True).startswith(b"u|nodes|1")
    assert store.release("current").id == "r2"


def test_readers_never_see_a_torn_pointer_during_many_switches(store):
    release(store, "r1", {"u": 1})
    release(store, "r2", {"u": 2})
    stop = threading.Event()
    seen, errors = set(), []

    def read():
        s = Store(store.root)
        while not stop.is_set():
            try:
                p = s.pointer()
                pair = (p["current"]["release"], p["previous"]["release"])
                seen.add(pair)
                rel = s.release("current")
                assert rel.manifest["release"] == rel.id
            except Exception as e:  # pragma: no cover
                errors.append(repr(e))
                return

    readers = [threading.Thread(target=read) for _ in range(4)]
    [t.start() for t in readers]
    for _ in range(200):
        store.rollback()
    stop.set()
    [t.join() for t in readers]
    assert not errors
    assert seen <= {("r1", "r2"), ("r2", "r1")}
