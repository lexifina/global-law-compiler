"""A smoke run of the build store: `python -m compiler.store.smoke [--base DIR]`.

Builds a small synthetic store in a throw-away folder, takes it through every step a
release goes through, removes the folder and reports each check by name. It reads no
corpus and never opens a live store. Importable: `from compiler.store import smoke`,
then `smoke.run()["ok"]`.

The check `staging_is_readable_without_promotion` is the path a pilot uses to try a
build: stage it, then read it by its release id from a store opened read-only.

The check `folders_beside_the_store_are_unchanged` compares a stand-in folder made
beside the throw-away root. It does not look at the live index, results or lint.
"""
import argparse
import hashlib
import json
import pathlib
import shutil
import sys
import tempfile

from . import Store, StoreError, build_key, canonical_json

TABLES = ("nodes", "references")
UNITS = ("acts", "cases")
SCHEMA, ADAPTER, RESOLVER = "smoke-schema/1", "smoke-adapter/1", "smoke-resolver/1"
CHECKS = (
    "a_tree_written_twice_is_stored_once",
    "staging_is_readable_without_promotion",
    "promotion_without_sign_off_is_refused",
    "promotion_makes_the_release_current",
    "a_second_promotion_keeps_the_first_as_previous",
    "roll_back_restores_the_release_before",
    "a_third_promotion_keeps_two_generations",
    "a_pinned_reader_keeps_its_release",
    "a_dry_run_of_collection_removes_nothing",
    "collection_removes_exactly_the_unneeded_objects",
    "every_object_matches_its_key",
    "folders_beside_the_store_are_unchanged",
)


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _tables(unit, seed):
    return {t: f"{unit}|{t}|{seed}\n".encode("utf-8") * 8 for t in TABLES}


def _registry():
    """A stand-in key registry: one canonical JSON row and a line feed per key."""
    return b"".join(canonical_json({"seq": i + 1, "key": _sha(b"provision|%d" % i)}) + b"\n"
                    for i in range(3))


def _manifest(store, release, seed):
    """Write the objects of a synthetic release and return its manifest."""
    units = {}
    for unit in UNITS:
        sources = sorted(_sha(f"{unit}|source|{i}|{seed}".encode("utf-8")) for i in range(2))
        snapshot = _sha(f"{unit}|snapshot|{seed}".encode("utf-8"))
        units[unit] = {
            "source": {"kind": "snapshot", "id": snapshot},
            "adapter_version": ADAPTER,
            "build_key": build_key(snapshot, ADAPTER, SCHEMA),
            "tree": store.put_tree(_tables(unit, seed)),
            "source_list": store.put_blob(canonical_json(sources)),
            "licence": "open",
            "counts": {"nodes": 8, "sources": len(sources)},
        }
    return {
        "manifest_version": 1,
        "release": release,
        "schema_version": SCHEMA,
        "compiler_version": "0" * 40,
        "resolver_version": RESOLVER,
        "identity": {"contract_version": "smoke-contract/1", "resolver_version": RESOLVER,
                     "hash_encoding": "smoke-encoding/1",
                     "registry_snapshot": store.put_blob(_registry()), "registry_rows": 3},
        "rights_policy": "unknown rights count as closed",
        "overlay_digest": None,
        "licence_summary": {"units_by_licence": {"open": len(units)},
                            "unknown_counted_as_closed": 0},
        "validation": {"units": len(units), "hard_failures": 0},
        "cut": {"units": len(units), "eligible_files": 2 * len(units), "exclusions": [],
                "overlap_with_national_cases": 0},
        "units": units,
    }


def _needed(manifest, seed):
    """Every object a release needs, worked out here and not by the store's own walk."""
    keys = {manifest["identity"]["registry_snapshot"]}
    for unit, rec in manifest["units"].items():
        keys |= {rec["tree"], rec["source_list"]}
        keys |= {_sha(data) for data in _tables(unit, seed).values()}
    return keys


def _listing(folder):
    return sorted((str(p.relative_to(folder)), p.stat().st_size, p.stat().st_mtime_ns,
                   _sha(p.read_bytes())) for p in folder.rglob("*") if p.is_file())


def _ids(pointer):
    return tuple(r and r["release"] for r in (pointer["current"], pointer["previous"]))


def _release(store, release, seed, min_free_bytes):
    """Stage, sign off and promote a synthetic release; returns its manifest."""
    manifest = _manifest(store, release, seed)
    store.stage_release(manifest, min_free_bytes=min_free_bytes)
    store.sign_off(release, role="smoke", statement="synthetic release of the smoke run")
    store.promote(release)
    return manifest


def _steps(work, checks, min_free_bytes):
    beside = work / "beside"
    for name in ("index", "results"):
        (beside / name).mkdir(parents=True)
        (beside / name / "held.txt").write_bytes(name.encode("utf-8") + b"\n")
    held = _listing(beside)
    root = work / "store"
    store = Store.init(root)

    first_key = store.put_tree(_tables("acts", 1))
    stats = store.stats()
    again = store.put_tree(dict(reversed(list(_tables("acts", 1).items()))))
    checks["a_tree_written_twice_is_stored_once"] = first_key == again and store.stats() == stats

    m1 = _manifest(store, "s1", 1)
    store.stage_release(m1, min_free_bytes=min_free_bytes)
    staged = Store(root, read_only=True).release("s1")
    checks["staging_is_readable_without_promotion"] = (
        staged.role == "staging" and store.pointer()["current"] is None
        and staged.read("acts", "nodes", check=True) == _tables("acts", 1)["nodes"])

    try:
        store.promote("s1")
        refused = False
    except StoreError:
        refused = True
    checks["promotion_without_sign_off_is_refused"] = (
        refused and store.pointer()["current"] is None)

    store.sign_off("s1", role="smoke", statement="synthetic release of the smoke run")
    store.promote("s1")
    p = store.pointer()
    first = p["current"]["manifest_sha256"] if p["current"] else None
    checks["promotion_makes_the_release_current"] = (
        _ids(p) == ("s1", None) and p["staging"] is None)
    pinned = Store(root, read_only=True).release("current")

    _release(store, "s2", 2, min_free_bytes)
    checks["a_second_promotion_keeps_the_first_as_previous"] = (
        _ids(store.pointer()) == ("s2", "s1") and len(store.generations()) == 2)

    store.rollback()
    p = store.pointer()
    checks["roll_back_restores_the_release_before"] = (
        _ids(p) == ("s1", "s2") and p["current"]["manifest_sha256"] == first)

    m3 = _release(store, "s3", 3, min_free_bytes)
    checks["a_third_promotion_keeps_two_generations"] = (
        [r["release"] for r in store.generations()] == ["s3", "s1"]
        and [r["release"] for r in store.pointer()["retired"]] == ["s2"])

    checks["a_pinned_reader_keeps_its_release"] = (
        pinned.id == "s1" and pinned.manifest_sha256 == first
        and pinned.read("cases", "nodes", check=True) == _tables("cases", 1)["nodes"])

    before = set(store.object_keys())
    dry = store.gc(dry_run=True, grace_seconds=0)
    checks["a_dry_run_of_collection_removes_nothing"] = set(store.object_keys()) == before

    keep = _needed(m3, 3) | _needed(m1, 1)
    expected = before - keep
    done = store.gc(grace_seconds=0)
    checks["collection_removes_exactly_the_unneeded_objects"] = (
        bool(expected) and set(done["removed"]) == expected == set(dry["removed"])
        and set(store.object_keys()) == keep)

    found = store.verify()
    left = len(set(store.object_keys()))
    checks["every_object_matches_its_key"] = found["bad"] == [] and found["checked"] == left > 0

    checks["folders_beside_the_store_are_unchanged"] = _listing(beside) == held


def run(base=None, min_free_bytes=0):
    """Run every check in a throw-away folder under `base` (default: the system temp
    folder). Returns {"ok", "checks": {name: bool}, "failed": [names], "error"}. A check
    not reached because an earlier step raised counts as failed."""
    checks = dict.fromkeys(CHECKS, False)
    error = None
    work = pathlib.Path(tempfile.mkdtemp(prefix="store-smoke-", dir=base))
    try:
        _steps(work, checks, min_free_bytes)
    except Exception as exc:        # reported in the result, never hidden
        error = f"{type(exc).__name__}: {exc}"
    finally:
        shutil.rmtree(work, ignore_errors=True)
    failed = [name for name in CHECKS if not checks[name]]
    return {"ok": not failed and error is None, "checks": checks, "failed": failed,
            "error": error}


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m compiler.store.smoke",
                                     description="A smoke run of the build store.")
    parser.add_argument("--base", help="folder in which the throw-away root is made")
    args = parser.parse_args(argv)
    result = run(base=args.base)
    print(json.dumps(result, indent=1, sort_keys=True))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
