"""An identity record that names five stores (registry, aliases, occurrences, lineage,
tombstones) is kept whole: every named snapshot is needed at staging, promotion and
roll-back, and no collection removes one from a staged or kept release. A record that
names the registry only stays valid, as before. The blobs here are stand-ins in the
snapshot form of the identity contract (canonical JSON rows, a line feed after each)."""
import os

import pytest

from compiler.store import StoreError, canonical_json, sha256_hex
from compiler.store.manifest import validate_manifest
from helpers import (FULL, NEXT, PREV, build_unit, chain_manifest, chain_release,
                     chain_successor, listing, make_manifest, registry_blob, release,
                     tombstone, unit_sources, unit_tables)

STEMS = ("alias", "occurrence", "lineage", "tombstone")
ROWS = {"alias": 2, "occurrence": 3, "lineage": 1, "tombstone": 1}
# make_manifest stores a stand-in registry of its own; a chained manifest names another
# one, so in a store that holds chained releases only this is an object no release names
UNUSED = sha256_hex(registry_blob(5))


def rows_blob(stem, n, tag):
    return b"".join(canonical_json({"store": stem, "row": i, "of": tag}) + b"\n" for i in range(n))


def pins(store, tag, absent=()):
    """Identity fields for the four further stores; a stem in `absent` is named, not stored."""
    out = {}
    for stem in STEMS:
        data = rows_blob(stem, ROWS[stem], tag)
        out[stem + "_snapshot"] = sha256_hex(data) if stem in absent else store.put_blob(data)
        out[stem + "_rows"] = ROWS[stem]
    return out


def five(manifest):
    idr = manifest["identity"]
    return {f: idr[f] for f in ["registry_snapshot"] + [s + "_snapshot" for s in STEMS]}


def refused(store, call, match):
    before = listing(store.root)
    with pytest.raises(StoreError, match=match):
        call()
    assert listing(store.root) == before


def unlink(store, key):
    path = store.object_path(key)
    os.chmod(path.parent, 0o755)
    path.unlink()


def staged(store, name, blob, **identity):
    m = chain_manifest(store, name, {"u": name}, blob, **identity)
    store.stage_release(m, successor=chain_successor)
    store.sign_off(name, role="fixture-verifier", statement="synthetic fixture")
    return m


# ---- collection (FLAG-70152) --------------------------------------------------------
def test_gc_keeps_all_five_snapshots_of_both_kept_generations_after_a_roll_back(store):
    g1 = chain_release(store, "g1", {"u": 1}, PREV, **pins(store, "g1"))
    g2 = chain_release(store, "g2", {"u": 2}, NEXT, **pins(store, "g2"))
    g3 = chain_release(store, "g3", {"u": 3}, FULL, **pins(store, "g3"))
    store.rollback(successor=chain_successor)
    p = store.pointer()
    assert (p["current"]["release"], p["previous"]["release"]) == ("g2", "g3")
    orphan = store.put_blob(b"an object no release names\n")
    kept = set(five(g2).values()) | set(five(g3).values())
    assert len(kept) == 10
    plan = store.gc(grace_seconds=0, dry_run=True)
    assert not kept & set(plan["removed"]) and orphan in plan["removed"]
    report = store.gc(grace_seconds=0)
    assert report["removed"] == plan["removed"]
    for key in kept:
        assert sha256_hex(store.read_blob(key)) == key
    assert not store.has_object(orphan)
    # the retired generation keeps its manifest only: its own four snapshots are collected
    assert all(g1["identity"][s + "_snapshot"] in report["removed"] for s in STEMS)
    assert store.pointer()["registry"]["snapshot"] == g3["identity"]["registry_snapshot"]
    store.rollback(successor=chain_successor)          # g3 is complete: it can return
    assert store.pointer()["current"]["release"] == "g3"


def test_gc_keeps_the_five_snapshots_shared_by_three_generations(store):
    same = pins(store, "shared")
    for name, blob in (("g1", PREV), ("g2", NEXT), ("g3", FULL)):
        m = chain_release(store, name, {"u": name}, blob, **same)
    store.rollback(successor=chain_successor)
    report = store.gc(grace_seconds=0)
    assert not set(same[s + "_snapshot"] for s in STEMS) & set(report["removed"])
    assert store.verify()["bad"] == []
    for key in five(m).values():
        assert store.has_object(key)


def test_gc_keeps_the_five_snapshots_of_a_staging_release(store):
    m = staged(store, "g1", NEXT, **pins(store, "g1"))
    orphan = store.put_blob(b"an object no release names\n")
    unnamed = sorted([orphan, UNUSED])
    assert store.gc(grace_seconds=0, dry_run=True)["removed"] == unnamed
    assert store.gc(grace_seconds=0)["removed"] == unnamed
    store.promote("g1", successor=chain_successor)
    assert all(store.has_object(k) for k in five(m).values())


# ---- staging, promotion, roll-back (FLAG-70151) -------------------------------------
@pytest.mark.parametrize("stem", STEMS)
def test_staging_is_refused_when_a_named_snapshot_is_absent(store, stem):
    m = chain_manifest(store, "g1", {"u": 1}, NEXT, **pins(store, "g1", absent=(stem,)))
    refused(store, lambda: store.stage_release(m, successor=chain_successor),
            "not in the store: " + m["identity"][stem + "_snapshot"])
    assert store.pointer()["staging"] is None


@pytest.mark.parametrize("stem", STEMS)
def test_promotion_is_refused_when_a_named_snapshot_was_lost_after_staging(store, stem):
    m = staged(store, "g1", NEXT, **pins(store, "g1"))
    unlink(store, m["identity"][stem + "_snapshot"])
    refused(store, lambda: store.promote("g1", successor=chain_successor), "not in the store")
    p = store.pointer()
    assert p["current"] is None and p["staging"]["release"] == "g1" and p["registry"] is None


@pytest.mark.parametrize("stem", STEMS)
def test_a_named_snapshot_whose_bytes_changed_is_refused(store, stem):
    m = chain_manifest(store, "g1", {"u": 1}, NEXT, **pins(store, "g1"))
    path = store.object_path(m["identity"][stem + "_snapshot"])
    os.chmod(path, 0o644)
    path.write_bytes(b"other bytes\n")
    os.chmod(path, 0o444)
    refused(store, lambda: store.stage_release(m, successor=chain_successor),
            "does not match its key")


def test_roll_back_is_refused_when_a_snapshot_of_the_release_to_return_to_was_lost(store):
    g1 = chain_release(store, "g1", {"u": 1}, PREV, **pins(store, "g1"))
    chain_release(store, "g2", {"u": 2}, NEXT, **pins(store, "g2"))
    unlink(store, g1["identity"]["lineage_snapshot"])
    refused(store, lambda: store.rollback(successor=chain_successor), "not in the store")
    assert store.pointer()["current"]["release"] == "g2"


@pytest.mark.parametrize("stem", STEMS)
@pytest.mark.parametrize("part", ("_snapshot", "_rows"))
def test_a_record_names_all_four_further_stores_or_none(store, stem, part):
    m = chain_manifest(store, "g1", {"u": 1}, NEXT, **{**pins(store, "g1"), stem + part: None})
    with pytest.raises(StoreError, match="all four"):
        validate_manifest(m)
    refused(store, lambda: store.stage_release(m, successor=chain_successor), "all four")


@pytest.mark.parametrize("rows", (-1, 1.0, True, "2"))
def test_rows_of_a_named_store_are_a_whole_number(store, rows):
    m = chain_manifest(store, "g1", {"u": 1}, NEXT, **{**pins(store, "g1"), "alias_rows": rows})
    refused(store, lambda: store.stage_release(m, successor=chain_successor), "whole number")


@pytest.mark.parametrize("rows", (0, 1, 3))
def test_rows_of_a_named_store_are_the_rows_in_its_snapshot(store, rows):
    m = chain_manifest(store, "g1", {"u": 1}, NEXT, **{**pins(store, "g1"), "alias_rows": rows})
    refused(store, lambda: store.stage_release(m, successor=chain_successor),
            "the snapshot holds 2")


def test_a_snapshot_with_a_cut_last_row_is_refused(store):
    ids = pins(store, "g1")
    ids["tombstone_snapshot"] = store.put_blob(rows_blob("tombstone", 1, "g1")[:-1])
    m = chain_manifest(store, "g1", {"u": 1}, NEXT, **{**ids, "tombstone_rows": 0})
    refused(store, lambda: store.stage_release(m, successor=chain_successor), "last row is cut")


@pytest.mark.parametrize("field", ("occurrence_snapshot", "later_snapshot"))
@pytest.mark.parametrize("value", ("abc", "A" * 64, 7))
def test_every_snapshot_field_is_an_object_key(store, field, value):
    m = chain_manifest(store, "g1", {"u": 1}, NEXT, **{**pins(store, "g1"), field: value})
    refused(store, lambda: store.stage_release(m, successor=chain_successor),
            "must be an object key")


def test_a_further_snapshot_field_is_needed_and_kept_like_the_five(store):
    extra = rows_blob("later", 2, "g1")
    m = chain_manifest(store, "g1", {"u": 1}, NEXT, **pins(store, "g1"),
                       later_snapshot=sha256_hex(extra))
    refused(store, lambda: store.stage_release(m, successor=chain_successor), "not in the store")
    store.put_blob(extra)
    store.stage_release(m, successor=chain_successor)
    assert store.gc(grace_seconds=0, dry_run=True)["removed"] == [UNUSED]
    assert store.has_object(sha256_hex(extra))


# ---- withdrawal ---------------------------------------------------------------------
def test_a_withdrawal_purge_spares_a_snapshot_a_kept_release_names(store):
    """Contrived on purpose: one table of the withdrawn unit has the bytes of the alias
    snapshot. The unit's tree goes; the snapshot the kept release names stays."""
    ids = pins(store, "g1")
    alias = rows_blob("alias", ROWS["alias"], "g1")
    rec = build_unit(store, "court", 1)
    rec["tree"] = store.put_tree(dict(unit_tables("court", 1), effects=alias))
    chain_release(store, "g1", {"court": rec}, PREV, **ids)
    report = store.revoke([tombstone(unit_sources("court", 1)[0], text_retained=False)])
    assert rec["tree"] in report["purged"]
    assert ids["alias_snapshot"] not in report["purged"]
    assert store.has_object(ids["alias_snapshot"])
    assert store.object_path(ids["alias_snapshot"]).read_bytes() == alias


# ---- the earlier form ---------------------------------------------------------------

def test_a_record_naming_the_registry_only_stays_valid(store):
    """Stated on purpose: a record made before the five-store form keeps working."""
    m = make_manifest(store, "r1", {"u": 1})
    assert [f for f in m["identity"] if f.endswith("_snapshot")] == ["registry_snapshot"]
    validate_manifest(m)
    release(store, "r1", {"u": 1})
    release(store, "r2", {"u": 2})
    store.rollback()
    orphan = store.put_blob(b"an object no release names\n")
    assert store.gc(grace_seconds=0)["removed"] == [orphan]
    assert store.pointer()["current"]["release"] == "r1"
