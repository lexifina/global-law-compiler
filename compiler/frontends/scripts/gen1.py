"""Generation-1 full pass for the non-Latin script collections (board item glc-f-scripts).

Every eligible id of b1 (b1.units over coverage.matrix, units claimed by another job dropped,
b1.eligible: id = unit TAB file, sorted) is cut in path order into shards s00, s01, ... of at
most 2,000 source files. Each shard is read and routed exactly as the B1 sample (b1.draw with no
sampling: not held, tax profile or not UTF-8 gives a held row and no tree), built with b1.build at
the frozen git head and written as a store bundle (manifest.json, tables/, blobs/) plus:
  stats.jsonl  one line per tree: id, nodes, provisions, stated, sha_ok, unparsed, references,
               tree_id and the adapter fields (grammar, unit, carried, ...);
  keys.jsonl   node keys from compiler.ids at the pin (b1.bind_keys);
  held.jsonl   ids of the shard that got no tree, with the reason;
  shard.json   the shard summary (files, trees, held, nodes, provisions, digest, seconds).
A shard is written to <dir>.tmp and renamed into place; a shard whose stats.jsonl exists is
skipped, so a run can be resumed. OUT gets eligible.txt.gz, unit_gaps.jsonl and run-<time>.json.

Run (nice 10; at most 8 processes by day, 16 at night):
  nice -n 10 /data/lint/venv/bin/python -m compiler.frontends.scripts.gen1 --out DIR [--procs 8] [--limit K]
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import shutil
import time
from multiprocessing import get_context

from . import b1

SHARD = 2000
OUT = "/data/lint/ast-store/glc-f-scripts/gen1"
_G = {}


def shards(paths, size=SHARD):
    paths = sorted(paths)
    return [paths[i:i + size] for i in range(0, len(paths), size)]


def max_procs(hour=None):
    """Owner limit for parse workers: 8 between 06:00 and 22:00 UTC, 16 at night."""
    h = time.gmtime().tm_hour if hour is None else hour
    return 8 if 6 <= h < 22 else 16


def read_all(paths, umap, tax):
    """b1.draw with no sampling: every id of the list is read and routed."""
    keep, held, _ = b1.draw(paths, umap, tax, n=len(paths) + 1)
    return keep, held


def tree_stats(b, stats):
    """Brief fields per tree, counted from the bundle tables."""
    nodes, unparsed, provs = {}, {}, {}
    for n in b.rows("node"):
        t = n["tree_id"]
        nodes[t] = nodes.get(t, 0) + 1
        if n["kind"] in ("unparsed", "formula", "figure") or n.get("quality") in ("unread", "span_only"):
            unparsed[t] = unparsed.get(t, 0) + 1
        if n["kind"] == "provision":
            provs[t] = provs.get(t, 0) + 1
    rend = {r["rendition_id"]: r for r in b.rows("rendition")}
    text = {r["text_sha256"]: r for r in b.rows("text")}
    sha_ok = {}
    for t in b.rows("tree"):
        r = rend.get(t.get("rendition")) or {}
        th = r.get("text")
        tx = text.get(th) or {}
        blob = b.blobs.get(th) if th else None
        sha_ok[t["tree_id"]] = (blob is not None and hashlib.sha256(blob).hexdigest() == th
                                and bool(tx.get("source_sha256")))
    refs = {}
    for r in b.rows("reference"):
        refs[r.get("tree_id")] = refs.get(r.get("tree_id"), 0) + 1
    out = []
    for s in sorted(stats, key=lambda s: s["id"]):
        t = s["tree_id"]
        out.append({**s, "nodes": nodes.get(t, 0), "provisions_nodes": provs.get(t, 0),
                    "stated": s.get("stated"), "sha_ok": sha_ok.get(t, False),
                    "unparsed": unparsed.get(t, 0), "references": refs.get(t, 0)})
    return out


def one_shard(arg):
    k, paths, out = arg
    g = _G
    t0 = time.time()
    d = os.path.join(out, "s%02d" % k)
    if os.path.exists(os.path.join(d, "stats.jsonl")):
        return {"shard": k, "skipped": True}
    keep, held = read_all(paths, g["umap"], g["tax"])
    b, stats = b1.build(keep, g["head"])
    b.manifest["run"] = "gen1-scripts"
    b.manifest["shard"] = {"index": k, "files": len(paths), "first": paths[0], "last": paths[-1],
                           "list_sha256": b1.list_hash(paths), "of_eligible": g["elig_hash"],
                           "eligible_n": g["elig_n"], "size": SHARD}
    b.manifest["ids"] = b1.IDS
    tmp = d + ".tmp"
    if os.path.exists(tmp):  # an earlier run stopped while writing: none of its files may enter this shard
        shutil.rmtree(tmp)
    os.makedirs(tmp)
    b.save(tmp)
    st = tree_stats(b, stats)
    _jl(os.path.join(tmp, "stats.jsonl"), st)
    _jl(os.path.join(tmp, "held.jsonl"), held)
    nk = None
    if g.get("ids") is not None:
        k1 = b1.bind_keys(b, g["ids"])
        _jl(os.path.join(tmp, "keys.jsonl"), [{"node_key": x, **v} for x, v in sorted(k1.node.items())])
        nk = {"nodes": len(k1.node), "trees": len(k1.tree), "errors": k1.errors}
    summ = {"shard": k, "files": len(paths), "trees": len(st), "held": len(held),
            "nodes": sum(s["nodes"] for s in st), "provisions": sum(s["provisions"] for s in st),
            "stated_trees": sum(1 for s in st if (s.get("stated") or 0) > 0),
            "stated_equal": sum(1 for s in st if (s.get("stated") or 0) > 0 and s["provisions"] == s["stated"]),
            "sha_ok": sum(1 for s in st if s["sha_ok"]), "unparsed": sum(s["unparsed"] for s in st),
            "commit": g["head"], "digest": b.digest(), "keys": nk, "seconds": round(time.time() - t0, 1)}
    b1._w(os.path.join(tmp, "shard.json"), json.dumps(summ, sort_keys=True, default=str))
    if os.path.exists(d):  # an earlier run stopped before stats.jsonl: replace it whole
        os.replace(d, d + ".old")
        shutil.rmtree(d + ".old")
    os.replace(tmp, d)
    return summ


def _init(g, ids_root):
    _G.update(g, ids=b1._ids(ids_root) if ids_root else None)


def _jl(path, rows):
    b1._w(path, "".join(json.dumps(r, sort_keys=True, ensure_ascii=False, default=str) + "\n" for r in rows))


# Units another job already parses in full; a source file is never parsed twice.
OWNED = {"n:jp": "glc-p5-jp"}


def prepare(ids, head, units=None):
    """Eligible ids as b1.main computes them, minus OWNED units, and the per-unit map the workers read."""
    claims, claim_shas = b1.claimed()
    claims = {**OWNED, **claims}
    us, cgaps = b1.drop_claimed(b1.units() if units is None else units, claims)
    paths, gaps = b1.eligible(us)
    _G.update(umap={u: (gid, root, idx, rec) for u, gid, root, idx, rec in us}, tax=b1.tax_shas(),
              ids=ids, head=head, elig_hash=b1.list_hash(paths), elig_n=len(paths))
    return paths, cgaps + gaps, claim_shas


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--procs", type=int, default=8)
    ap.add_argument("--limit", type=int, default=0, help="first K shards only (trial)")
    ap.add_argument("--only", type=int, action="append", help="build only shard index K (repeatable)")
    ap.add_argument("--no-keys", action="store_true")
    ap.add_argument("--ids", default=b1.idkeys.ROOT_DIR)
    a = ap.parse_args(argv)
    head = b1.git_head(b1.ROOT)
    dirty = b1.git_dirty(b1.ROOT)
    ids = None if a.no_keys else b1._ids(a.ids)
    paths, gaps, claim_shas = prepare(ids, head)
    os.makedirs(a.out, exist_ok=True)
    b1._w(os.path.join(a.out, "eligible.txt.gz"),
          gzip.compress("".join(p + "\n" for p in paths).encode("utf-8"), mtime=0))
    _jl(os.path.join(a.out, "unit_gaps.jsonl"), gaps)
    jobs = [(k, p, a.out) for k, p in enumerate(shards(paths))]
    if a.only:
        jobs = [j for j in jobs if j[0] in set(a.only)]
    jobs = jobs[:a.limit or None]
    procs = max(1, min(a.procs, max_procs(), len(jobs) or 1))
    t0 = time.time()
    res = []
    def note(r):
        res.append(r)
        print(json.dumps(r, sort_keys=True, default=str)[:400], flush=True)
    if procs == 1:
        for j in jobs:
            note(one_shard(j))
    else:
        # forkserver: the parent holds pyarrow threads, and a fork of a threaded process can hang
        g = {k: v for k, v in _G.items() if k != "ids"}
        with get_context("forkserver").Pool(procs, initializer=_init, initargs=(g, None if a.no_keys else a.ids)) as pool:
            for r in pool.imap_unordered(one_shard, jobs):
                note(r)
    res.sort(key=lambda r: r["shard"])
    run = {"job": "glc-f-scripts", "parser": b1.PARSER, "commit": head, "worktree_clean": not dirty,
           "ids": b1.IDS, "eligible_n": len(paths), "eligible_sha256": b1.list_hash(paths),
           "eligible_claims": claim_shas, "unit_gaps": len(gaps), "shards_total": len(shards(paths)),
           "procs": procs, "shards": res, "seconds": round(time.time() - t0, 1)}
    b1._w(os.path.join(a.out, "run-%s.json" % time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())),
          json.dumps(run, indent=1, sort_keys=True, default=str))
    return run


if __name__ == "__main__":
    main()
