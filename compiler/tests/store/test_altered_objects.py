"""Objects altered in place. A tree or a source list whose bytes no longer hash to its
key must never decide what is kept, what is removed or what is served."""
import json
import os

import pytest

from compiler.store import Store, StoreError, Withdrawn, canonical_json
from helpers import release, make_manifest, build_unit, tombstone, unit_sources

MISMATCH = "does not match its key"


def alter(store, key, data):
    """Overwrite an object's bytes in place by hand; returns the bytes it held."""
    path = store.object_path(key)
    held = path.read_bytes()
    os.chmod(path, 0o644)
    path.write_bytes(data)
    os.chmod(path, 0o444)
    return held


def without_table(store, tree_key, table="nodes"):
    """(bytes of the tree object with one table left out, key of that table)."""
    tree = json.loads(store.object_path(tree_key).read_bytes())
    dropped = tree["tables"].pop(table)["sha256"]
    return canonical_json(tree), dropped


def pointer_file(store):
    return (store.root / "current").read_bytes() if (store.root / "current").exists() else None


# ---- collection ------------------------------------------------------------------------
@pytest.mark.parametrize("which", ["current", "previous", "staging"])
def test_gc_removes_nothing_when_a_kept_tree_was_altered_in_place(store, which):
    manifests = {"r1": release(store, "r1", {"u": 1, "v": 1}),
                 "r2": release(store, "r2", {"u": 2, "v": 2}),
                 "r3": make_manifest(store, "r3", {"u": 3, "v": 3})}
    store.stage_release(manifests["r3"])
    victim = {"current": "r2", "previous": "r1", "staging": "r3"}[which]
    tree = manifests[victim]["units"]["v"]["tree"]
    data, dropped = without_table(store, tree)
    alter(store, tree, data)
    before = set(store.object_keys())
    for dry_run in (True, False):
        with pytest.raises(StoreError, match=MISMATCH):
            store.gc(dry_run=dry_run, grace_seconds=0)
        assert set(store.object_keys()) == before
    assert dropped in before


# ---- withdrawal removal ----------------------------------------------------------------
def test_removal_is_refused_when_the_tree_of_an_unaffected_unit_was_altered_in_place(store):
    a = build_unit(store, "court", 1)
    b = build_unit(store, "other", 5)
    shared = store.put_blob(b"one table both units hold\n")
    for rec in (a, b):
        tables = {t: v["sha256"] for t, v in store.read_tree(rec["tree"])["tables"].items()}
        tables["effects"] = shared
        rec["tree"] = store.put_tree(tables)
    release(store, "r1", {"court": a, "other": b})
    pinned = Store(store.root, read_only=True).release("current")
    data, dropped = without_table(store, b["tree"], "effects")
    assert dropped == shared
    held = alter(store, b["tree"], data)
    before = set(store.object_keys())
    sha = unit_sources("court", 1)[0]
    with pytest.raises(StoreError, match=MISMATCH):
        store.revoke([tombstone(sha, text_retained=False)])
    assert store.revocations()[sha]["text_retained"] is False      # in force all the same
    assert set(store.object_keys()) == before and shared in before
    with pytest.raises(Withdrawn):
        pinned.read("court", "nodes")
    alter(store, b["tree"], held)                                    # the bytes are put back
    report = store.revoke([tombstone(sha, text_retained=False)])
    assert a["tree"] in report["purged"] and shared not in report["purged"]
    assert Store(store.root, read_only=True).release("current").read("other", "effects") \
        == b"one table both units hold\n"


def test_removal_is_refused_when_the_tree_of_the_withdrawn_unit_was_altered_in_place(store):
    m = release(store, "r1", {"court": 1, "acts": 1})
    tree = m["units"]["court"]["tree"]
    data, dropped = without_table(store, tree)
    held = alter(store, tree, data)
    before = set(store.object_keys())
    sha = unit_sources("court", 1)[0]
    with pytest.raises(StoreError, match=MISMATCH):
        store.revoke([tombstone(sha, text_retained=False)])
    assert store.revocations()[sha]["text_retained"] is False
    assert set(store.object_keys()) == before
    alter(store, tree, held)
    report = store.revoke([tombstone(sha, text_retained=False)])
    assert dropped in report["purged"] and tree in report["purged"]
    assert dropped not in set(store.object_keys())


def test_an_altered_source_list_cannot_hide_a_withdrawal(store):
    m1 = release(store, "r1", {"court": 1, "acts": 1})
    release(store, "r2", {"court": 2, "acts": 2})
    pinned = Store(store.root, read_only=True).release("previous")
    sha = unit_sources("court", 1)[0]
    key = m1["units"]["court"]["source_list"]
    alter(store, key, canonical_json([s for s in unit_sources("court", 1) if s != sha]))
    before, pointer = set(store.object_keys()), pointer_file(store)
    with pytest.raises(StoreError, match=MISMATCH):
        store.revoke([tombstone(sha, text_retained=True)])
    assert sha in store.revocations()
    for call in (lambda: pinned.read("court", "nodes"),
                 lambda: pinned.units(),
                 lambda: Store(store.root, read_only=True).release("previous"),
                 lambda: store.rollback()):
        with pytest.raises(StoreError, match=MISMATCH):
            call()
    assert set(store.object_keys()) == before and pointer_file(store) == pointer
