"""Regression tests for two reported faults (the store's own; the tester keeps its cases).

FLAG-10105: a manifest whose resolver pin differed between its root and its identity
record was accepted. FLAG-10112: a link planted in place of a store folder sent a
write outside the store root."""
import copy
import json
import os
import shutil

import pytest

import compiler.store.core as core
from compiler.store import Store, StoreError, Withdrawn, sha256_hex, validate_manifest
from helpers import listing, make_manifest, release, tombstone, unit_sources

LAYOUT = ("objects", "releases", "revocations", "inputs", "ledger", "tmp", "drafts")


def contradictory(manifest):
    m = copy.deepcopy(manifest)
    m["identity"]["resolver_version"] = m["resolver_version"] + "-other"
    return m


def rewrite(path, manifest):
    """Alter a sealed manifest by hand; returns the digest of the altered file."""
    os.chmod(path, 0o644)
    path.write_bytes(json.dumps(manifest, indent=1, sort_keys=True).encode("utf-8") + b"\n")
    return sha256_hex(path.read_bytes())


def pointer_bytes(store):
    return (store.root / "current").read_bytes()


# ---- FLAG-10105: one release, one resolver pin ------------------------------------
def test_matching_pins_are_accepted_and_contradictory_pins_refused(store):
    m = make_manifest(store, "r1", {"u": 1})
    assert validate_manifest(m) is m
    with pytest.raises(StoreError, match="resolver_version differs"):
        validate_manifest(contradictory(m))


@pytest.mark.parametrize("value", ["", "   ", " resolver/1", "resolver/1 ", "resolver/1\n",
                                   1, 1.0, None, True, ["resolver/1"]])
def test_blank_or_non_text_pins_are_refused(store, value):
    for where in ("both", "root", "identity"):
        m = make_manifest(store, "r1", {"u": 1})
        if where in ("both", "root"):
            m["resolver_version"] = value
        if where in ("both", "identity"):
            m["identity"]["resolver_version"] = value
        with pytest.raises(StoreError):
            validate_manifest(m)


def test_staging_a_contradictory_manifest_creates_nothing(store, outside):
    m = contradictory(make_manifest(store, "r1", {"u": 1}))
    inside, out = listing(store.root), listing(outside)
    with pytest.raises(StoreError, match="resolver_version differs"):
        store.stage_release(m)
    assert listing(store.root) == inside and listing(outside) == out
    assert store.pointer()["staging"] is None and store.pointer()["current"] is None


def test_pins_altered_after_sealing_are_refused_at_promotion(store):
    release(store, "r1", {"u": 1})
    m = make_manifest(store, "r2", {"u": 2})
    store.stage_release(m)
    store.sign_off("r2", role="fixture-verifier", statement="synthetic fixture")
    before = pointer_bytes(store)
    rewrite(store.root / "releases" / "r2" / "manifest.json", contradictory(m))
    with pytest.raises(StoreError, match="differs from its sealed digest"):
        store.promote("r2")
    assert pointer_bytes(store) == before and store.release("current").id == "r1"


def test_contradictory_pins_are_refused_at_promotion_even_when_every_digest_agrees(store):
    release(store, "r1", {"u": 1})
    m = make_manifest(store, "r2", {"u": 2})
    store.stage_release(m)
    digest = rewrite(store.root / "releases" / "r2" / "manifest.json", contradictory(m))
    (store.root / "staging").write_text(json.dumps({"release": "r2", "manifest_sha256": digest}) + "\n")
    store.sign_off("r2", role="fixture-verifier", statement="signs the altered manifest")
    before = pointer_bytes(store)
    with pytest.raises(StoreError, match="resolver_version differs"):
        store.promote("r2")
    assert pointer_bytes(store) == before and store.release("current").id == "r1"


# ---- FLAG-10105, roll-back side: the release returned to is checked again ----------
def two_releases(store):
    m1 = release(store, "r1", {"u": 1})
    release(store, "r2", {"u": 2})
    return m1


def test_rollback_to_a_manifest_altered_by_hand_is_refused(store):
    m1 = two_releases(store)
    before = pointer_bytes(store)
    rewrite(store.root / "releases" / "r1" / "manifest.json", contradictory(m1))
    with pytest.raises(StoreError, match="differs from its sealed digest"):
        store.rollback()
    assert pointer_bytes(store) == before and store.release("current").id == "r2"


def test_rollback_to_contradictory_pins_is_refused_even_when_the_pointer_agrees(store):
    m1 = two_releases(store)
    digest = rewrite(store.root / "releases" / "r1" / "manifest.json", contradictory(m1))
    state = json.loads(pointer_bytes(store))
    state["previous"]["manifest_sha256"] = digest
    (store.root / "current").write_text(json.dumps(state, indent=1, sort_keys=True) + "\n")
    before = pointer_bytes(store)
    with pytest.raises(StoreError, match="resolver_version differs"):
        store.rollback()
    assert pointer_bytes(store) == before and store.release("current").id == "r2"


def test_rollback_after_a_withdrawal_leaves_the_pointer_untouched(store):
    two_releases(store)
    before = pointer_bytes(store)
    store.revoke([tombstone(unit_sources("u", 1)[0])])
    with pytest.raises(Withdrawn):
        store.rollback()
    assert pointer_bytes(store) == before and store.release("current").id == "r2"


def test_an_unaltered_previous_release_still_rolls_back(store):
    two_releases(store)
    assert store.rollback()["current"]["release"] == "r1"
    assert store.rollback()["current"]["release"] == "r2"


# ---- staging that fails half-way leaves nothing behind -----------------------------
def test_staging_interrupted_at_the_marker_leaves_no_release_folder(store, monkeypatch):
    release(store, "r1", {"u": 1})
    m = make_manifest(store, "r2", {"u": 2})
    real, calls = os.replace, []

    def failing(src, dst, **kw):
        calls.append(dst)
        raise OSError("interrupted")

    monkeypatch.setattr(core.os, "replace", failing)
    with pytest.raises(OSError, match="interrupted"):
        store.stage_release(m)
    monkeypatch.setattr(core.os, "replace", real)
    assert len(calls) == 1
    assert not (store.root / "releases" / "r2").exists()
    assert store.pointer()["staging"] is None and store.release("current").id == "r1"
    assert [n for n in os.listdir(store.root / "tmp")] == []
    assert store.stage_release(m)["release"] == "r2"


# ---- FLAG-10112: a link in place of a store folder or file is refused, never followed
def plant(store, parts, target=None):
    """Move what is at <root>/<parts> aside and put a link in its place: to `target`,
    or to the moved copy itself (so that following the link would seem to work)."""
    path = store.root.joinpath(*parts)
    aside = store.root.parent / "aside"
    aside.mkdir(exist_ok=True)
    moved = aside / "-".join(parts)
    if os.path.lexists(path):
        shutil.move(str(path), str(moved))
    os.symlink(target if target is not None else moved, path)
    return moved


def all_refused(calls, match="is a link"):
    for call in calls:
        with pytest.raises(StoreError, match=match):
            call()


def test_a_link_in_place_of_an_object_shard_is_refused(store, outside):
    data = b"shard probe"
    key = sha256_hex(data)
    plant(store, ("objects", key[:2]), outside / "results")
    before = listing(outside)
    all_refused([lambda: store.put_blob(data), lambda: store.put_stream([data]),
                 lambda: store.put_tree({"nodes": data}), lambda: store.has_object(key),
                 lambda: store.read_blob(key)])
    assert listing(outside) == before
    assert os.listdir(store.root / "tmp") == []


@pytest.mark.parametrize("name", LAYOUT)
def test_a_link_in_place_of_a_layout_folder_stops_every_release_operation(store, outside, name):
    release(store, "r1", {"u": 1})
    release(store, "r2", {"u": 2})
    release(store, "r3", {"u": 3}, promote=False)
    m4 = make_manifest(store, "r4", {"u": 4})
    plant(store, (name,), outside / "results")
    before, pointer = listing(outside), pointer_bytes(store)
    marker = (store.root / "staging").read_bytes()
    all_refused([lambda: store.stage_release(m4), lambda: store.promote("r3"),
                 lambda: store.rollback(), lambda: store.discard_staging("r3"),
                 lambda: store.sign_off("r3", role="fixture-verifier", statement="again"),
                 lambda: store.revoke([tombstone("f" * 64)]),
                 lambda: store.gc(grace_seconds=0),
                 lambda: store.write_draft("r3", "statements.jsonl", b"x")])
    assert listing(outside) == before and pointer_bytes(store) == pointer
    assert (store.root / "staging").read_bytes() == marker


@pytest.mark.parametrize("name", ["objects", "tmp"])
def test_a_link_in_place_of_objects_or_tmp_stops_object_writes(store, outside, name):
    plant(store, (name,), outside / "results")
    before = listing(outside)
    all_refused([lambda: store.put_blob(b"new bytes"), lambda: store.put_stream([b"new bytes"]),
                 lambda: store.put_tree({"nodes": b"new table"})])
    assert listing(outside) == before


@pytest.mark.parametrize("name", LAYOUT)
def test_a_missing_layout_folder_stops_every_release_operation(store, name):
    release(store, "r1", {"u": 1})
    release(store, "r2", {"u": 2})
    m3 = make_manifest(store, "r3", {"u": 3})
    shutil.move(str(store.root / name), str(store.root.parent / ("aside-" + name)))
    pointer = pointer_bytes(store)
    all_refused([lambda: store.stage_release(m3), lambda: store.rollback(),
                 lambda: store.revoke([tombstone("f" * 64)]), lambda: store.gc(grace_seconds=0)],
                match=f"store folder is missing: {name}")
    assert pointer_bytes(store) == pointer


def test_a_link_in_place_of_a_release_folder_is_refused(store, outside):
    release(store, "r1", {"u": 1})
    release(store, "r2", {"u": 2}, promote=False)
    for rid in ("r1", "r2"):
        plant(store, ("releases", rid))        # the link leads to the genuine folder
    before, pointer = listing(store.root.parent / "aside"), pointer_bytes(store)
    out = listing(outside)
    all_refused([lambda: store.release("current"), lambda: store.release("r1"),
                 lambda: store.release("r2"), lambda: store.read_manifest("r1"),
                 lambda: store.read_sign_off("r2"), lambda: store.promote("r2"),
                 lambda: store.sign_off("r2", role="fixture-verifier", statement="again"),
                 lambda: store.discard_staging("r2"),
                 lambda: store.gc(grace_seconds=0),
                 lambda: store.revoke([tombstone("f" * 64, text_retained=False)])])
    assert listing(store.root.parent / "aside") == before
    assert pointer_bytes(store) == pointer and listing(outside) == out


def test_an_object_replaced_by_a_link_is_refused(store, outside):
    data = b"object probe"
    key = store.put_blob(data)
    target = outside / "results" / "faults.jsonl"
    plant(store, ("objects", key[:2], key), target)
    before = listing(outside)
    all_refused([lambda: store.read_blob(key), lambda: store.open_blob(key),
                 lambda: store.has_object(key), lambda: store.object_size(key)])
    all_refused([lambda: store.verify(), lambda: store.stats(), lambda: store.object_keys(),
                 lambda: store.gc(grace_seconds=0)], match="not an object")
    all_refused([lambda: store.put_blob(data)], match="not what its name says")
    all_refused([lambda: store.put_stream([data])], match="does not match its key")
    assert listing(outside) == before and target.read_bytes() == b"result bytes"
    assert os.listdir(store.root / "tmp") == []


def test_a_link_in_place_of_the_lock_file_is_refused(store, outside):
    release(store, "r1", {"u": 1})
    m = make_manifest(store, "r2", {"u": 2})
    plant(store, (".lock",), outside / "results" / "faults.jsonl")
    before, pointer = listing(outside), pointer_bytes(store)
    all_refused([lambda: store.put_blob(b"new bytes"), lambda: store.stage_release(m),
                 lambda: store.rollback(), lambda: store.gc(grace_seconds=0),
                 lambda: store.revoke([tombstone("f" * 64)])],
                match="lock file is missing or is a link")
    assert listing(outside) == before and pointer_bytes(store) == pointer


def test_a_link_in_place_of_the_pointer_or_marker_is_refused(store, outside):
    release(store, "r1", {"u": 1})
    release(store, "r2", {"u": 2})
    m = make_manifest(store, "r3", {"u": 3})
    genuine = plant(store, ("current",))       # the link leads to the genuine pointer file
    before = genuine.read_bytes()
    all_refused([lambda: store.pointer(), lambda: store.release("current"),
                 lambda: store.rollback(), lambda: store.stage_release(m),
                 lambda: store.gc(grace_seconds=0)])
    assert genuine.read_bytes() == before
    os.unlink(store.root / "current")
    shutil.move(str(genuine), str(store.root / "current"))
    plant(store, ("staging",), outside / "results" / "faults.jsonl")
    out = listing(outside)
    all_refused([lambda: store.pointer(), lambda: store.stage_release(m),
                 lambda: store.rollback()])
    assert listing(outside) == out and pointer_bytes(store) == before
