"""The registry binding of a release on a hash-chained registry (the form the verifier's
fixture uses, helpers.make_chain): staging, promotion, roll-back, and what each refusal
leaves behind."""
import json
import os
import pathlib

import pytest

from compiler.store import (GENESIS_HEAD, Store, StoreError, canonical_json, sha256_hex,
                            validate_manifest)
from helpers import (BODIES, FORK, FULL, NEXT, PREV, chain_head, chain_manifest, chain_ok,
                     chain_release, chain_successor, listing, make_chain, unit_tables)

FIXTURES = pathlib.Path(__file__).parent / "fixtures"
# SHA-256 of fixtures/manifest_chain.json, written once from chain_manifest(.., "fx-1", ..)
FIXTURE_SHA256 = "1bc284e3a87d0aa26de59b6a40707385e29ca119d777feac6bca3c5e55570072"
BROKEN = PREV + make_chain([dict(BODIES[2], expression="e7")] * 3).splitlines(True)[2]


def ledger(store):
    rows = []
    for p in sorted((store.root / "ledger").glob("*.jsonl")):
        rows += [json.loads(line) for line in p.read_text().splitlines()]
    return rows


def pointer_bytes(store):
    return (store.root / "current").read_bytes()


def mark(blob):
    return {"snapshot": sha256_hex(blob), "rows": blob.count(b"\n")}


def refused(store, call, match):
    """`call` raises StoreError matching `match` and leaves the store as it was."""
    before = listing(store.root)
    with pytest.raises(StoreError, match=match):
        call()
    assert listing(store.root) == before


# ---- the fixture is what it claims to be ------------------------------------------
def test_chain_fixture():
    assert all(chain_ok(b) for b in (b"", PREV, NEXT, FULL, FORK))
    assert NEXT.startswith(PREV) and FULL.startswith(NEXT) and not FORK.startswith(PREV)
    assert chain_successor(PREV, NEXT) and chain_successor(PREV, PREV) and chain_successor(b"", NEXT)
    assert not chain_successor(NEXT, PREV) and not chain_successor(PREV, FORK)
    assert chain_successor(b"x", NEXT) is False                 # it never raises
    assert BROKEN.startswith(PREV) and BROKEN.count(b"\n") == 3
    assert not chain_ok(BROKEN) and not chain_successor(PREV, BROKEN)
    assert chain_head(b"") is None and chain_head(NEXT) == json.loads(NEXT.splitlines()[-1])["hash"]


# ---- accepted ----------------------------------------------------------------------
def test_longer_snapshot_of_the_same_chain_is_accepted(store):
    chain_release(store, "r1", {"u": 1}, PREV)
    assert store.pointer()["registry"] == mark(PREV)
    chain_release(store, "r2", {"u": 2}, NEXT)
    p = store.pointer()
    assert p["current"]["release"] == "r2" and p["previous"]["release"] == "r1"
    assert p["registry"] == mark(NEXT)
    assert store.release("current").identity()["registry_head"] == chain_head(NEXT)


def test_equal_snapshot_is_accepted_and_the_mark_stays(store):
    chain_release(store, "r1", {"u": 1}, PREV)
    chain_release(store, "r2", {"u": 2}, PREV)
    assert store.pointer()["current"]["release"] == "r2"
    assert store.pointer()["registry"] == mark(PREV)


def test_first_release_may_pin_any_intact_chain(store):
    chain_release(store, "r1", {"u": 1}, NEXT)
    assert store.pointer()["registry"] == mark(NEXT)


def test_empty_registry_has_the_genesis_head(store):
    chain_release(store, "r1", {"u": 1}, b"", registry_head=GENESIS_HEAD)
    assert store.pointer()["registry"] == {"snapshot": sha256_hex(b""), "rows": 0}
    m = chain_manifest(store, "r2", {"u": 2}, b"", registry_head=chain_head(PREV))
    refused(store, lambda: store.stage_release(m), "registry_head differs")


# ---- refused at staging: nothing is created ------------------------------------------
def test_another_chain_is_refused_at_staging(store):
    chain_release(store, "r1", {"u": 1}, PREV)
    m = chain_manifest(store, "r2", {"u": 2}, FORK)
    for check in (None, chain_successor):
        refused(store, lambda: store.stage_release(m, successor=check), "does not follow")
    assert store.pointer()["staging"] is None and store.pointer()["registry"] == mark(PREV)


def test_shorter_snapshot_is_refused_at_staging(store):
    chain_release(store, "r1", {"u": 1}, NEXT)
    m = chain_manifest(store, "r2", {"u": 2}, PREV)
    refused(store, lambda: store.stage_release(m, successor=chain_successor), "does not follow")


def test_broken_chain_needs_the_callable_to_be_refused(store):
    """The store's own rule is the byte prefix; the hash chain is the caller's check."""
    chain_release(store, "r1", {"u": 1}, PREV)
    m = chain_manifest(store, "r2", {"u": 2}, BROKEN)
    refused(store, lambda: store.stage_release(m, successor=chain_successor), "does not follow")
    assert store.stage_release(m)["release"] == "r2"          # prefix rule alone: accepted


@pytest.mark.parametrize("rows", [[1, 0, 2], [0, 2], [0, 1, 1]])
def test_reordered_dropped_or_repeated_rows_are_refused_by_the_callable(store, rows):
    lines = NEXT.splitlines(True)
    blob = b"".join(lines[i] for i in rows)
    m = chain_manifest(store, "r1", {"u": 1}, blob)
    refused(store, lambda: store.stage_release(m, successor=chain_successor), "does not follow")


def test_head_must_be_the_hash_of_the_last_row(store):
    for head in (sha256_hex(NEXT), chain_head(PREV), GENESIS_HEAD):
        m = chain_manifest(store, "r1", {"u": 1}, NEXT, registry_head=head)
        refused(store, lambda: store.stage_release(m, successor=chain_successor),
                "registry_head differs")
    m = chain_manifest(store, "r1", {"u": 1}, b'{"seq": 1}\n', registry_head=GENESIS_HEAD)
    refused(store, lambda: store.stage_release(m), "has no hash field")


@pytest.mark.parametrize("field", ["registry_head", "unicode_version"])
@pytest.mark.parametrize("value", ["", "  ", " x", "x ", 15, None, False])
def test_optional_identity_fields_are_text_when_present(store, field, value):
    m = chain_manifest(store, "r1", {"u": 1}, NEXT)
    m["identity"][field] = value
    refused(store, lambda: store.stage_release(m), "must be a non-blank text when present")


def test_optional_identity_fields_may_be_absent(store):
    m = chain_manifest(store, "r1", {"u": 1}, NEXT, registry_head=None, unicode_version=None)
    assert "registry_head" not in m["identity"] and "unicode_version" not in m["identity"]
    assert store.stage_release(m, successor=chain_successor)["release"] == "r1"


@pytest.mark.parametrize("rows", [4, 2, 0])
def test_row_count_must_be_the_rows_in_the_snapshot(store, rows):
    m = chain_manifest(store, "r1", {"u": 1}, NEXT, registry_rows=rows)
    refused(store, lambda: store.stage_release(m), f"says {rows}, the snapshot holds 3")


def test_cut_last_row_is_refused(store):
    m = chain_manifest(store, "r1", {"u": 1}, NEXT[:-1], registry_rows=3)
    refused(store, lambda: store.stage_release(m), "the last row is cut")


def test_missing_snapshot_is_refused(store):
    m = chain_manifest(store, "r1", {"u": 1}, NEXT, registry_snapshot="0" * 64)
    refused(store, lambda: store.stage_release(m), "not in the store: " + "0" * 64)


def test_snapshot_whose_bytes_changed_is_refused(store):
    m = chain_manifest(store, "r1", {"u": 1}, NEXT)
    key = m["identity"]["registry_snapshot"]
    path = store.root / "objects" / key[:2] / key
    os.chmod(path, 0o644)
    path.write_bytes(FORK)                                    # same length class, other bytes
    refused(store, lambda: store.stage_release(m), "does not match its key")


# ---- the callable: it can only add refusals ------------------------------------------
def test_callable_is_not_asked_when_the_prefix_rule_already_fails(store):
    asked = []
    chain_release(store, "r1", {"u": 1}, PREV)
    m = chain_manifest(store, "r2", {"u": 2}, FORK)
    refused(store, lambda: store.stage_release(m, successor=lambda a, b: asked.append(1) or True),
            "does not follow")
    assert asked == []


def test_callable_that_raises_is_a_refusal(store):
    def boom(prev, new):
        raise ValueError("fixture")
    m = chain_manifest(store, "r1", {"u": 1}, NEXT)
    refused(store, lambda: store.stage_release(m, successor=boom),
            "staging refused: the successor check raised ValueError")


@pytest.mark.parametrize("answer", [None, 1, 0, "yes", "", [True]])
def test_callable_must_answer_true_or_false(store, answer):
    m = chain_manifest(store, "r1", {"u": 1}, NEXT)
    refused(store, lambda: store.stage_release(m, successor=lambda a, b: answer),
            "must answer True or False")


def test_callable_gets_the_two_snapshots_in_order(store):
    seen = []
    chain_release(store, "r1", {"u": 1}, PREV)
    chain_release(store, "r2", {"u": 2}, NEXT, successor=lambda a, b: seen.append((a, b)) or True)
    assert seen == [(PREV, NEXT), (PREV, NEXT)]                # at staging, then at promotion
    store.rollback(successor=lambda a, b: seen.append((a, b)) or True)
    assert seen[2:] == [(PREV, NEXT)]                          # roll-back: target first, mark second


# ---- refused at promotion: the pointer file is not rewritten -------------------------
def test_release_staged_on_the_prefix_rule_is_refused_at_promotion_by_the_chain_check(store):
    chain_release(store, "r1", {"u": 1}, PREV)
    chain_release(store, "r2", {"u": 2}, BROKEN, promote=False, successor=None)
    before = pointer_bytes(store)
    refused(store, lambda: store.promote("r2", successor=chain_successor),
            "promotion refused: .* does not follow")
    assert pointer_bytes(store) == before and store.pointer()["staging"]["release"] == "r2"
    store.discard_staging("r2")
    assert store.pointer()["staging"] is None and store.pointer()["current"]["release"] == "r1"


@pytest.mark.parametrize("fault, match", [
    ("raise", "promotion refused: the successor check raised RuntimeError"),
    ("none", "promotion refused: the successor check must answer True or False"),
    ("false", "promotion refused: .* does not follow")])
def test_callable_fault_at_promotion_changes_nothing(store, fault, match):
    def check(prev, new):
        if fault == "raise":
            raise RuntimeError("fixture")
        return None if fault == "none" else False
    chain_release(store, "r1", {"u": 1}, PREV)
    chain_release(store, "r2", {"u": 2}, NEXT, promote=False)
    before = pointer_bytes(store)
    refused(store, lambda: store.promote("r2", successor=check), match)
    assert pointer_bytes(store) == before and store.pointer()["current"]["release"] == "r1"
    assert store.promote("r2", successor=chain_successor)["current"]["release"] == "r2"


def test_snapshot_lost_or_changed_after_staging_is_refused_at_promotion(store):
    chain_release(store, "r1", {"u": 1}, PREV)
    m = chain_release(store, "r2", {"u": 2}, NEXT, promote=False)
    key = m["identity"]["registry_snapshot"]
    path = store.root / "objects" / key[:2] / key
    os.chmod(path, 0o644)
    path.write_bytes(FORK)
    before = pointer_bytes(store)
    refused(store, lambda: store.promote("r2"), "promotion refused: .* does not match its key")
    path.unlink()
    refused(store, lambda: store.promote("r2"), "object not in the store: " + key)
    assert pointer_bytes(store) == before


# ---- roll-back: only the pointer moves, the mark stays ------------------------------
def test_rollback_on_the_same_chain_keeps_the_mark_and_can_be_undone(store):
    chain_release(store, "r1", {"u": 1}, PREV)
    chain_release(store, "r2", {"u": 2}, NEXT)
    p = store.rollback(successor=chain_successor)
    assert (p["current"]["release"], p["previous"]["release"]) == ("r1", "r2")
    assert p["registry"] == mark(NEXT)
    p = store.rollback(successor=chain_successor)
    assert (p["current"]["release"], p["previous"]["release"]) == ("r2", "r1")
    assert p["registry"] == mark(NEXT) and p["sequence"] == 4


@pytest.mark.parametrize("fault, match", [
    ("false", "roll-back refused: .* is not an earlier state of the newest registry ever promoted"),
    ("raise", "roll-back refused: the successor check raised RuntimeError"),
    ("none", "roll-back refused: the successor check must answer True or False")])
def test_callable_fault_at_rollback_changes_nothing(store, fault, match):
    def check(prev, new):
        if fault == "raise":
            raise RuntimeError("fixture")
        return None if fault == "none" else False
    chain_release(store, "r1", {"u": 1}, PREV)
    chain_release(store, "r2", {"u": 2}, NEXT)
    before = pointer_bytes(store)
    refused(store, lambda: store.rollback(successor=check), match)
    assert pointer_bytes(store) == before and store.pointer()["current"]["release"] == "r2"
    assert store.rollback(successor=chain_successor)["current"]["release"] == "r1"


def test_rollback_to_a_release_on_another_chain_is_refused_without_any_callable(store):
    chain_release(store, "r1", {"u": 1}, PREV)
    chain_release(store, "r2", {"u": 2}, NEXT)
    store.put_blob(FORK)
    path = store.root / "current"
    state = json.loads(path.read_bytes())
    state["registry"] = mark(FORK)          # as if the newest registry promoted were FORK
    path.write_bytes(json.dumps(state).encode())
    before = pointer_bytes(store)
    refused(store, lambda: store.rollback(), r"roll-back refused: .*\(another chain\)")
    assert pointer_bytes(store) == before


# ---- staging: space, ledger, reading before promotion -------------------------------
def stage_lines(store):
    return [r for r in ledger(store) if r["event"] == "stage"]


def test_staging_is_refused_when_the_disk_is_short_and_creates_nothing(store):
    m = chain_manifest(store, "r1", {"u": 1}, PREV)
    refused(store, lambda: store.stage_release(m, min_free_bytes=10 ** 18),
            "not enough free space: [0-9]+ bytes free, 0 needed, 1000000000000000000 to stay free")
    assert store.pointer()["staging"] is None and stage_lines(store) == []
    assert store.stage_release(m, min_free_bytes=0)["release"] == "r1"


def test_one_stage_line_in_the_ledger_per_staging_and_none_for_a_refusal(store):
    m = chain_manifest(store, "r1", {"u": 1, "v": 2}, PREV)
    m2 = chain_manifest(store, "r2", {"u": 3}, NEXT)
    record = store.stage_release(m, successor=chain_successor)
    refused(store, lambda: store.stage_release(m2, successor=chain_successor),
            "a release is already staging: r1")
    (line,) = stage_lines(store)
    assert set(line) == {"t", "event", "release", "manifest_sha256", "units", "free_bytes",
                         "registry_check"}
    assert line["registry_check"] == "prefix+helpers.chain_successor"
    assert {k: line[k] for k in ("release", "manifest_sha256", "units")} == dict(record, units=2)
    assert isinstance(line["free_bytes"], int) and line["free_bytes"] > 0


def test_a_staging_release_is_read_by_its_id_while_current_stays(store):
    chain_release(store, "r1", {"u": 1}, PREV)
    chain_release(store, "r2", {"u": 2}, NEXT, promote=False)
    rel = Store(store.root, read_only=True).release("r2")
    assert rel.role == "staging" and rel.identity()["registry_rows"] == 3
    assert rel.read("u", "nodes", check=True) == unit_tables("u", 2)["nodes"]
    cur = Store(store.root, read_only=True).release("current")
    assert (cur.id, cur.role) == ("r1", "current")
    assert cur.read("u", "nodes", check=True) == unit_tables("u", 1)["nodes"]


# ---- a pinned manifest: the key derivations and the canonical form do not drift ------
def test_pinned_manifest_fixture_is_rebuilt_byte_for_byte(store):
    m = chain_manifest(store, "fx-1", {"fx/unit": 1}, NEXT)
    data = canonical_json(m) + b"\n"
    assert data == (FIXTURES / "manifest_chain.json").read_bytes()
    assert sha256_hex(data) == FIXTURE_SHA256
    assert m["identity"]["registry_rows"] == 3 and m["identity"]["registry_head"] == chain_head(NEXT)
    validate_manifest(json.loads(data))


def test_the_ledger_names_the_registry_check_applied_at_each_step(store):
    """With no callable only the byte-prefix rule ran, and the ledger says so."""
    chain_release(store, "r1", {"u": 1}, PREV, successor=None)
    chain_release(store, "r2", {"u": 2}, NEXT)
    store.rollback()
    store.rollback(successor=chain_successor)
    rows = [r for r in ledger(store) if r["event"] in ("stage", "promote", "rollback")]
    assert [(r["event"], r["release"], r["registry_check"]) for r in rows] == [
        ("stage", "r1", "prefix"), ("promote", "r1", "prefix"),
        ("stage", "r2", "prefix+helpers.chain_successor"),
        ("promote", "r2", "prefix+helpers.chain_successor"),
        ("rollback", "r1", "prefix"),
        ("rollback", "r2", "prefix+helpers.chain_successor")]
    others = [r for r in ledger(store) if r["event"] not in ("stage", "promote", "rollback")]
    assert all("registry_check" not in r for r in others)
