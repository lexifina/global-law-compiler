"""Two generations at most; garbage collection removes exactly the unreferenced objects."""
import pytest

from compiler.store import StoreError
from helpers import release, make_manifest, build_unit


def reachable(store, manifest):
    """Independent walk: every object a manifest needs, computed without the store's own marker."""
    import json
    keys = {manifest["identity"]["registry_snapshot"]}
    for rec in manifest["units"].values():
        keys.add(rec["tree"])
        keys.add(rec["source_list"])
        tree = json.loads(store.read_blob(rec["tree"]))
        keys.update(t["sha256"] for t in tree["tables"].values())
    return keys


def test_third_promotion_keeps_two_generations(store):
    release(store, "r1", {"u": 1})
    release(store, "r2", {"u": 2})
    release(store, "r3", {"u": 3})
    p = store.pointer()
    assert p["current"]["release"] == "r3" and p["previous"]["release"] == "r2"
    assert [r["release"] for r in p["retired"]] == ["r1"]
    assert len(store.generations()) == 2


def test_gc_removes_exactly_the_unreferenced_objects(store):
    m1 = release(store, "r1", {"u": 1, "v": 1})
    m2 = release(store, "r2", {"u": 2, "v": 1})
    m3 = release(store, "r3", {"u": 3, "v": 1})
    keep = reachable(store, m2) | reachable(store, m3)
    drop = reachable(store, m1) - keep
    assert drop, "the fixture must leave something to collect"
    before = set(store.object_keys())
    dry = store.gc(dry_run=True, grace_seconds=0)
    assert set(store.object_keys()) == before
    assert set(dry["removed"]) == before - keep
    done = store.gc(grace_seconds=0)
    assert set(done["removed"]) == before - keep
    assert set(store.object_keys()) == keep
    assert drop.isdisjoint(store.object_keys())
    for name in ("current", "previous"):
        rel = store.release(name)
        for unit in rel.units():
            for table in rel.tables(unit):
                rel.read(unit, table, check=True)


def test_gc_keeps_the_manifest_of_a_retired_release(store):
    m1 = release(store, "r1", {"u": 1})
    release(store, "r2", {"u": 2})
    release(store, "r3", {"u": 3})
    store.gc(grace_seconds=0)
    assert store.read_manifest("r1") == m1
    with pytest.raises(StoreError):
        store.release("r1")  # its objects are gone: not a complete generation


def test_gc_leaves_a_staging_release_alone(store):
    release(store, "r1", {"u": 1})
    m = make_manifest(store, "r2", {"u": 2})
    store.stage_release(m)
    store.gc(grace_seconds=0)
    assert reachable(store, m) <= set(store.object_keys())
    store.sign_off("r2", role="fixture-verifier", statement="synthetic fixture")
    store.promote("r2")
    assert store.release("current").read("u", "nodes", check=True)


def test_gc_grace_period_spares_fresh_unreferenced_objects(store):
    release(store, "r1", {"u": 1})
    key = build_unit(store, "w", 9)["tree"]
    store.gc(grace_seconds=3600)
    assert key in set(store.object_keys())
    store.gc(grace_seconds=0)
    assert key not in set(store.object_keys())


def test_only_one_staging_release_at_a_time(store):
    store.stage_release(make_manifest(store, "r1", {"u": 1}))
    with pytest.raises(StoreError):
        store.stage_release(make_manifest(store, "r2", {"u": 2}))
    store.discard_staging("r1")
    store.stage_release(make_manifest(store, "r2", {"u": 2}))


@pytest.mark.parametrize("which", ["current", "previous", "staging"])
def test_gc_removes_nothing_when_a_kept_manifest_is_not_the_sealed_one(store, which):
    """A manifest altered by hand that no longer lists a unit must not decide what goes."""
    import json
    import os
    m1 = release(store, "r1", {"u": 1, "v": 1})
    release(store, "r2", {"u": 2, "v": 2})
    m3 = make_manifest(store, "r3", {"u": 3, "v": 3})
    store.stage_release(m3)
    victim = {"current": "r2", "previous": "r1", "staging": "r3"}[which]
    path = store.root / "releases" / victim / "manifest.json"
    sealed = json.loads(path.read_bytes())
    cut = dict(sealed, units={"u": sealed["units"]["u"]})
    os.chmod(path, 0o644)
    path.write_bytes(json.dumps(cut, indent=1, sort_keys=True).encode("utf-8") + b"\n")
    before = set(store.object_keys())
    for dry_run in (True, False):
        with pytest.raises(StoreError, match=f"release {victim}: manifest differs"):
            store.gc(dry_run=dry_run, grace_seconds=0)
        assert set(store.object_keys()) == before
    assert sealed["units"]["v"]["tree"] in before
