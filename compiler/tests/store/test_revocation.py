"""Revocations take precedence: over readers, over promotion and over roll-back."""
import json
import os

import pytest

from compiler.store import Store, StoreError, Withdrawn
from helpers import release, make_manifest, tombstone, unit_sources


def test_rollback_to_a_release_with_revoked_content_is_denied(store):
    release(store, "r1", {"court": 1, "acts": 1})
    release(store, "r2", {"court": 2, "acts": 1})   # r2 no longer holds the old source
    before = (store.root / "current").read_bytes()
    report = store.revoke([tombstone(unit_sources("court", 1)[0])])
    assert report["affected"] == {"r1": ["court"]}
    with pytest.raises(Withdrawn) as e:
        store.rollback()
    assert "court" in str(e.value)
    assert (store.root / "current").read_bytes() == before
    assert store.release("current").id == "r2"


def test_ordinary_rollback_still_works_after_an_unrelated_revocation(store):
    release(store, "r1", {"court": 1})
    release(store, "r2", {"court": 2})
    store.revoke([tombstone("f" * 64)])
    store.rollback()
    assert store.release("current").id == "r1"


def test_promotion_of_a_release_with_revoked_content_is_denied(store):
    release(store, "r1", {"court": 1})
    m = make_manifest(store, "r2", {"court": 2})
    store.stage_release(m)
    store.sign_off("r2", role="fixture-verifier", statement="synthetic fixture")
    store.revoke([tombstone(unit_sources("court", 2)[1])])
    with pytest.raises(Withdrawn):
        store.promote("r2")
    assert store.release("current").id == "r1"


def test_staging_a_release_built_on_a_revoked_source_is_denied(store):
    store.revoke([tombstone(unit_sources("court", 1)[0])])
    with pytest.raises(Withdrawn):
        store.stage_release(make_manifest(store, "r1", {"court": 1}))


def test_reader_answers_withdrawn_with_reason_and_date_even_when_pinned(store):
    release(store, "r1", {"court": 1, "acts": 1})
    pinned = store.release("current")
    assert pinned.read("court", "nodes")
    store.revoke([tombstone(unit_sources("court", 1)[0])])
    with pytest.raises(Withdrawn) as e:
        pinned.read("court", "nodes")
    assert "publisher_removed" in str(e.value) and "2026-11-13" in str(e.value)
    assert pinned.units() == ["acts"]
    assert list(pinned.withdrawn()) == ["court"]
    assert pinned.read("acts", "nodes", check=True)


def test_retained_text_keeps_bytes_and_purge_removes_them(store):
    m = release(store, "r1", {"court": 1, "acts": 1})
    tree = m["units"]["court"]["tree"]
    store.revoke([tombstone(unit_sources("court", 1)[0], text_retained=True)])
    assert tree in set(store.object_keys())
    report = store.revoke([tombstone(unit_sources("court", 1)[0], text_retained=False)])
    assert tree in report["purged"]
    assert tree not in set(store.object_keys())
    # the other unit is whole, and the tombstone stays
    assert store.release("current").read("acts", "nodes", check=True)
    t = store.revocations()[unit_sources("court", 1)[0]]
    assert t["text_retained"] is False and t["reason"] == "publisher_removed"


def test_purge_spares_objects_that_an_unaffected_unit_also_needs(store):
    from helpers import build_unit
    a = build_unit(store, "court", 1)
    b = build_unit(store, "other", 5)
    shared = store.put_blob(b"")            # an empty table both units hold
    for rec, unit in ((a, "court"), (b, "other")):
        tables = {t: v["sha256"] for t, v in store.read_tree(rec["tree"])["tables"].items()}
        tables["effects"] = shared
        rec["tree"] = store.put_tree(tables)
    release(store, "r1", {"court": a, "other": b})
    store.revoke([tombstone(unit_sources("court", 1)[0], text_retained=False)])
    assert shared in set(store.object_keys())
    assert store.release("current").read("other", "effects", check=True) == b""


def test_a_tombstone_is_permanent_and_cannot_be_weakened(store):
    sha = unit_sources("court", 1)[0]
    store.revoke([tombstone(sha, text_retained=False)])
    with pytest.raises(StoreError):
        store.revoke([tombstone(sha, text_retained=True)])
    assert store.revocations()[sha]["text_retained"] is False


# ---- a withdrawal whose removal of text can not be completed ---------------------------
def damage(store, release_id, data):
    """Overwrite a sealed manifest by hand; returns the sealed bytes."""
    path = store.root / "releases" / release_id / "manifest.json"
    sealed = path.read_bytes()
    os.chmod(path, 0o644)
    path.write_bytes(data)
    return sealed


def ledger_events(store):
    rows = []
    for p in sorted((store.root / "ledger").glob("*.jsonl")):
        rows += [json.loads(line)["event"] for line in p.read_text().splitlines()]
    return rows


@pytest.mark.parametrize("which", ["previous", "retired"])
@pytest.mark.parametrize("fault", ["unreadable", "altered"])
def test_a_withdrawal_stays_in_force_when_its_removal_fails_and_is_completed_later(
        store, which, fault):
    m1 = release(store, "r1", {"court": 1, "acts": 1})
    release(store, "r2", {"court": 1, "acts": 2})
    if which == "retired":
        release(store, "r3", {"court": 1, "acts": 3})
    tree = m1["units"]["court"]["tree"]
    sha = unit_sources("court", 1)[0]
    altered = json.dumps(dict(m1, units={"acts": m1["units"]["acts"]}), indent=1,
                         sort_keys=True).encode("utf-8") + b"\n"
    sealed = damage(store, "r1", b"{ not json" if fault == "unreadable" else altered)
    objects = set(store.object_keys())
    with pytest.raises(StoreError, match="r1"):
        store.revoke([tombstone(sha, text_retained=False)])
    # the tombstone is in force, nothing was removed, and readers already refuse the unit
    assert store.revocations()[sha]["text_retained"] is False
    assert set(store.object_keys()) == objects
    assert ledger_events(store).count("revoke") == 1 and "purge" not in ledger_events(store)
    with pytest.raises(Withdrawn):
        Store(store.root, read_only=True).release("current").read("court", "nodes")
    with pytest.raises(Withdrawn):
        store.stage_release(make_manifest(store, "r9", {"court": 1}))
    # once the manifest is put back, the same call completes the removal
    damage(store, "r1", sealed)
    report = store.revoke([tombstone(sha, text_retained=False)])
    live = ["r1", "r2"] if which == "previous" else ["r2", "r3"]
    assert report["affected"] == {r: ["court"] for r in live}
    assert tree in report["purged"] and tree not in set(store.object_keys())
    assert ledger_events(store).count("purge") == 1
    current = Store(store.root, read_only=True).release("current")
    assert current.units() == ["acts"] and current.read("acts", "nodes", check=True)


def test_text_goes_although_a_retired_release_with_a_collected_source_list_shares_the_tree(store):
    """The same text was once built from other sources: the retired release shares the tree, its own
    source list is already collected. That release can keep nothing, so the text still goes."""
    from helpers import build_unit
    from compiler.store import canonical_json
    now = build_unit(store, "court", 1)
    old_list = store.put_blob(canonical_json(unit_sources("court", 7)))
    release(store, "r1", {"court": dict(now, source_list=old_list)})
    for i in (2, 3):
        release(store, f"r{i}", {"court": now, "acts": i})
    assert [r["release"] for r in store.pointer()["retired"]] == ["r1"]
    store.gc(grace_seconds=-1)
    assert not store.has_object(old_list) and store.has_object(now["tree"])
    report = store.revoke([tombstone(unit_sources("court", 1)[0], text_retained=False)])
    assert report["affected"] == {"r2": ["court"], "r3": ["court"]}
    assert now["tree"] in report["purged"] and not store.has_object(now["tree"])
    assert store.release("current").read("acts", "nodes", check=True)


@pytest.mark.parametrize("done", range(9))
def test_the_same_call_completes_a_removal_that_stopped_half_way(store, monkeypatch, done):
    """Two withdrawn units: every table goes before any tree, so a stop at any point is repaired."""
    m = release(store, "r1", {"court": 1, "acts": 1, "kept": 1})
    units = [m["units"][u] for u in ("court", "acts")]
    trees = {u["tree"] for u in units}
    keys = trees | {t["sha256"] for tree in trees for t in store.read_tree(tree)["tables"].values()}
    kept = store._unit_objects(m["units"]["kept"])
    stones = [tombstone(unit_sources(u, 1)[0], text_retained=False) for u in ("court", "acts")]
    real, gone = store._remove_object, []

    def stops(key):
        if len(gone) == done:
            raise OSError("stopped")
        gone.append(key)
        return real(key)
    monkeypatch.setattr(store, "_remove_object", stops)
    if done < len(keys - kept):
        with pytest.raises(OSError):
            store.revoke(stones)
    else:
        store.revoke(stones)
    monkeypatch.undo()
    assert [k in trees for k in gone] == sorted(k in trees for k in gone)
    store.revoke(stones)
    assert not [k for k in keys - kept if store.has_object(k)]
    assert all(store.has_object(k) for k in kept)


def _retired(store):
    """r1 is retired and alone holds its unit "court"; its tree, tables, source list and tombstone."""
    unit = release(store, "r1", {"court": 1, "acts": 1})["units"]["court"]
    for i in (2, 3):
        release(store, f"r{i}", {"court": i, "acts": 1})
    assert [r["release"] for r in store.pointer()["retired"]] == ["r1"]
    tables = [t["sha256"] for t in store.read_tree(unit["tree"])["tables"].values()]
    stone = tombstone(unit_sources("court", 1)[0], text_retained=False)
    return unit["tree"], tables, unit["source_list"], stone


def _age(store, keys, seconds=7200):
    for key in keys:
        path = store.root.joinpath(*store._parts(key))
        when = path.stat().st_mtime - seconds
        os.utime(path, (when, when))


@pytest.mark.parametrize("young", ["tree", "table"])
def test_a_withdrawal_finds_retired_text_that_a_collection_spared(store, young):
    """Part of the text is too young to be collected: its source list stays with it."""
    tree, tables, sources, stone = _retired(store)
    text = [tree] + tables
    spared = tree if young == "tree" else tables[0]
    _age(store, [k for k in text + [sources] if k != spared])
    store.gc()
    assert store.has_object(spared) and store.has_object(tree) and store.has_object(sources)
    store.revoke([stone])
    assert not [k for k in text if store.has_object(k)]
    store.gc(grace_seconds=-1)
    assert not store.has_object(sources)


@pytest.mark.parametrize("done", range(8))
def test_a_withdrawal_finds_retired_text_after_a_collection_that_stopped_half_way(store, monkeypatch, done):
    tree, tables, sources, stone = _retired(store)
    real, gone = store._remove_object, []

    def stops(key):
        if len(gone) == done:
            raise OSError("stopped")
        gone.append(key)
        return real(key)
    monkeypatch.setattr(store, "_remove_object", stops)
    try:
        store.gc(grace_seconds=-1)
    except OSError:
        pass
    monkeypatch.undo()
    store.revoke([stone])
    assert not [k for k in [tree] + tables if store.has_object(k)]


def test_a_reader_opened_before_a_collection_never_serves_withdrawn_text(store):
    tree, tables, sources, stone = _retired(store)
    pinned = store.release("r1")
    assert pinned.read("court", "nodes")
    _age(store, [sources])
    store.gc()
    store.revoke([dict(stone, text_retained=True)])
    with pytest.raises(Withdrawn):
        pinned.read("court", "nodes")
    assert "court" not in pinned.units() and pinned.read("acts", "nodes")


def test_a_unit_without_its_source_list_is_refused_once_a_withdrawal_is_in_force(store):
    tree, tables, sources, stone = _retired(store)
    pinned = store.release("r1")
    store._remove_object(sources)
    assert pinned.read("court", "nodes")
    store.revoke([dict(stone, text_retained=True)])
    with pytest.raises(StoreError, match="can.?not be checked"):
        pinned.read("court", "nodes")
    assert "court" not in pinned.units() and pinned.read("acts", "nodes")


@pytest.mark.parametrize("asked_before", [False, True])
def test_a_pinned_reader_refuses_withdrawn_text_that_is_written_again(store, asked_before):
    """The source list was gone when the reader first looked; a refused build then writes it again."""
    from helpers import build_unit
    tree, tables, sources, stone = _retired(store)
    pinned = store.release("r1")
    store.gc(grace_seconds=-1)
    store.revoke([stone])
    if asked_before:
        with pytest.raises(StoreError, match="can.?not be checked"):
            pinned.read("court", "nodes")
    again = build_unit(store, "court", 1)
    assert again["tree"] == tree and store.has_object(sources)
    for _ in range(2):
        with pytest.raises(Withdrawn):
            pinned.read("court", "nodes")
    assert "court" not in pinned.units()


def test_a_collection_after_a_stopped_withdrawal_in_a_live_release_leaves_the_way_to_the_text(store, monkeypatch):
    """The tree of a withdrawn live unit is spared with its young table: the same call still finds both."""
    unit = release(store, "r1", {"court": 1, "acts": 1})["units"]["court"]
    tables = [t["sha256"] for t in store.read_tree(unit["tree"])["tables"].values()]
    stone = tombstone(unit_sources("court", 1)[0], text_retained=False)

    def stops(key):
        raise OSError("stopped")
    monkeypatch.setattr(store, "_remove_object", stops)
    with pytest.raises(OSError):
        store.revoke([stone])
    monkeypatch.undo()
    _age(store, [unit["tree"]] + tables[1:])
    store.gc()
    assert store.has_object(tables[0]) and store.has_object(unit["tree"])
    store.revoke([stone])
    assert not [k for k in [unit["tree"]] + tables if store.has_object(k)]


def test_a_source_list_that_vanishes_and_returns_within_one_call_serves_nothing(store, monkeypatch):
    tree, tables, sources, stone = _retired(store)
    pinned = store.release("r1")
    store.revoke([dict(stone, text_retained=True)])
    real, seen = store.has_object, []

    def flickers(key):
        if key == sources:
            seen.append(key)
            return len(seen) != 1               # away at the first look, back at any later one
        return real(key)
    monkeypatch.setattr(store, "has_object", flickers)
    with pytest.raises(StoreError):
        pinned.read("court", "nodes")
    with pytest.raises(Withdrawn):
        pinned.read("court", "nodes")
