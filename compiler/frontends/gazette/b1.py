"""B1 baseline bundle for the gazette family (work/glc/B1.md), in the form glcv.baseline reads.

  draw:   python -m compiler.frontends.gazette.b1 draw --scope <family scope> --out <bundle dir>
          eligible ids = "<unit>/<act>" of every row of the scope's eligible.tsv.gz (unique, sorted;
          SEALED material and coe-ecthr are excluded before the scope is written); sample =
          random.Random(SEED).sample(eligible ids, 2000); writes eligible.json and FILES.tsv.gz
          (the sampled rows as shard 0) for run.py.
  bundle: python -m compiler.frontends.gazette.b1 bundle --out <bundle dir> --commit <full sha>
          after run.py built <bundle dir>/s00 (and a second build in <bundle dir>/rerun/s00):
          writes sources.jsonl (the source map) and, last, bundle.json.

Counts (row 4): stated_provisions is set only where the source itself prints the total: a decree whose
first article is labelled "Artículo único" / "Article unique" states one operative article. Where the
same decree carries a transitional series, the source states no total for the tree (its transitional
articles are counted by this parser only), so stated_provisions stays null and the row is listed in
counts_not_stated.jsonl. The lint index count is kept as index_count (not a stated count)."""
from __future__ import annotations

import argparse
import gzip
import io
import hashlib
import json
import os
import pathlib
import random

SEED = 20261215
N = 2000
HARNESS = "f523c07910aa38355e7dbeb3f8383a3e51081e3f"     # glc-verify harness as merged in main 67f000b
IDENTITY = "c60e59fd418ea62772caaee6437e8d972193f0ea"     # main (glc-core-id 95b771bc merged), compiler/ids
BRANCH = "glc-f-gazette"


def _w(path, text):
    tmp = path + ".tmp"
    pathlib.Path(tmp).write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def _sha_file(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def eligible_rows(scope):
    with gzip.open(os.path.join(scope, "eligible.tsv.gz"), "rt", encoding="utf-8") as f:
        rows = [l.rstrip("\n").split("\t") for l in f if l.strip()]
    ids = [r[0] + "/" + r[1] for r in rows]
    if len(set(ids)) != len(ids):
        raise ValueError("eligible ids are not distinct")
    return ids, rows


def draw(scope, out):
    ids, rows = eligible_rows(scope)
    order = sorted(range(len(ids)), key=ids.__getitem__)
    ids, rows = [ids[i] for i in order], [rows[i] for i in order]
    sample = random.Random(SEED).sample(ids, N) if len(ids) > N else list(ids)
    pick = set(sample)
    os.makedirs(out, exist_ok=True)
    _w(os.path.join(out, "eligible.json"), json.dumps({"eligible": ids, "sample": sample, "seed": SEED}))
    lines = ["0\t" + "\t".join(r) + "\n" for i, r in zip(ids, rows) if i in pick]
    tmp = os.path.join(out, "FILES.tsv.gz.tmp")
    with (open(tmp, "wb") as raw,
          gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as stream,
          io.TextIOWrapper(stream, encoding="utf-8", newline="\n") as f):
        f.writelines(lines)
    os.replace(tmp, os.path.join(out, "FILES.tsv.gz"))
    return len(ids), len(lines)


def stated_of(r):
    """The count the source prints for this tree, or None (see the module note)."""
    pr = r.get("printed")
    if pr and pr.get("basis") == "sole_article_label" and not r.get("transitional"):
        return pr["stated"]
    return None


def bundle(out, commit):
    """Source map and bundle.json from <out>/s00/stats.jsonl (run.py output of the drawn sample)."""
    el = json.loads(pathlib.Path(os.path.join(out, "eligible.json")).read_text(encoding="utf-8"))
    man = json.loads(pathlib.Path(os.path.join(out, "s00", "manifest.json")).read_text(encoding="utf-8"))
    if man.get("commit") != commit:
        raise ValueError("s00 manifest commit %r is not %r" % (man.get("commit"), commit))
    rows, unstated, other = [], [], []
    for line in pathlib.Path(os.path.join(out, "s00", "stats.jsonl")).read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        eid = r.get("eligible_id") or r["id"]
        if r.get("route") != "emit":
            other.append(dict(id=eid, route=r.get("route"), errors=r.get("errors"), note=r.get("skipped")))
            continue
        st = stated_of(r)
        rows.append(dict(id=eid, shard="s00", tree_id=r["tree_id"], source_sha256=r["source_sha256"],
                         path=r["path"], stated_provisions=st, index_count=r.get("stated_legacy", r.get("stated")),
                         tree=r["id"]))
        if st is None:
            unstated.append(dict(id=eid, tree=r["id"], reason="source prints no provision total",
                                 index_count=r.get("stated_legacy", r.get("stated")), provisions=r.get("provisions")))
    rows.sort(key=lambda x: (x["id"], x["tree"]))
    _w(os.path.join(out, "sources.jsonl"), "".join(json.dumps(x, sort_keys=True) + "\n" for x in rows))
    _w(os.path.join(out, "counts_not_stated.jsonl"),
       "".join(json.dumps(x, sort_keys=True) + "\n" for x in unstated))
    _w(os.path.join(out, "not_emitted.jsonl"), "".join(json.dumps(x, sort_keys=True) + "\n" for x in other))
    mapped = {x["id"] for x in rows}
    missing = sorted(set(el["sample"]) - mapped)
    b = dict(branch=BRANCH, commit=commit, harness=HARNESS, identity=IDENTITY, eligible=el["eligible"],
             seed=el["seed"], sample=el["sample"], store=["s00"], source_map="sources.jsonl",
             notes=dict(stated="stated_provisions only where the source prints the total (sole article)",
                        stated_rows=sum(1 for x in rows if x["stated_provisions"] is not None),
                        not_stated="counts_not_stated.jsonl", not_emitted="not_emitted.jsonl",
                        sampled_without_tree=missing[:50], sampled_without_tree_n=len(missing),
                        store_digest=man.get("digest")))
    _w(os.path.join(out, "bundle.json"), json.dumps(b, sort_keys=True))
    return len(rows), len(missing)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("draw")
    d.add_argument("--scope", required=True)
    d.add_argument("--out", required=True)
    b = sub.add_parser("bundle")
    b.add_argument("--out", required=True)
    b.add_argument("--commit", required=True)
    a = ap.parse_args()
    if a.cmd == "draw":
        print("eligible %d, sampled rows %d" % draw(a.scope, a.out))
    else:
        print("source rows %d, sampled ids without tree %d" % bundle(a.out, a.commit))


if __name__ == "__main__":
    main()
