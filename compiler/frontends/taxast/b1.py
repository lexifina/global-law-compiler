"""B1 sample for the tax-tree profile: seeded draw of 2,000 eligible imported trees, built at one commit.

Nothing is parsed: the sample's rows are cut from an import run (run.py) in file order and landed by
bundle.build.  python -m compiler.frontends.taxast.b1 <snap> <rundir> <b1dir> --commit <sha> [--seed N]
writes <b1dir>/input_run (the sample's run rows), <b1dir>/sample/sNN, <b1dir>/sources.jsonl,
<b1dir>/eligible.txt, <b1dir>/sample.txt and, last, <b1dir>/bundle.json (the baseline reader's fields:
branch, commit, harness, identity, eligible, seed, sample, store, source_map).
"""
import gzip
import hashlib
import io
import json
import os
import random
import shutil
import sys

from . import bundle

SAMPLE_N = 2000


def eligible_ids(rundir):
    out = []
    for x in open(os.path.join(rundir, "trees.jsonl"), encoding="utf-8"):
        r = json.loads(x)
        if r["status"] == "imported" and r.get("eligible") is True:
            out.append(r["file"])
    assert len(out) == len(set(out))
    return sorted(out)


def draw(eligible, seed):
    return random.Random(seed).sample(eligible, SAMPLE_N) if len(eligible) > SAMPLE_N else list(eligible)


def cut_run(rundir, keep, out):
    """Copy the run lines of the kept files byte for byte, in the run's own order (rows carry
    upstream objects whose key order the byte-exact export needs, so nothing is re-serialised)."""
    os.makedirs(out)
    keep = set(keep)
    lines = open(os.path.join(rundir, "trees.jsonl"), encoding="utf-8").read().splitlines(True)
    recs = [json.loads(x) for x in lines]
    nl = gzip.open(os.path.join(rundir, "nodes.jsonl.gz"), "rt", encoding="utf-8")
    buf = []

    def runs():
        cur = None
        for x in nl:
            r = json.loads(x)
            if r.get("path") == [] and r.get("parent_key") is None:
                if cur is not None:
                    yield cur
                cur = []
            cur.append(x)
        if cur is not None:
            yield cur
    it = runs()
    with open(os.path.join(out, "trees.jsonl"), "w", encoding="utf-8") as ft, \
            io.TextIOWrapper(gzip.GzipFile(os.path.join(out, "nodes.jsonl.gz"), "wb", compresslevel=6, mtime=0),
                             encoding="utf-8") as fn:
        for x, r in zip(lines, recs):
            rows = next(it) if r["status"] == "imported" else None
            if r["file"] in keep:
                ft.write(x)
                for row in rows or ():
                    fn.write(row)
    assert next(it, None) is None
    for name in ("ids.jsonl", "quarantine.jsonl"):
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            for x in open(os.path.join(rundir, name), encoding="utf-8"):
                if json.loads(x)["file"] in keep:
                    f.write(x)
    shutil.copyfile(os.path.join(rundir, "summary.json"), os.path.join(out, "summary.json"))


def built_provisions(cutdir):
    """Core rows of kind provision per built tree, counted in the persisted nodes of the cut run.
    Node rows carry no tree key: trees follow the run order of the imported lines of trees.jsonl."""
    p = os.path.join(cutdir, "nodes.jsonl.gz")
    if not os.path.exists(p):
        return None
    keys = [r["tree_key"] for r in (json.loads(x) for x in open(os.path.join(cutdir, "trees.jsonl"), encoding="utf-8"))
            if r.get("status", "imported") == "imported"]
    counts = []
    with gzip.open(p, "rt", encoding="utf-8") as f:
        for x in f:
            r = json.loads(x)
            if r.get("path") == [] and r.get("parent_key") is None:
                counts.append(0)
            elif r.get("kind") == "provision":
                counts[-1] += 1
    assert len(counts) == len(keys), "node runs and imported trees differ in number"
    return dict(zip(keys, counts))


def source_rows(snap, cutdir, index_dir, per_shard):
    """One row per sampled file. stated_provisions is the upstream declared section count
    (stats.sections, FORMAT.md); a section is the only taxast/1 kind the profile maps to a core
    provision. The all-node count is kept apart as a fidelity witness (upstream_nodes, built_nodes)."""
    recs = [json.loads(x) for x in open(os.path.join(cutdir, "trees.jsonl"), encoding="utf-8")]
    built = built_provisions(cutdir)
    rows = []
    for i, r in enumerate(recs):
        p = os.path.join(snap, "ast", r["file"])
        raw = open(p, "rb").read()
        d = json.loads(raw)
        st = d.get("stats") or {}
        nodes = d.get("nodes") or []
        sections = sum(1 for n in nodes if n.get("kind") == "section")
        declared = st.get("sections")
        bp = None if built is None else built.get(r["tree_key"])
        # the source of a tree is the held source file it reads (its text rows name that hash); the
        # upstream tree file stays apart as upstream_sha256 / upstream_path
        hp = os.path.abspath(os.path.join(snap, r["source"])) if r.get("source") else None
        hsha = r.get("source_sha256") or (hashlib.sha256(open(hp, "rb").read()).hexdigest() if hp else None)
        rows.append({"id": r["file"], "tree_id": r["tree_key"], "source_sha256": hsha, "path": hp,
                     "upstream_sha256": hashlib.sha256(raw).hexdigest(), "upstream_path": os.path.abspath(p),
                     "upstream": "tax/" + r["file"],
                     "held_source": r.get("source"), "shard": "%s/s%02d" % (index_dir, i // per_shard),
                     "stated_provisions": declared if declared is not None else sections,
                     "stated_basis": "stats.sections" if declared is not None else "unknown:no stats.sections",
                     "count_basis": "taxast/1 nodes of kind section (profile: section -> provision)",
                     "upstream_sections": sections,
                     "declared_equal": None if declared is None else declared == sections,
                     "built_provisions": bp,
                     "count_equal": None if bp is None else bp == (declared if declared is not None else sections),
                     "upstream_stats": st, "upstream_nodes": len(nodes), "built_nodes": r.get("nodes"),
                     "built_rows": r.get("rows"), "nodes_equal": len(nodes) == r.get("nodes")})
    return rows


def bundle_fields(branch, commit, harness, identity, eligible, seed, sample, store):
    """The fields the baseline reader requires; pins are full 40-hex commits."""
    for k, v in (("commit", commit), ("harness", harness), ("identity", identity)):
        assert isinstance(v, str) and len(v) == 40 and not set(v) - set("0123456789abcdef"), k
    assert sorted(sample) == sorted(draw(eligible, seed)) and len(set(store)) == len(store) > 0
    return {"branch": branch, "commit": commit, "harness": harness, "identity": identity,
            "eligible": sorted(eligible), "seed": seed, "sample": list(sample), "store": list(store),
            "source_map": "sources.jsonl"}


def write_bundle(b1dir, fields, counts):
    """bundle.json written last, after every shard and the source map are in place."""
    man = dict(fields, bundle="B1", job=fields["branch"], profile="taxast/1", counts=counts,
               sample_method="random.Random(seed).sample(sorted(eligible), %d)" % SAMPLE_N,
               files_sha256={n: hashlib.sha256(open(os.path.join(b1dir, n), "rb").read()).hexdigest()
                             for n in ("sources.jsonl", "eligible.txt", "sample.txt")})
    tmp = os.path.join(b1dir, "bundle.json.tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(man, f, indent=1, sort_keys=True, ensure_ascii=False)
    os.replace(tmp, os.path.join(b1dir, "bundle.json"))
    return man


def main(argv):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("snap")
    ap.add_argument("rundir")
    ap.add_argument("b1dir")
    ap.add_argument("--commit", required=True)
    ap.add_argument("--seed", type=int, default=20261216)
    ap.add_argument("--per-shard", type=int, default=250)
    ap.add_argument("--harness", required=True)
    ap.add_argument("--identity", required=True)
    ap.add_argument("--branch", default="glc-p7-tax")
    a = ap.parse_args(argv)
    assert not os.path.exists(a.b1dir), "write only to a fresh output directory"
    os.makedirs(a.b1dir)
    el = eligible_ids(a.rundir)
    sm = draw(el, a.seed)
    for name, lst in (("eligible.txt", el), ("sample.txt", sm)):
        open(os.path.join(a.b1dir, name), "w", encoding="utf-8").write("".join(x + "\n" for x in lst))
    cut = os.path.join(a.b1dir, "input_run")
    cut_run(a.rundir, sm, cut)
    os.makedirs(os.path.join(a.b1dir, "sample"))
    idx = bundle.build(a.snap, cut, os.path.join(a.b1dir, "sample"), a.commit, per_shard=a.per_shard,
                       run="run-p7-tax-b1")
    src = source_rows(a.snap, cut, "sample", a.per_shard)
    with open(os.path.join(a.b1dir, "sources.jsonl"), "w", encoding="utf-8") as f:
        for r in src:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
    json.dump({"eligible": len(el), "sample": len(sm), "index": idx}, open(os.path.join(a.b1dir, "index.json"), "w"),
              indent=1, sort_keys=True)
    counts = {"eligible": len(el), "sample": len(sm), "shards": len(idx),
              "count_equal": sum(r["count_equal"] is True for r in src),
              "stated_provisions": sum(r["stated_provisions"] for r in src),
              "built_provisions": sum(r["built_provisions"] or 0 for r in src)}
    write_bundle(a.b1dir, bundle_fields(a.branch, a.commit, a.harness, a.identity, el, a.seed, sm,
                                        ["sample/" + x["shard"] for x in idx]), counts)
    print(json.dumps({"eligible": len(el), "sample": len(sm), "shards": len(idx),
                      "count_equal": sum(r["count_equal"] is True for r in src),
                      "declared_equal": sum(r["declared_equal"] is True for r in src),
                      "stated_unknown": sum(r["stated_basis"] != "stats.sections" for r in src),
                      "nodes_equal": sum(r["nodes_equal"] for r in src),
                      "stated_provisions": sum(r["stated_provisions"] for r in src),
                      "built_provisions": sum(r["built_provisions"] or 0 for r in src)}))


if __name__ == "__main__":
    main(sys.argv[1:])
