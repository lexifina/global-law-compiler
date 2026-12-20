"""Measure, read only, a layout lane's emitted trees on non-Latin units: for every provision and
division node, does the lane carry a printed label (label_source == "text"), and does
hook.designation read one from the first line of the node's own text (segment in the blob).
No gold here: this is a read rate, not an exactness figure.

  python -m scripts.measure [--potential] <lane gen dir> <coverage.tsv> <out.json> [max trees per unit]"""
from __future__ import annotations

import collections
import csv
import json
import os
import sys

from . import hook

KINDS = ("provision", "division")


def first_line(blobdir, seg, cache):
    sha, a, b = seg[0], seg[1], seg[2]
    if sha not in cache:
        p = os.path.join(blobdir, sha)
        cache.clear() if len(cache) > 64 else None
        cache[sha] = open(p, "rb").read() if os.path.exists(p) else None
    raw = cache[sha]
    if raw is None:
        return None
    t = raw[a:min(b, a + 400)].decode("utf-8", "replace").lstrip()
    return t.split("\n", 1)[0]


def shard(sdir, cov, cap, acc, seen):
    trees = {}                     # tree_id -> unit, from the instrument rows
    rows = []
    for l in open(os.path.join(sdir, "tables", "node.jsonl"), encoding="utf-8"):
        d = json.loads(l)
        if d["kind"] == "instrument":
            ext = d.get("ext") or {}
            u = ext.get("unit") if isinstance(ext, dict) else None
            if u in cov and seen[u] < cap:
                trees[d["tree_id"]] = u
                seen[u] += 1
        elif d["kind"] in KINDS:
            rows.append(d)
    cache = {}
    for d in rows:
        u = trees.get(d["tree_id"])
        if u is None:
            continue
        gid = cov[u]["grammar"]
        gid = hook.grammar_for(cov[u]["languages"].split(","), u) if gid == "per-file" else gid
        segs = d["segments"] if isinstance(d["segments"], list) else json.loads(d["segments"].replace("None", "null").replace("'", '"'))
        line = first_line(os.path.join(sdir, "blobs"), segs[0], cache) if segs else None
        lab = hook.designation(gid if gid != "none" else None, line or "")
        a = acc[(cov[u]["script"], d["kind"])]
        a["nodes"] += 1
        a["lane_text"] += d.get("label_source") == "text"
        a["hook_read"] += lab is not None
        a["both"] += (lab is not None) and d.get("label_source") == "text"
        a["units"].add(u)


def main(gen, covp, outp, cap=200):
    cov = {r["unit"]: r for r in csv.DictReader(open(covp, encoding="utf-8"), delimiter="\t")}
    acc = collections.defaultdict(lambda: {"nodes": 0, "lane_text": 0, "hook_read": 0, "both": 0, "units": set()})
    seen = collections.Counter()
    for s in sorted(x for x in os.listdir(gen) if x.startswith("s") and os.path.isdir(os.path.join(gen, x, "tables"))):
        if all(os.path.exists(os.path.join(gen, s, *p)) for p in (("manifest.json",), ("tables", "node.jsonl"))):
            shard(os.path.join(gen, s), cov, cap, acc, seen)
    out = {"%s/%s" % k: dict(v, units=len(v["units"])) for k, v in sorted(acc.items())}
    json.dump({"gen": gen, "cap_trees_per_unit": cap, "rows": out}, open(outp, "w"), indent=1)
    for k, v in out.items():
        print(k, v)




def potential(gen, covp, outp, cap=200):
    """Per script: lane provisions per tree against provision designations hook.designation reads
    on the lines of the same source blob (front matter skipped). Read only."""
    cov = {r["unit"]: r for r in csv.DictReader(open(covp, encoding="utf-8"), delimiter="\t")}
    acc = collections.defaultdict(lambda: {"trees": 0, "lane_prov": 0, "lane_text": 0, "hook_prov": 0,
                                           "trees_hook_gt1": 0, "units": set()})
    seen = collections.Counter()
    for s in sorted(x for x in os.listdir(gen) if x.startswith("s")):
        sd = os.path.join(gen, s)
        if not all(os.path.exists(os.path.join(sd, *p)) for p in (("manifest.json",), ("tables", "node.jsonl"))):
            continue
        tr = {}
        for l in open(os.path.join(sd, "tables", "node.jsonl"), encoding="utf-8"):
            d = json.loads(l)
            if d["kind"] == "instrument":
                ext = d.get("ext") or {}
                u = ext.get("unit") if isinstance(ext, dict) else None
                if u in cov and seen[u] < cap:
                    seen[u] += 1
                    tr[d["tree_id"]] = [u, d["segments"][0][0] if d.get("segments") else None, 0, 0]
            elif d["kind"] == "provision" and d["tree_id"] in tr:
                tr[d["tree_id"]][2] += 1
                tr[d["tree_id"]][3] += d.get("label_source") == "text"
        for u, sha, n, nt in tr.values():
            gid = cov[u]["grammar"]
            p = os.path.join(sd, "blobs", sha or "-")
            txt = open(p, "rb").read().decode("utf-8", "replace") if sha and os.path.exists(p) else ""
            if txt.startswith("---"):
                e = txt.find("\n---", 3)
                txt = txt[e + 4:] if e > 0 else txt
            k = 0
            for line in txt.splitlines():
                g = hook.grammar_for(cov[u]["languages"].split(","), u, sample=line) if gid == "per-file" else gid
                lab = hook.designation(None if g in ("none", None) else g, line) if line.strip() else None
                k += lab is not None and lab.kind == "provision"
            a = acc[cov[u]["script"]]
            a["trees"] += 1; a["lane_prov"] += n; a["lane_text"] += nt; a["hook_prov"] += k
            a["trees_hook_gt1"] += k > 1; a["units"].add(u)
    out = {k: dict(v, units=len(v["units"])) for k, v in sorted(acc.items())}
    json.dump({"gen": gen, "cap_trees_per_unit": cap, "potential": out}, open(outp, "w"), indent=1)
    for k, v in out.items():
        print(k, v)


if __name__ == "__main__":
    fn = potential if "--potential" in sys.argv else main
    a = [x for x in sys.argv[1:] if x != "--potential"]
    fn(a[0], a[1], a[2], int(a[3]) if len(a) > 3 else 200)
