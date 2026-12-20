"""Sign-off only while staging; promotion and roll-back decide from the manifest bytes
they checked; a pointer file or staging marker that is not in form is refused and is
never read as an empty store."""
import copy
import hashlib
import json
import os

import pytest

from compiler.store import Store, StoreError, Withdrawn, mark_of
from helpers import release, make_manifest, registry_snapshot, tombstone, unit_sources


def ledger_lines(store):
    return [json.loads(line) for p in sorted((store.root / "ledger").iterdir())
            for line in p.read_text().splitlines()]


def three_generations_and_a_staging_one(store):
    for n in (1, 2, 3):                       # r1 retired, r2 previous, r3 current
        release(store, f"r{n}", {"u": n})
    store.stage_release(make_manifest(store, "r4", {"u": 4}))


# ---- sign-off --------------------------------------------------------------------------
@pytest.mark.parametrize("which", ["r3", "r2", "r1"], ids=["current", "previous", "retired"])
def test_sign_off_of_a_release_that_is_not_staging_is_refused(store, which):
    three_generations_and_a_staging_one(store)
    path = store.root / "releases" / which / "signoff.json"
    held, lines = path.read_bytes(), ledger_lines(store)
    with pytest.raises(StoreError, match="not the staging release"):
        store.sign_off(which, role="another-role", statement="given after the fact")
    assert path.read_bytes() == held
    assert ledger_lines(store) == lines


def test_sign_off_of_the_staging_release_is_recorded_and_may_be_given_again(store):
    three_generations_and_a_staging_one(store)
    rec = store.sign_off("r4", role="fixture-verifier", statement="first")
    assert rec["manifest_sha256"] == store.pointer()["staging"]["manifest_sha256"]
    store.sign_off("r4", role="fixture-verifier", statement="second")
    assert store.read_sign_off("r4")["statement"] == "second"
    store.promote("r4")
    assert store.release("current").id == "r4"


def test_sign_off_of_an_unknown_release_is_refused_and_creates_nothing(store):
    release(store, "r1", {"u": 1})
    before = sorted(os.listdir(store.root / "releases"))
    with pytest.raises(StoreError):
        store.sign_off("nowhere", role="fixture-verifier", statement="x")
    assert sorted(os.listdir(store.root / "releases")) == before


def test_sign_off_is_refused_when_the_staging_manifest_was_altered(store):
    store.stage_release(make_manifest(store, "r1", {"u": 1}))
    path = store.root / "releases" / "r1" / "manifest.json"
    os.chmod(path, 0o644)
    path.write_bytes(path.read_bytes().replace(b'"fixture-resolver/1"', b'"fixture-resolver/2"'))
    with pytest.raises(StoreError, match="sealed digest"):
        store.sign_off("r1", role="fixture-verifier", statement="x")
    assert not (store.root / "releases" / "r1" / "signoff.json").exists()


def test_promotion_is_refused_when_the_sign_off_file_is_not_a_record(store):
    store.stage_release(make_manifest(store, "r1", {"u": 1}))
    store.sign_off("r1", role="fixture-verifier", statement="x")
    (store.root / "releases" / "r1" / "signoff.json").write_bytes(b"[1]")
    with pytest.raises(StoreError, match="sign-off"):
        store.promote("r1")
    assert store.pointer()["current"] is None


def test_the_ledger_line_of_a_promotion_names_the_sign_off_it_was_given(store):
    release(store, "r1", {"u": 1})
    data = (store.root / "releases" / "r1" / "signoff.json").read_bytes()
    promoted = [x for x in ledger_lines(store) if x["event"] == "promote"]
    assert promoted[-1]["signoff_sha256"] == hashlib.sha256(data).hexdigest()


# ---- one read of the manifest per decision ---------------------------------------------
def other_bytes_from_the_second_read(store, monkeypatch, release_id, other):
    real, seen = store._manifest_bytes, []

    def reads(rel):
        data = real(rel)
        if rel == release_id:
            seen.append(rel)
            if len(seen) > 1:
                return json.dumps(other).encode()
        return data
    monkeypatch.setattr(store, "_manifest_bytes", reads)


def test_promotion_decides_from_the_manifest_bytes_it_checked(store, monkeypatch):
    m = make_manifest(store, "r1", {"u": 1}, registry_rows=5)
    store.stage_release(m)
    store.sign_off("r1", role="fixture-verifier", statement="synthetic fixture")
    other = copy.deepcopy(m)
    other["identity"].update(registry_snapshot=registry_snapshot(store, 7), registry_rows=7)
    other_bytes_from_the_second_read(store, monkeypatch, "r1", other)
    store.promote("r1")
    assert store.pointer()["registry"] == mark_of(m)


def test_roll_back_decides_from_the_manifest_bytes_it_checked(store, monkeypatch):
    m1 = release(store, "r1", {"court": 1})
    m2 = release(store, "r2", {"court": 2})
    store.revoke([tombstone(unit_sources("court", 1)[0])])
    other = copy.deepcopy(m1)
    other["units"]["court"]["source_list"] = m2["units"]["court"]["source_list"]
    other_bytes_from_the_second_read(store, monkeypatch, "r1", other)
    before = (store.root / "current").read_bytes()
    with pytest.raises(Withdrawn):
        store.rollback()
    assert (store.root / "current").read_bytes() == before


# ---- the pointer file and the staging marker -------------------------------------------
def two_releases(store):
    release(store, "r1", {"u": 1, "v": 1})
    release(store, "r2", {"u": 2, "v": 2})
    return sorted(store.object_keys())


def collect(store):
    """Run a collection with no grace period; None when the store refused it."""
    try:
        return store.gc(grace_seconds=0)
    except StoreError:
        return None


FULL = '{"current": %s, "previous": null, "retired": %s, "sequence": %s, "registry": %s}'
BAD_POINTERS = {
    "list": "[]", "empty-record": "{}", "null": "null", "text": '"r1"', "zero": "0",
    "empty-text": '""',
    "current-a-number": FULL % ("5", "[]", "1", "null"),
    "current-without-digest": FULL % ('{"release": "r2"}', "[]", "1", "null"),
    "retired-not-a-list": FULL % ("null", "{}", "1", "null"),
    "sequence-a-text": FULL % ("null", "[]", '"1"', "null"),
    "registry-a-list": FULL % ("null", "[]", "1", "[]"),
}


@pytest.mark.parametrize("name", sorted(BAD_POINTERS))
def test_a_pointer_file_that_is_not_in_form_is_refused_and_nothing_is_collected(store, name):
    keys = two_releases(store)
    (store.root / "current").write_text(BAD_POINTERS[name])
    report = collect(store)
    assert sorted(store.object_keys()) == keys, "collection removed objects"
    assert report is None
    with pytest.raises(StoreError):
        store.pointer()
    with pytest.raises(StoreError):
        Store(store.root, read_only=True).release("current")
    with pytest.raises(StoreError):
        store.rollback()


def test_a_store_that_lost_its_pointer_file_is_refused_and_nothing_is_collected(store):
    keys = two_releases(store)
    os.remove(store.root / "current")
    report = collect(store)
    assert sorted(store.object_keys()) == keys, "collection removed objects"
    assert report is None
    with pytest.raises(StoreError, match="pointer"):
        store.pointer()
    with pytest.raises(StoreError):
        Store(store.root, read_only=True).release("current")


def test_a_fresh_store_holds_a_pointer_file_that_names_nothing(root):
    store = Store.init(root)
    assert json.loads((root / "current").read_bytes()) == {
        "current": None, "previous": None, "retired": [], "sequence": 0, "registry": None}
    assert store.pointer()["current"] is None and store.pointer()["staging"] is None


def test_an_empty_pointer_file_is_refused(store):
    two_releases(store)
    (store.root / "current").write_bytes(b"")
    with pytest.raises(StoreError):
        store.pointer()


BAD_MARKERS = {"list": "[]", "empty-record": "{}", "null": "null", "text": '"r3"',
               "release-a-number": '{"release": 3}', "no-digest": '{"release": "r3"}'}


@pytest.mark.parametrize("name", sorted(BAD_MARKERS))
def test_a_staging_marker_that_is_not_in_form_is_refused(store, name):
    two_releases(store)
    m = make_manifest(store, "r3", {"u": 3, "v": 3})
    keys = sorted(store.object_keys())
    (store.root / "staging").write_text(BAD_MARKERS[name])
    with pytest.raises(StoreError, match="staging marker"):
        store.pointer()
    with pytest.raises(StoreError):
        store.stage_release(m)
    assert not (store.root / "releases" / "r3").exists()
    assert collect(store) is None
    assert sorted(store.object_keys()) == keys
