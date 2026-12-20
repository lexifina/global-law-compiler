"""Source map of a sample build: one row per sampled act, whatever its route.

A build folder holds <shard>/{stats.jsonl, member_map.jsonl, tables/} and, for acts whose
tree is kept aside, <shard>/held/{manifest.json, tables/, blobs/}. The harness
(compiler/tests/glcv/baseline.py) binds a sampled id to its tree through this map, so an
act without a row has no tree there. Each act of stats.jsonl gets one row: the store that
holds its tree and its first member in reading order. The member map carries every other
member (position, duplicate index, raw hash), so the map stays reversible.

    python -m compiler.frontends.repo_prov.bundle_map <build> --shard sample/s00 \
        --basis "<what the stated count is>" --out <build>/sources.jsonl \
        [--rerun <build>/rerun] [--entries <file for the bundle.json entries>]
"""
import argparse
import hashlib
import json
import os
import sys
from collections import defaultdict

ROUTE_STORE = {"emit": "", "held": "held"}
FIELDS = ("id", "unit", "route", "shard", "tree_id", "source_sha256", "path", "acquisition", "position",
          "duplicate_index", "file", "members", "stated_provisions", "count_basis")


def _rows(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def _sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for part in iter(lambda: f.read(1 << 20), b""):
            h.update(part)
    return h.hexdigest()


def read_build(build, shard):
    """Stats rows, members by id in reading order, and per route its store (acquisitions, tree ids)."""
    top = os.path.join(build, shard)
    stats = _rows(os.path.join(top, "stats.jsonl"))
    members = defaultdict(list)
    for m in _rows(os.path.join(top, "member_map.jsonl")):
        members[m["id"]].append(m)
    for ms in members.values():
        ms.sort(key=lambda m: m["position"])
    stores = {}
    for route, sub in ROUTE_STORE.items():
        d = os.path.join(top, sub) if sub else top
        if os.path.isfile(os.path.join(d, "tables", "tree.jsonl")):
            stores[route] = dict(
                shard=shard + "/" + sub if sub else shard,
                acq={a["acquisition_id"]: a for a in _rows(os.path.join(d, "tables", "acquisition.jsonl"))},
                trees={t["tree_id"] for t in _rows(os.path.join(d, "tables", "tree.jsonl"))})
    return stats, members, stores


def map_rows(stats, members, stores, basis):
    """One row per stats row; ValueError naming every act that cannot be bound (no partial map)."""
    out, bad, seen = [], [], defaultdict(int)
    for r in stats:
        i, st, ms = r["id"], stores.get(r.get("route")), members.get(r["id"]) or []
        if st is None:
            bad.append("%s: route %r has no store" % (i, r.get("route")))
            continue
        if not ms or [m["position"] for m in ms] != list(range(1, len(ms) + 1)):
            bad.append("%s: member positions are not 1..n" % i)
            continue
        m = ms[0]
        a = st["acq"].get(m["acquisition"]) or {}
        src = a.get("retrieved_from") or ""
        if not r.get("tree_id") or r["tree_id"] not in st["trees"]:
            bad.append("%s: tree %s is not in store %s" % (i, r.get("tree_id"), st["shard"]))
        elif any(x["tree_id"] != r["tree_id"] or x["route"] != r["route"] for x in ms):
            bad.append("%s: a member names another tree or route" % i)
        elif a.get("source_sha256") != m["source_sha256"] or not src.startswith("file:/"):
            bad.append("%s: first member has no acquisition row with its hash and a file address" % i)
        else:
            seen[r["tree_id"]] += 1
            out.append(dict(id=i, unit=r["unit"], route=r["route"], shard=st["shard"], tree_id=r["tree_id"],
                            source_sha256=m["source_sha256"], path=src[5:], acquisition=m["acquisition"],
                            position=m["position"], duplicate_index=m["duplicate_index"], file=m["file"],
                            members=len(ms), stated_provisions=r.get("stated"),
                            count_basis=r.get("stated_basis", basis)))
    bad += ["tree %s is mapped %d times" % (t, n) for t, n in seen.items() if n > 1]
    bad += ["%s: field %s is empty" % (row["id"], k) for row in out for k in FIELDS
            if row[k] is None and k != "stated_provisions"]
    if bad:
        raise ValueError("%d acts cannot be bound: %s" % (len(bad), "; ".join(bad[:10])))
    return out


def held_entries(rows, members):
    """Per held act: its store, tree and the files whose bytes repeat an earlier position."""
    out = []
    for r in rows:
        if r["route"] != "held":
            continue
        first, same = {}, []
        for m in members[r["id"]]:
            if m["source_sha256"] in first:
                same.append("%s=%s" % (m["file"], first[m["source_sha256"]]))
            else:
                first[m["source_sha256"]] = m["file"]
        out.append(dict(id=r["id"], route="held", shard=r["shard"], tree_id=r["tree_id"],
                        held=dict(members=r["members"], distinct_bytes=len(first), files=same)))
    return out


def bundle_entries(build, shard, rows, members, source_map, rerun=None):
    """The bundle.json entries that follow from the map: every store, the routes, both member maps."""
    routes = defaultdict(int)
    for r in rows:
        routes[r["route"]] += 1
    maps = [os.path.join(shard, "member_map.jsonl")]
    if rerun:
        maps.append(os.path.join(os.path.relpath(rerun, build), shard, "member_map.jsonl"))
    return dict(
        store=sorted({r["shard"] for r in rows}), routes=dict(routes), source_map=os.path.relpath(source_map, build),
        source_map_info=dict(sha256=_sha(source_map), rows=len(rows), fields=list(FIELDS),
                             note="one row per sampled act; the row names the store of its tree and its first "
                                  "member in reading order; every member is in member_map"),
        member_map=[dict(file=p, sha256=_sha(os.path.join(build, p)),
                         rows=sum(1 for _ in open(os.path.join(build, p), "rb"))) for p in maps],
        held=held_entries(rows, members))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("build"); ap.add_argument("--shard", default="sample/s00")
    ap.add_argument("--basis", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--rerun"); ap.add_argument("--entries")
    a = ap.parse_args(argv)
    stats, members, stores = read_build(a.build, a.shard)
    rows = map_rows(stats, members, stores, a.basis)
    with open(a.out + ".part", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
    os.replace(a.out + ".part", a.out)
    ent = bundle_entries(a.build, a.shard, rows, members, a.out, a.rerun)
    if a.entries:
        with open(a.entries + ".part", "w", encoding="utf-8") as f:
            json.dump(ent, f, ensure_ascii=False, indent=1)
        os.replace(a.entries + ".part", a.entries)
    print("rows %d routes %s stores %s held %d" % (len(rows), ent["routes"], ent["store"], len(ent["held"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
