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
