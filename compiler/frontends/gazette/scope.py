"""Frozen scope of the gazette family: units, exclusions, file list and shard plan.

Reads docs/families/gazette-units.tsv (in_scope rows), each unit's index (META.json, acts.parquet,
levels.parquet) and writes <out>/UNITS.json and <out>/FILES.tsv.gz (shard, unit, act_id,
corpus_path, index provisions, official_url). Units are ordered by provisions, largest first;
files keep index order inside a unit; shards hold up to SHARD files. Exclusions are decided
before any file list of a unit is opened."""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import os

import pyarrow.parquet as pq

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
UNITS_TSV = os.path.join(ROOT, "docs", "families", "gazette-units.tsv")
CENSUS = UNITS_TSV          # the frozen family table stands in for the census (recorded with its sha256)
FAMILY = "gazette"
SHARD = 2000
LAYOUTS = {"lawlint.adapters.actfile"}   # provfolder and witness-index units: separate pass (open)
SEALED_PARTS = ("coe-ecthr",)
# units claimed by other lanes (review split claims, 15 Dec): fixed entries plus every
# claims-*.tsv (unit, lane, time) in CLAIMS_DIR. Fail closed: an unreadable or malformed claims
# file stops the scope build; a unit claimed by any other lane is excluded.
OWN_LANE = "glc-f-gazette"
CLAIMS_DIR = "/data/lint/work/glc"
CLAIMED = {"2:cn-gongbao-split": "claimed by another family lane",
           "2:cr-gaceta": "claimed by another family lane"}


def _r(p):
    """Reading path: GLC_GAZETTE_READROOT (a local mirror of the small index and root files) prefixed to an
    absolute path. Recorded paths stay the lint server's paths."""
    pre = os.environ.get("GLC_GAZETTE_READROOT", "")
    return pre + p if pre and p.startswith("/") else p


def read_claims(d=CLAIMS_DIR, own=OWN_LANE):
    """Return ({unit: reason}, [(file, sha256, rows)]) from d/claims-*.tsv; raise on a malformed row."""
    out, used = {}, []
    for n in sorted(os.listdir(_r(d))):
        if not (n.startswith("claims-") and n.endswith(".tsv")):
            continue
        b = open(_r(os.path.join(d, n)), "rb").read()
        rows = 0
        for i, line in enumerate(b.decode("utf-8").splitlines()):
            if not line.strip() or line.startswith("#"):
                continue
            f = line.split("\t")
            if len(f) < 2 or not f[0].strip() or not f[1].strip():
                raise ValueError("malformed claims row %s:%d" % (n, i + 1))
            unit, lane = f[0].strip(), f[1].strip()
            rows += 1
            if lane == own:
                continue
            out.setdefault(unit, "claimed by %s (%s)" % (lane, n))
        used.append((n, hashlib.sha256(b).hexdigest(), rows))
    return out, used
PRINT_WORDS = ("pdf", "ocr", "text layer", "pdftotext", "scan")


def exclusion(r, claimed=None):
    claimed = CLAIMED if claimed is None else claimed
    root = r.get("root") or ""
    if any(p in root or p in r["u"] for p in SEALED_PARTS):
        return "sealed"
    if root and os.path.exists(_r(os.path.join(root, "SEALED.md"))):
        return "sealed (SEALED.md)"
    if r["u"] in claimed:
        return claimed[r["u"]]
    if r["u"].split(":", 1)[1].startswith("at-") or (r.get("repo") or "").startswith("austria"):
        return "Austrian RIS material: collected by the RIS fetcher lane"
    return None


def readme(root):
    for n in ("README.md", "README.txt", "README"):
        p = _r(os.path.join(root, n))
        if os.path.isfile(p):
            with open(p, encoding="utf-8", errors="replace") as f:
                return f.read(4000)
    return ""


def licence(root):
    for n in ("LICENSE", "LICENSE.md", "LICENCE", "LICENSE.txt"):
        p = _r(os.path.join(root, n))
        if os.path.isfile(p):
            with open(p, "rb") as f:
                b = f.read()
            first = next((l.strip() for l in b.decode("utf-8", "replace").splitlines() if l.strip()), "")
            return "%s (%s sha256:%s)" % (first[:120], n, hashlib.sha256(b).hexdigest()[:16])
    p = _r(os.path.join(root, "corpus.json"))
    if os.path.isfile(p):
        try:
            d = json.load(open(p))
            if d.get("licence") or d.get("license"):
                return str(d.get("licence") or d.get("license"))[:160]
        except (ValueError, OSError):
            pass
    return None


def units():
    """In-scope rows of the frozen family table, largest first, in the census row shape (u, root, acts, provs)."""
    rows = []
    with open(UNITS_TSV, encoding="utf-8") as f:
        head = f.readline().rstrip("\n").split("\t")
        for line in f:
            r = dict(zip(head, line.rstrip("\n").split("\t")))
            if r["state"] != "in_scope":
                continue
            rows.append(dict(u=r["unit"], root=r["root"], acts=int(r["acts"] or 0), provs=int(r["provisions"] or 0),
                             repo=r["repo"], layout=r["legacy_adapter"],
                             index="/data/lint/%s/%s" % (r["part"], r["name"])))
    rows.sort(key=lambda r: (-r["provs"], r["u"]))
    return rows


def _files_writer(out):
    # The scope digest covers compressed bytes. Do not put wall time in
    # the descriptor. The fixed basename is identical in every build.
    dest = os.path.join(out, "FILES.tsv.gz.part")
    stream = gzip.GzipFile(filename=dest, mode="wb", mtime=0)
    return io.TextIOWrapper(stream, encoding="utf-8", newline="")


def rescope(src, out, claimed):
    """Re-freeze an existing scope with more exclusions (no index is reopened): units newly excluded
    drop out of the file list, the remaining files keep their order and are re-sharded."""
    doc = json.load(open(os.path.join(src, "UNITS.json")))
    os.makedirs(out, exist_ok=True)
    keep = set()
    for ent in doc["units"]:
        if "excluded" not in ent:
            why = exclusion({"u": ent["unit"], "root": ent.get("root")}, claimed)
            if why:
                ent["excluded"] = why
                for k in ("first_shard", "last_shard"):
                    ent.pop(k, None)
            else:
                keep.add(ent["unit"])
    first, last, shard, n_in = {}, {}, 0, 0
    fo = _files_writer(out)
    with gzip.open(os.path.join(src, "FILES.tsv.gz"), "rt") as f:
        for line in f:
            p = line.split("\t", 2)
            if p[1] not in keep:
                continue
            if n_in == SHARD:
                shard, n_in = shard + 1, 0
            first.setdefault(p[1], shard)
            last[p[1]] = shard
            fo.write("%d\t%s\t%s" % (shard, p[1], p[2]))
            n_in += 1
    fo.close()
    os.replace(os.path.join(out, "FILES.tsv.gz.part"), os.path.join(out, "FILES.tsv.gz"))
    for ent in doc["units"]:
        if ent["unit"] in keep:
            ent["first_shard"], ent["last_shard"] = first.get(ent["unit"]), last.get(ent["unit"])
    doc["rescoped_from"] = dict(files_sha256=doc["files_sha256"], shards=doc["shards"])
    doc["files_sha256"] = hashlib.sha256(open(os.path.join(out, "FILES.tsv.gz"), "rb").read()).hexdigest()
    doc["shards"] = shard + 1
    return doc

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--from", dest="src", help="re-freeze this scope with the current claims")
    ap.add_argument("--claims-dir", default=CLAIMS_DIR)
    a = ap.parse_args()
    if a.src:
        claimed, used = read_claims(a.claims_dir)
        doc = rescope(a.src, a.out, {**CLAIMED, **claimed})
        doc["claims"] = [dict(file=n, sha256=h, rows=k) for n, h, k in used]
        tmp = os.path.join(a.out, "UNITS.json.part")
        json.dump(doc, open(tmp, "w"), indent=1, sort_keys=True)
        os.replace(tmp, os.path.join(a.out, "UNITS.json"))
        inc = [e for e in doc["units"] if "excluded" not in e]
        print("units", len(doc["units"]), "included", len(inc), "files", sum(e["files"] for e in inc),
              "shards", doc["shards"], "excluded", len(doc["units"]) - len(inc))
        return
    os.makedirs(a.out, exist_ok=True)
    plan, shard, n_in, files = [], 0, 0, _files_writer(a.out)
    claimed, claims_used = read_claims(a.claims_dir)
    claimed = {**CLAIMED, **claimed}
    for r in units():
        u = r["u"]
        p, name = u.split(":", 1)
        ent = dict(unit=u, root=r.get("root"), census_acts=r["acts"], census_provisions=r["provs"],
                   layout=r["layout"], index=r["index"])
        why = exclusion(r, claimed)
        if not why and r["layout"] not in LAYOUTS:
            why = "layout %s: separate adapter pass (open)" % r["layout"]
        if why:
            ent["excluded"] = why
            plan.append(ent)
            continue
        try:
            meta = json.load(open(_r(ent["index"] + "/META.json")))
            ent["index_adapter"] = (meta.get("adapter") or {}).get("name")
            ent["corpus_commit"] = meta.get("corpus_commit") or None
            ent["line_shim"] = meta.get("line_shim") or None     # line reading the index was built with
            acts = pq.read_table(_r(ent["index"] + "/acts.parquet"), columns=["act_id", "corpus_path", "official_url"])
            lv = pq.read_table(_r(ent["index"] + "/levels.parquet"), columns=["act_id", "provisions"])
        except (OSError, ValueError, KeyError) as e:
            ent["excluded"] = "index unreadable: " + str(e)[:120]
            plan.append(ent)
            continue
        prov = dict(zip(lv.column("act_id").to_pylist(), lv.column("provisions").to_pylist()))
        rd = readme(ent["root"])
        ent["licence"] = licence(ent["root"])
        ent["print_derived"] = any(w in rd.lower() for w in PRINT_WORDS)
        ent["files"] = acts.num_rows
        ent["first_shard"] = shard
        for aid, cp, url in zip(acts.column("act_id").to_pylist(), acts.column("corpus_path").to_pylist(),
                                acts.column("official_url").to_pylist()):
            if n_in == SHARD:
                shard, n_in = shard + 1, 0
            files.write("%d\t%s\t%s\t%s\t%s\t%s\n" % (shard, u, aid, cp, prov.get(aid, ""), url or ""))
            n_in += 1
        ent["last_shard"] = shard
        plan.append(ent)
    files.close()
    os.replace(os.path.join(a.out, "FILES.tsv.gz.part"), os.path.join(a.out, "FILES.tsv.gz"))
    fsha = hashlib.sha256(open(os.path.join(a.out, "FILES.tsv.gz"), "rb").read()).hexdigest()
    doc = dict(family=FAMILY, census=os.path.relpath(CENSUS, ROOT), census_sha256=hashlib.sha256(open(CENSUS, "rb").read()).hexdigest(),
               shard_size=SHARD, shards=shard + 1, files_sha256=fsha, units=plan,
               claims=[dict(file=n, sha256=h, rows=k) for n, h, k in claims_used])
    tmp = os.path.join(a.out, "UNITS.json.part")
    json.dump(doc, open(tmp, "w"), indent=1, sort_keys=True)
    os.replace(tmp, os.path.join(a.out, "UNITS.json"))
    inc = [e for e in plan if "excluded" not in e]
    print("units", len(plan), "included", len(inc), "files", sum(e["files"] for e in inc), "shards", shard + 1,
          "excluded", len(plan) - len(inc))


if __name__ == "__main__":
    main()
