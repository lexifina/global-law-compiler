"""Synthetic units and manifests for the build-store tests (no corpus is read)."""
import hashlib
import json
import os

from compiler.store import canonical_json, build_key

TABLES = ("nodes", "references", "versions", "effects")
SCHEMA = "1.0"
ADAPTER = "fixture-adapter/1"


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def unit_tables(unit, seed):
    return {t: (f"{unit}|{t}|{seed}\n".encode("utf-8")) * 40 for t in TABLES}


def unit_sources(unit, seed, n=3):
    return sorted(sha(f"{unit}|source|{i}|{seed}") for i in range(n))


def build_unit(store, unit, seed, licence="open"):
    """Write one unit's tables and source list; return its manifest record."""
    tree = store.put_tree(unit_tables(unit, seed))
    sources = unit_sources(unit, seed)
    source_list = store.put_blob(canonical_json(sources))
    snapshot = sha(f"{unit}|snapshot|{seed}")
    return {
        "source": {"kind": "snapshot", "id": snapshot},
        "adapter_version": ADAPTER,
        "build_key": build_key(snapshot, ADAPTER, SCHEMA),
        "tree": tree,
        "source_list": source_list,
        "licence": licence,
        "counts": {"nodes": 40, "sources": len(sources)},
    }


def registry_blob(rows):
    """A stand-in key registry in line form: one canonical JSON row and a line feed
    per key, so that a longer registry begins with every shorter one."""
    return b"".join(canonical_json({"seq": i + 1, "key": sha(f"provision|{i}")}) + b"\n"
                    for i in range(rows))


def registry_snapshot(store, rows):
    return store.put_blob(registry_blob(rows))


def make_manifest(store, release, units, registry_rows=5):
    """units: {unit name: seed} or {unit name: ready record}."""
    recs = {u: (v if isinstance(v, dict) else build_unit(store, u, v)) for u, v in units.items()}
    classes = {}
    for r in recs.values():
        classes[r["licence"]] = classes.get(r["licence"], 0) + 1
    return {
        "manifest_version": 1,
        "release": release,
        "schema_version": SCHEMA,
        "compiler_version": "0" * 40,
        "resolver_version": "fixture-resolver/1",
        "identity": {
            "contract_version": "fixture-contract/1",
            "resolver_version": "fixture-resolver/1",
            "hash_encoding": "fixture-encoding/1",
            "registry_snapshot": registry_snapshot(store, registry_rows),
            "registry_rows": registry_rows,
        },
        "rights_policy": "unknown rights count as closed",
        "overlay_digest": None,
        "licence_summary": {"units_by_licence": classes, "unknown_counted_as_closed": 0},
        "validation": {"units": len(recs), "hard_failures": 0},
        "cut": {"units": len(recs), "eligible_files": 3 * len(recs), "exclusions": [],
                "overlap_with_national_cases": 0},
        "units": recs,
    }


def release(store, release_id, units, promote=True, registry_rows=5):
    """Stage, sign off and (by default) promote a synthetic release."""
    m = make_manifest(store, release_id, units, registry_rows)
    store.stage_release(m)
    store.sign_off(release_id, role="fixture-verifier", statement="synthetic fixture")
    if promote:
        store.promote(release_id)
    return m


def listing(path):
    """Every entry below `path` with its size, time and mode (links are not followed)."""
    out = {}
    for base, dirs, files in os.walk(path):
        for name in dirs + files:
            p = os.path.join(base, name)
            st = os.lstat(p)
            out[p] = (st.st_size, st.st_mtime_ns, st.st_mode)
    return out


def tombstone(sha, text_retained=True):
    """A withdrawal record for one source file, in the form the store accepts."""
    return {"source_sha256": sha, "document": "fixture-court/doc-1", "reason": "publisher_removed",
            "reason_raw": "listed as removed", "on": "2026-11-13", "observed_at": "2026-12-15T00:00:00Z",
            "date_basis": "publisher", "text_retained": text_retained}


# ---- a hash-chained key registry, in the form the verifier's fixture uses -----------
def make_chain(bodies):
    """Registry rows as a hash chain: row i carries seq i and the SHA-256 of the previous
    row's hash followed by its own compact JSON (taken before the hash field is added)."""
    lines, prev = [], ""
    for i, body in enumerate(bodies, 1):
        row = dict(body, seq=i)
        text = json.dumps(row, sort_keys=True, separators=(",", ":"))
        row["hash"] = prev = hashlib.sha256((prev + text).encode()).hexdigest()
        lines.append(json.dumps(row, sort_keys=True) + "\n")
    return "".join(lines).encode()


def chain_rows(blob):
    return [json.loads(line) for line in bytes(blob).decode().splitlines() if line.strip()]


def chain_ok(blob):
    """Every row has its place number and the hash that its chain position requires."""
    prev = ""
    try:
        for i, row in enumerate(chain_rows(blob), 1):
            body = {k: v for k, v in row.items() if k != "hash"}
            text = json.dumps(body, sort_keys=True, separators=(",", ":"))
            if row["seq"] != i or row["hash"] != hashlib.sha256((prev + text).encode()).hexdigest():
                return False
            prev = row["hash"]
    except (ValueError, KeyError, TypeError, AttributeError):
        return False
    return True


def chain_successor(prev_blob, new_blob):
    """(prev, new) -> bool, never raising: both chains are intact and the new one
    begins with the old one."""
    return (chain_ok(prev_blob) and chain_ok(new_blob)
            and bytes(new_blob).startswith(bytes(prev_blob)))


def chain_head(blob):
    """The hash field of the last row; None for an empty registry."""
    rows = chain_rows(blob)
    return rows[-1]["hash"] if rows else None


BODIES = [{"provision_key": "p:fx-%04d" % i, "expression": "e1"} for i in range(1, 5)]
PREV = make_chain(BODIES[:2])
NEXT = make_chain(BODIES[:3])
FULL = make_chain(BODIES)
FORK = make_chain([dict(BODIES[0], expression="e9")] + BODIES[1:3])


def chain_manifest(store, release, units, blob, **identity):
    """A manifest pinned to a chained registry snapshot, with the identity pins of the
    verifier's fixture. Keyword fields replace identity fields; None drops a field."""
    m = make_manifest(store, release, units)
    m["resolver_version"] = "resolver/1"
    idr = {"contract_version": "identity/1", "resolver_version": "resolver/1",
           "hash_encoding": "glc-hash/1", "unicode_version": "15.0.0",
           "registry_snapshot": store.put_blob(blob), "registry_rows": blob.count(b"\n")}
    if "registry_head" not in identity:
        idr["registry_head"] = chain_head(blob)
    idr.update(identity)
    m["identity"] = {k: v for k, v in idr.items() if v is not None}
    return m


def chain_release(store, release_id, units, blob, promote=True, successor=chain_successor,
                  **identity):
    """Stage, sign off and (by default) promote a release pinned to a chained registry."""
    m = chain_manifest(store, release_id, units, blob, **identity)
    store.stage_release(m, successor=successor)
    store.sign_off(release_id, role="fixture-verifier", statement="synthetic fixture")
    if promote:
        store.promote(release_id, successor=successor)
    return m
