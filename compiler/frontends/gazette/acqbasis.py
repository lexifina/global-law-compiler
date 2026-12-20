"""Write ACQ.json for a scope (lint server, read only on the sources): the acquisition basis of each unit.

  python -m compiler.frontends.gazette.acqbasis --scope <gen> --maps <dir> [--build-maps]

Per included unit, from its index META.json and corpus.json:
  META corpus_commit (the unit root is the git corpus)   -> commit, verify "meta"
  META corpus_repo R with a blob map R@<commit>.tsv.gz   -> commit, verify "blob" (each file checked)
  corpus.json source_revision (40 hex)                   -> release (upstream dataset revision)
  neither: index META.json built_at (common.acquisition_time.index_release) -> release, basis the index build
  corpus.json crawl.updated|started|read_utc|checked_on (common.acquisition_time.crawl_time) -> retrieved_at
--build-maps writes the blob maps (git ls-tree of the held corpus subtree at HEAD; never fetches).
"""
from __future__ import annotations

import argparse
import gzip
import io
import json
import os
import re
import subprocess

from compiler.frontends.common.acquisition_time import crawl_time, index_release

CORPORA = "/data/lint/corpora"
SUBTREES = {"france-law": "journal-officiel", "germany-law": "bund/bgbl"}   # the gazette subtrees held as units
GIT = ["env", "GIT_NO_LAZY_FETCH=1", "git", "-c", "gc.auto=0", "-c", "maintenance.auto=false"]
_HEX40 = re.compile(r"[0-9a-f]{40}")


def _git(repo, *a):
    return subprocess.run(GIT + ["-C", os.path.join(CORPORA, repo)] + list(a), capture_output=True, text=True,
                          timeout=900, check=True).stdout


def build_map(repo, maps):
    c = _git(repo, "rev-parse", "HEAD").strip()
    out = os.path.join(maps, "%s@%s.tsv.gz" % (repo, c))
    if not os.path.exists(out):
        rows = _git(repo, "ls-tree", "-r", "HEAD:" + SUBTREES[repo])
        with (open(out + ".part", "wb") as raw,
              gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as stream,
              io.TextIOWrapper(stream, encoding="utf-8", newline="\n") as f):
            for ln in rows.splitlines():
                meta, _, path = ln.partition("\t")
                m = meta.split()
                if len(m) == 3 and m[1] == "blob":
                    f.write("%s\t%s\n" % (path, m[2]))
        os.replace(out + ".part", out)
    return c


def _json(p):
    try:
        return json.load(open(p))
    except (OSError, ValueError):
        return {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scope", required=True)
    ap.add_argument("--maps", required=True)
    ap.add_argument("--build-maps", action="store_true")
    a = ap.parse_args()
    heads = {}
    if a.build_maps:
        os.makedirs(a.maps, exist_ok=True)
        heads = {r: build_map(r, a.maps) for r in SUBTREES}
    have = {n.split("@")[0]: n for n in os.listdir(a.maps) if n.endswith(".tsv.gz")}
    units = {}
    for e in json.load(open(os.path.join(a.scope, "UNITS.json")))["units"]:
        if e.get("excluded"):
            continue
        meta, cj = _json(os.path.join(e["index"], "META.json")), _json(os.path.join(e["root"], "corpus.json"))
        u = {}
        if meta.get("corpus_commit"):
            u.update(commit=meta["corpus_commit"], verify="meta", repo=e["root"])
        elif meta.get("corpus_repo") in have:
            n = have[meta["corpus_repo"]]
            c = n[:-len(".tsv.gz")].split("@")[1]
            if heads and heads.get(meta["corpus_repo"]) != c:
                raise SystemExit("map %s is not at HEAD %s" % (n, heads.get(meta["corpus_repo"])))
            u.update(commit=c, verify="blob", repo=meta["corpus_repo"], blob_map=n, prefix="")
        rev = cj.get("source_revision")
        if isinstance(rev, str) and _HEX40.fullmatch(rev):
            u.update(release=rev, release_basis="corpus.json source_revision of %s" % (cj.get("source") or "")[:200])
        if not u.get("commit") and not u.get("release"):
            rel = index_release(e["index"], meta)
            if rel:
                u.update(release=rel, release_basis="index META.json built_at")
        t, tb = crawl_time(e["root"])
        if t:
            u.update(retrieved_at=t, retrieved_at_basis=tb)
        if u:
            units[e["unit"]] = u
    doc = dict(units=units, maps=sorted(have.values()))
    tmp = os.path.join(a.scope, "ACQ.json.part")
    json.dump(doc, open(tmp, "w"), indent=1, sort_keys=True)
    os.replace(tmp, os.path.join(a.scope, "ACQ.json"))
    print("units with basis", len(units), "blob", sum(1 for v in units.values() if v.get("verify") == "blob"),
          "meta", sum(1 for v in units.values() if v.get("verify") == "meta"),
          "release", sum(1 for v in units.values() if v.get("release")),
          "retrieved_at", sum(1 for v in units.values() if v.get("retrieved_at")))


if __name__ == "__main__":
    main()
