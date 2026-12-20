"""Frozen unit manifest (UNITS.json) for landing units, from the index of each unit (META.json, parquet)
and its corpus root (corpus.json, LICENSE, SEALED.md). Read only on both.

  python -m compiler.frontends.landprov.units --list <units.jsonl> --out <UNITS.json> --job <job>

<units.jsonl>: one {"u": "<part letter>:<unit>", "root": "<corpus root>"} per line."""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os

from compiler.frontends.common.label_numbers import utc_instant as utc

R = "/data/lint"
PARTS = {"n": ("national", "index"), "s": ("sub", "sub/index"), "l": ("local", "local/index"),
         "2": ("nat2", "nat2/index"), "i": ("intl", "intl/index")}
SEALED_NAMES = ("coe-ecthr",)


def _json(p):
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def licence_of(root, meta, base=R):
    """The licence the corpus states: its LICENSE file, else the LICENSE of the retained source
    repository, else a licence field of corpus.json; else a note that the corpus records none, naming the
    publication it was retrieved from; None when nothing at all is held (recorded, never guessed)."""
    if os.path.isfile(os.path.join(root, "LICENSE")):
        return "see %s/LICENSE" % root
    rs = (meta or {}).get("retained_source_repo")
    if rs and os.path.isfile(os.path.join(base, "corpora", rs, "LICENSE")):
        return "see %s/corpora/%s/LICENSE" % (base, rs)
    cj = _json(os.path.join(root, "corpus.json")) or {}
    for k in ("licence", "license", "rights"):
        if cj.get(k):
            return str(cj[k])
    src = cj.get("source") or cj.get("url")
    return "not recorded by the corpus; retrieved from %s" % src if src else None


FILE_TIME_KEYS = ("source_retrieved", "retrieved", "retrieved_on", "retrieved_at", "read_utc")


def crawl_time(root):
    """The unit's retrieval time as the corpus records it: corpus.json crawl.updated (the crawl's last
    request, so every file was retrieved at or before it), else crawl.started, else read_utc, else
    crawl.checked_on or checked_on written as an instant (when the collection was read from its publisher);
    None when none is a UTC instant. Returns (time, basis)."""
    cj = _json(os.path.join(root, "corpus.json")) or {}
    c = cj.get("crawl") if isinstance(cj.get("crawl"), dict) else {}
    for d, k, name in ((c, "updated", "crawl.updated"), (c, "started", "crawl.started"),
                       (cj, "read_utc", "read_utc"), (c, "checked_on", "crawl.checked_on"),
                       (cj, "checked_on", "checked_on")):
        if utc(d.get(k)):      # checked_on counts only when the corpus wrote it as an instant, never a day
            return d[k], "corpus.json " + name
    return None, None


def file_times(root):
    """{path: UTC instant} from the corpus manifest.jsonl rows that state when each file was retrieved
    (keys FILE_TIME_KEYS), plus the manifest's sha256 and the key used; ({}, None, None) when none."""
    p = os.path.join(root, "manifest.jsonl")
    if not os.path.isfile(p):
        return {}, None, None
    h, out, key = hashlib.sha256(), {}, None
    with open(p, "rb") as f:
        for raw in f:
            h.update(raw)
            try:
                d = json.loads(raw)
            except ValueError:
                continue
            if not isinstance(d, dict) or not d.get("path"):
                continue
            k = next((k for k in FILE_TIME_KEYS if k in d), None)
            if k and utc(d.get(k)):
                out[d["path"]], key = d[k], k
    return (out, h.hexdigest(), key) if out else ({}, None, None)


def is_sealed(root):
    return os.path.exists(os.path.join(root, "SEALED.md")) or any(s in root for s in SEALED_NAMES)


def entry(u, root, base=R):
    import pyarrow.parquet as pq
    k, name = u.split(":", 1)
    part, sub = PARTS[k]
    ix = os.path.join(base, sub, name)
    meta = _json(os.path.join(ix, "META.json")) or {}
    acts = pq.read_table(os.path.join(ix, "acts.parquet"), columns=["official_url"]).column(0).to_pylist()
    files = pq.read_table(os.path.join(ix, "provisions.parquet"), columns=["file"]).column(0).to_pylist()
    cj = _json(os.path.join(root, "corpus.json")) or {}
    rs, rc = meta.get("retained_source_repo"), meta.get("retained_source_commit")
    up = ({"path": "%s/corpora/%s" % (base, rs), "commit": rc, "committed": None,
           "note": "retained source repository and commit recorded in the index META"} if rs and rc else
          {"path": root, "commit": meta.get("corpus_commit"), "committed": meta.get("built_at"),
           "note": "landing folder without a repository; committed = index built_at"})
    # a landing folder with no repository commit: the index build that read it is the evidenced snapshot
    # (META.json built_at, a UTC instant), recorded as the release; never a guessed retrieval time
    rel = None
    if not (rs and rc) and not meta.get("corpus_commit") and utc(meta.get("built_at")):
        rel = "index %s built_at %s (META.json)" % (ix, meta["built_at"])
    cfg = dict(meta.get("config") or {}, root=root)
    rt, rb = crawl_time(root)
    times, msha, mkey = file_times(root)
    ft = ({"manifest": os.path.join(root, "manifest.jsonl"), "sha256": msha, "key": mkey,
           "files": len(times)} if times else None)
    return {"unit": u, "part": part, "index": ix, "root": root, "config": cfg, "acts": len(acts),
            "provision_rows": len(files), "files": len(set(files)),
            "acts_without_url": sum(1 for a in acts if not a), "corpus_repo": meta.get("corpus_repo"),
            "index_corpus_commit": meta.get("corpus_commit"), "upstream_repo_head": up,
            "licence": licence_of(root, meta, base), "sealed": False, "tax_owned_files": None,
            "history": cfg.get("history") or cj.get("history"),
            "retrieved_from": cj.get("source") or cj.get("url") or cj.get("publisher"),
            "retrieved_at": rt, "retrieved_at_basis": rb, "file_times": ft, "release": rel}


FILLED = ("retrieved_from", "retrieved_at", "retrieved_at_basis", "file_times", "release")


def fill(e, base=R):
    """A kept entry planned before a field existed gets that field from the same index and folder; every
    value it already carries stays unchanged. Without a readable index the release is None with a reason."""
    if all(k in e for k in FILLED):
        return e
    e = dict(e)
    try:
        cur = entry(e["unit"], e["root"], base)
    except (OSError, KeyError, ValueError) as x:
        e.setdefault("release", None)
        e.setdefault("release_reason", "index not readable when the kept entry was filled: %s" % type(x).__name__)
        return e
    for k in FILLED:
        e.setdefault(k, cur[k])
    return e


def build(rows, job, base=R, keep=None):
    """keep: entries of a manifest already planned, carried first with their values unchanged; fields added since are filled (fill)."""
    units, skipped = [fill(e, base) for e in (keep or [])], []
    have = {e["unit"] for e in units}
    for r in rows:
        if r["u"] in have:
            continue
        if is_sealed(r["root"]):
            skipped.append(r["u"])
            continue
        units.append(entry(r["u"], r["root"], base))
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    return {"job": job, "frozen": now, "units": units, "appended": []}, skipped


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--job", required=True)
    ap.add_argument("--keep", help="UNITS.json already planned: its entries are carried unchanged")
    a = ap.parse_args(argv)
    rows = [json.loads(l) for l in open(a.list) if l.strip()]
    old = json.load(open(a.keep)) if a.keep else None
    doc, skipped = build(rows, a.job, keep=old["units"] if old else None)
    if old:
        doc["frozen"], doc["appended"] = old.get("frozen"), list(old.get("appended") or []) + [
            "%s (%d units, plan --append)" % (datetime.datetime.now(datetime.timezone.utc)
                                               .strftime("%Y-%m-%dT%H:%MZ"), len(doc["units"]) - len(old["units"]))]
    tmp = a.out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
    os.replace(tmp, a.out)
    print(len(doc["units"]), "units;", len(skipped), "sealed skipped")


if __name__ == "__main__":
    main()
