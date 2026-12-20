"""The cells of the matrix "altered manifest, tree or source list" against "reads,
collection, removal, serving" that had no test of their own: a new reader on an altered
manifest, a pinned reader on an altered tree, and collection on a source list altered to
name a withdrawn source."""
import json
import os

import pytest

from compiler.store import Store, StoreError, canonical_json, sha256_hex
from helpers import release, make_manifest, tombstone, unit_sources, unit_tables

MISMATCH = "does not match its key"
SEALED = "differs from its sealed digest"


def alter(store, key, data):
    """Overwrite an object's bytes in place by hand; returns the bytes it held."""
    path = store.object_path(key)
    held = path.read_bytes()
    os.chmod(path, 0o644)
    path.write_bytes(data)
    os.chmod(path, 0o444)
    return held


def reader(store):
    return Store(store.root, read_only=True)


# ---- altered manifest: reads and serving -----------------------------------------------
@pytest.mark.parametrize("role", ["current", "previous", "staging", "retired"])
def test_an_altered_manifest_is_refused_to_a_new_reader_and_a_pinned_one_keeps_the_sealed_one(
        store, role):
    for n in (1, 2, 3):                       # r1 retired, r2 previous, r3 current
        release(store, f"r{n}", {"u": n, "v": n})
    store.stage_release(make_manifest(store, "r4", {"u": 4, "v": 4}))
    rid, seed = {"retired": ("r1", 1), "previous": ("r2", 2), "current": ("r3", 3),
                 "staging": ("r4", 4)}[role]
    path = store.root / "releases" / rid / "manifest.json"
    sealed = path.read_bytes()
    pinned = reader(store).release(rid)
    assert pinned.role == role and pinned.manifest_sha256 == sha256_hex(sealed)
    swapped = json.loads(sealed)
    swapped["units"]["v"]["tree"] = swapped["units"]["u"]["tree"]   # v would be served as u
    os.chmod(path, 0o644)
    path.write_bytes(json.dumps(swapped, indent=1, sort_keys=True).encode("utf-8") + b"\n")
    before = set(store.object_keys())
    for which in [rid] + ([role] if role in ("current", "previous") else []):
        with pytest.raises(StoreError, match=SEALED):
            reader(store).release(which)
    assert pinned.manifest == json.loads(sealed)
    assert pinned.tree_key("v") == json.loads(sealed)["units"]["v"]["tree"]
    assert pinned.read("v", "nodes", check=True) == unit_tables("v", seed)["nodes"]
    with pinned.open("v", "nodes") as f:
        assert f.read() == unit_tables("v", seed)["nodes"]
    assert set(store.object_keys()) == before


# ---- altered tree: reads and serving ---------------------------------------------------
@pytest.mark.parametrize("how", ["table-dropped", "table-swapped"])
def test_an_altered_tree_is_never_served(store, how):
    m = release(store, "r1", {"u": 1, "v": 1})
    pinned = reader(store).release("current")
    key = m["units"]["v"]["tree"]
    tree = json.loads(store.object_path(key).read_bytes())
    if how == "table-dropped":
        del tree["tables"]["nodes"]
    else:                                     # the nodes of v would be served from u
        other = json.loads(store.object_path(m["units"]["u"]["tree"]).read_bytes())
        tree["tables"]["nodes"] = other["tables"]["nodes"]
    alter(store, key, canonical_json(tree))
    before = set(store.object_keys())
    calls = {"tree": lambda: pinned.tree("v"),
             "tables": lambda: pinned.tables("v"),
             "read": lambda: pinned.read("v", "nodes"),
             "read-checked": lambda: pinned.read("v", "nodes", check=True),
             "open": lambda: pinned.open("v", "nodes"),
             "new-reader": lambda: reader(store).release("current")}
    served = []
    for name, call in calls.items():
        try:
            call()
        except StoreError as e:
            assert MISMATCH in str(e), name
        else:
            served.append(name)
    assert served == [], f"an altered tree was served by: {served}"
    assert pinned.read("u", "nodes") == unit_tables("u", 1)["nodes"]   # the other unit is
    assert set(store.object_keys()) == before


# ---- altered source list: collection ---------------------------------------------------
@pytest.mark.parametrize("which", ["current", "previous", "staging"])
def test_gc_removes_nothing_when_a_source_list_was_altered_to_name_a_withdrawn_source(
        store, which):
    manifests = {"r1": release(store, "r1", {"court": 1, "acts": 1}),
                 "r2": release(store, "r2", {"court": 2, "acts": 2}),
                 "r3": make_manifest(store, "r3", {"court": 3, "acts": 3})}
    store.stage_release(manifests["r3"])
    rid = {"current": "r2", "previous": "r1", "staging": "r3"}[which]
    seed = int(rid[1])
    sha = unit_sources("court", seed)[0]
    store.revoke([tombstone(sha, text_retained=False)])        # the text of court must go
    acts = manifests[rid]["units"]["acts"]
    forged = canonical_json(sorted(unit_sources("acts", seed) + [sha]))
    held = alter(store, acts["source_list"], forged)
    before = set(store.object_keys())
    assert acts["tree"] in before
    for dry_run in (True, False):
        try:
            report = store.gc(dry_run=dry_run, grace_seconds=0)
        except StoreError as e:
            report = None
            assert MISMATCH in str(e)
        assert set(store.object_keys()) == before, "collection removed objects"
        assert report is None, ("collection was not refused; the tree of the unaffected "
                                f"unit is on its removal list: {acts['tree'] in report['removed']}")
    alter(store, acts["source_list"], held)                     # the bytes are put back
    report = store.gc(grace_seconds=0)
    assert acts["tree"] not in report["removed"]
    assert reader(store).release(rid).read("acts", "nodes") == unit_tables("acts", seed)["nodes"]
