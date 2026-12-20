"""Releases: manifest checks, promotion in one step, roll-back, two generations."""
import copy
import json

import pytest

from compiler.store import Store, StoreError, REQUIRED_MANIFEST_FIELDS, REQUIRED_UNIT_FIELDS
from helpers import make_manifest, release


def test_fresh_store_has_no_current_release(store):
    p = store.pointer()
    assert p["current"] is None and p["previous"] is None
    with pytest.raises(StoreError):
        store.release("current")


def test_promote_then_rollback_restores_the_previous_release_exactly(store):
    m1 = release(store, "2026-12-01", {"ee/seadused": 1, "gb/ukpga": 1})
    d1 = store.pointer()["current"]["manifest_sha256"]
    m2 = release(store, "2026-12-02", {"ee/seadused": 2, "gb/ukpga": 1})
    p = store.pointer()
    assert p["current"]["release"] == "2026-12-02"
    assert p["previous"] == {"release": "2026-12-01", "manifest_sha256": d1}
    store.rollback()
    q = store.pointer()
    assert q["current"] == {"release": "2026-12-01", "manifest_sha256": d1}
    assert q["previous"]["release"] == "2026-12-02"
    rel = store.release("current")
    assert rel.manifest == m1
    for unit, rec in m1["units"].items():
        assert rel.tree_key(unit) == rec["tree"]
        for table in rel.tables(unit):
            rel.read(unit, table, check=True)
    assert m2["units"]["ee/seadused"]["tree"] != m1["units"]["ee/seadused"]["tree"]


def test_pointer_sequence_grows_by_one_per_switch(store):
    release(store, "r1", {"u": 1})
    s1 = store.pointer()["sequence"]
    release(store, "r2", {"u": 2})
    store.rollback()
    assert store.pointer()["sequence"] == s1 + 2


def test_rollback_without_previous_is_refused(store):
    release(store, "r1", {"u": 1})
    with pytest.raises(StoreError):
        store.rollback()


def test_promotion_needs_sign_off(store):
    store.stage_release(make_manifest(store, "r1", {"u": 1}))
    with pytest.raises(StoreError):
        store.promote("r1")
    assert store.pointer()["current"] is None


@pytest.mark.parametrize("field", REQUIRED_MANIFEST_FIELDS)
def test_manifest_missing_a_required_field_is_rejected(store, field):
    m = make_manifest(store, "r1", {"u": 1})
    del m[field]
    with pytest.raises(StoreError):
        store.stage_release(m)
    assert not (store.root / "releases" / "r1").exists()


@pytest.mark.parametrize("field", REQUIRED_UNIT_FIELDS)
def test_unit_record_missing_a_required_field_is_rejected(store, field):
    m = make_manifest(store, "r1", {"u": 1})
    del m["units"]["u"][field]
    with pytest.raises(StoreError):
        store.stage_release(m)


def test_manifest_naming_a_missing_object_is_rejected(store):
    m = make_manifest(store, "r1", {"u": 1})
    m["units"]["u"]["tree"] = "0" * 64
    with pytest.raises(StoreError):
        store.stage_release(m)


def test_sealed_manifest_cannot_be_replaced(store):
    m = release(store, "r1", {"u": 1})
    other = copy.deepcopy(m)
    other["validation"]["hard_failures"] = 9
    with pytest.raises(StoreError):
        store.stage_release(other)
    assert store.release("r1").manifest == m
