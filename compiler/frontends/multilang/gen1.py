"""Generation-1 full pass for P9 (Belgium, Switzerland): every eligible provision file at the
pin (b1.eligible over run_bundle.pin_listing), in path order, cut into shards s00, s01, ... of
at most 2,000 source files. Each shard is a store bundle (manifest.json, tables/, blobs/) plus
stats.jsonl (one line per tree: id, nodes, provisions, stated, sha_ok, unparsed, references,
tree_id, and the adapter's own fields) and keys.jsonl (node keys from compiler.ids at the pin).
Shard numbering is per jurisdiction folder: OUT/be/s00.., OUT/ch/s00..

Run (nice 10, at most 8 processes):
  python3 -m compiler.frontends.multilang.gen1 --out DIR [--jur BE] [--procs 6] [--limit K]"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import time
from multiprocessing import get_context

from . import run_bundle as RB
from . import corpus as C
from . import b1

SHARD = 2000
OUT = "/data/lint/ast-store/glc-p9-lang/gen1"
_G = {}


def shards(paths, size=SHARD):
    paths = sorted(paths)
    return [paths[i:i + size] for i in range(0, len(paths), size)]


def tree_stats(b, stats, stated_rows):
    """Brief fields per tree from the bundle's own tables (not from the parse's counters)."""
    nodes, unparsed = {}, {}
    for n in b.rows("node"):
        t = n["tree_id"]
        nodes[t] = nodes.get(t, 0) + 1
        if n["kind"] in ("unparsed", "formula", "figure") or n.get("quality") in ("unread", "span_only"):
            unparsed[t] = unparsed.get(t, 0) + 1
    src_of = {}
    for t in b.rows("tree"):
        src_of[t["tree_id"]] = t.get("rendition")
    rend = {r["rendition_id"]: r for r in b.rows("rendition")}
    sha_ok = {}
    for tid, rid in src_of.items():
        r = rend.get(rid) or {}
        comps = r.get("components") or []
        sha_ok[tid] = bool(comps) and all(c in b.blobs and hashlib.sha256(b.blobs[c]).hexdigest() == c
                                          for c in comps)
    stated = {r["tree_id"]: r["count"] for r in stated_rows}
    refs = {}
    for r in b.rows("reference"):
        refs[r.get("tree_id")] = refs.get(r.get("tree_id"), 0) + 1
    out = []
    for s in sorted(stats, key=lambda s: s["path"]):
        t = s["tree_id"]
        out.append({**s, "id": s["path"], "nodes": nodes.get(t, 0), "stated": stated.get(t),
                    "sha_ok": sha_ok.get(t, False), "unparsed": unparsed.get(t, 0),
                    "references": refs.get(t, 0)})
    return out


def one_shard(arg):
    jur, k, paths, out = arg
    g = _G[jur]
    t0 = time.time()
    d = os.path.join(out, jur.lower(), "s%02d" % k)
    if os.path.exists(os.path.join(d, "stats.jsonl")):
        return {"jur": jur, "shard": k, "skipped": True}
    run = "gen1-p9-" + jur.lower()
    b, stats = RB.build(jur, paths, run, hist=g["hist"], pin=g["pin"], listing=g["listing"])
    acts = {g["act_of"][p] for p in paths if C.kind(jur, p) == "art"}
    rows_of = b1.read_readmes(jur, acts, g["listing"][1], g["hist"])
    rows, sc = b1.stated_counts(jur, b, rows_of, g["pin_paths"], g["act_of"])
    b.tables["stated_count"] = rows
    b.manifest["shard"] = {"index": k, "files": len(paths), "first": paths[0], "last": paths[-1],
                           "list_sha256": b1.list_hash(paths), "of_eligible": g["elig_hash"],
                           "eligible_n": g["elig_n"], "size": SHARD}
    b.manifest["ids"] = b1.IDS
    tmp = d + ".tmp"
    if os.path.exists(tmp):          # left by a stopped run; Bundle.save never removes files
        shutil.rmtree(tmp)
    b.save(tmp)
    st = tree_stats(b, stats, rows)
    b1._jl(os.path.join(tmp, "stats.jsonl"), st)
    nk = None
    if g.get("ids") is not None:
        k1 = b1.bind_keys(b, g["ids"])
        b1._jl(os.path.join(tmp, "keys.jsonl"), [{"node_key": x, **v} for x, v in sorted(k1.node.items())])
        nk = {"nodes": len(k1.node), "trees": len(k1.tree), "errors": k1.errors}
    summ = {"jur": jur, "shard": k, "files": len(paths), "trees": len(st), "routed": len(paths) - len(st),
            "nodes": sum(s["nodes"] for s in st), "provisions": sum(s["provisions"] for s in st),
            "suffixes": sum(s.get("suffixes", 0) for s in st), "stated_trees": sc["stated"],
            "text_trees": sc["text_trees_n"], "unlisted": sc["unlisted_n"],
            "sha_ok": sum(1 for s in st if s["sha_ok"]), "unparsed": sum(s["unparsed"] for s in st),
            "digest": b.digest(), "keys": nk, "seconds": round(time.time() - t0, 1)}
    b1._w(os.path.join(tmp, "shard.json"), json.dumps(summ, sort_keys=True))
    os.replace(tmp, d)
    return summ


def prepare(jur, ids):
    hist = RB.history(jur)
    pin = C.JUR[jur]["pin"]
    listing = RB.pin_listing(jur, hist, pin)
    files, readmes = listing
    emit, held = b1.eligible(jur, files)
    rdirs = frozenset(readmes)
    _G[jur] = {"hist": hist, "pin": pin, "listing": listing, "ids": ids,
               "act_of": {p: C.act_of(jur, p, rdirs) for _, p in files},
               "pin_paths": [p for _, p in files], "elig_hash": b1.list_hash(emit), "elig_n": len(emit)}
    return emit, held


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--jur", action="append", choices=sorted(C.JUR))
    ap.add_argument("--procs", type=int, default=6)
    ap.add_argument("--limit", type=int, default=0, help="first K shards per jurisdiction (trial)")
    ap.add_argument("--no-keys", action="store_true")
    ap.add_argument("--ids", default=os.environ.get("GLC_IDS", b1.RB.ROOT))  # compiler/ids of this checkout (main)
    a = ap.parse_args()
    ids = None if a.no_keys else b1._ids(a.ids)
    jobs = []
    for jur in a.jur or sorted(C.JUR):
        emit, held = prepare(jur, ids)
        d = os.path.join(a.out, jur.lower())
        os.makedirs(d, exist_ok=True)
        b1._w(os.path.join(d, "eligible.txt"), "".join(p + "\n" for p in emit))
        b1._jl(os.path.join(d, "held.jsonl"), held)
        sh = shards(emit)
        jobs += [(jur, k, p, a.out) for k, p in enumerate(sh)][:a.limit or None]
    t0 = time.time()
    res = []
    with get_context("fork").Pool(min(8, a.procs)) as pool:
        for r in pool.imap_unordered(one_shard, jobs):
            res.append(r)
            print(json.dumps(r, sort_keys=True)[:400], flush=True)
    res.sort(key=lambda r: (r["jur"], r["shard"]))
    b1._w(os.path.join(a.out, "run-%s.json" % time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())),
          json.dumps({"commit": RB._commit(), "ids": b1.IDS, "shards": res,
                      "seconds": round(time.time() - t0, 1)}, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
