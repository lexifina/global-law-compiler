"""Build bundles for the PDF family, one unit at a time.
usage: python -m compiler.frontends.pdffam.run (--unit U ... | --all) --out DIR [--run RUN] [--limit N]
       [--stage PREFIX --census F --family F]   (a read-only staged copy; records keep the holding's root)
Lists the unit's PDFs (inventory.py), groups them by file hash (the same bytes at two paths are one
source with two acquisitions and one tree), parses each in hash order and writes shards s00, s01, ...
of up to 2,000 source files, each with manifest.json, tables/, blobs/ and stats.jsonl, then runs the
reference validator (run_all) and a separate byte replay on each shard and writes the verdicts into
the shard manifest (validator, replay) and verdicts.json."""
import argparse, json, os, platform, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
sys.path.insert(0, ROOT)
from compiler.frontends.pdffam import idkeys as keys   # identity core contract (compiler.ids from main at IDS_PIN)
from glcv.bundle import Bundle
from glcv.checks import Index, run_all
from compiler.frontends.pdffam import adapter, inventory
from compiler.frontends.pdffam import extract as X

SHARD = 2000


def slug(u):
    return u.split(":", 1)[-1]


def cc_of(u):
    return slug(u).split("-")[0]


def work_of(u, rec):
    base = rec["act"][:-3] if rec.get("act") else "pdf/" + rec["sha256"][:16]
    return "w:%s/%s" % (slug(u), base)


def finish(b):
    ix = Index(b)
    for n in ix.nodes:
        n["content_key"] = keys.content_key(ix.own_words(n))
    def sk(n):
        ch = ix.children.get(n["node_key"], [])
        parts = [(c["kind"], c["ord"], sk(c)) for c in ch]
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        n["subtree_key"] = keys.subtree_key(n["content_key"], unread, parts, n["kind"])
        return n["subtree_key"]
    sys.setrecursionlimit(20000)
    for t in b.rows("tree"):
        sk(ix.by_key[t["root_key"]])
    return b


def group(recs):
    """sha256 -> records at every path holding those bytes (path order)."""
    g = {}
    for r in sorted(recs, key=lambda r: r["path"]):
        g.setdefault(r["sha256"], []).append(r)
    return dict(sorted(g.items()))


def build(u, groups, run, read=None):
    """groups: [(sha, [records])]. read(record) -> bytes. Returns (finished Bundle, stats)."""
    out, stats = {}, []
    read = read or (lambda r: open(os.path.join(r.get("stage") or r["root"], r["path"]), "rb").read())
    for h, rs in groups:
        r0 = next((r for r in rs if r.get("act")), rs[0])
        data = read(r0)
        work = work_of(u, r0)
        rec = dict(work=work, expression="e:%s@src-%s" % (work[2:], h[:16]), path=r0["path"],
                   holding=r0["root"], meta=dict(r0.get("meta") or {}, act=r0.get("act"), unit=u),
                   acquisitions=[dict(holding=r["root"], path=r["path"], licence=r.get("licence"),
                                      retrieved_from=r.get("retrieved_from"), retrieved_at=r.get("retrieved_at"),
                                      ext=r.get("ext") or {})
                                 for r in rs])
        t0 = time.time()
        st = dict(id=r0.get("act") or r0["path"], sha256=h, paths=len(rs))
        try:
            tid, s = adapter.emit(out, rec, data, keys, run, cc_of(u))
            st.update(s, tree_id=tid, errors=[])
        except Exception as e:     # recorded per file, never silent
            st.update(tree_id=None, nodes=0, provisions=0, unparsed=0, references=0, stated=None,
                      errors=[repr(e)[:200]])
        st["sha_ok"] = (adapter.sha(data) == h) and all(r.get("stated_sha_ok") is not False for r in rs)
        st["stated_sha_ok"] = [r.get("stated_sha_ok") for r in rs]
        st["stated_sha_note"] = [r.get("stated_sha_note") for r in rs]
        st["ms"] = int(1000 * (time.time() - t0))
        stats.append(st)
    blobs = out.pop("_blobs", {})
    out.pop("_seen", None)
    out.pop("_acq_rows", None)
    b = Bundle(manifest={"key_spec": keys.REF_SPEC, "releasable": False, "run": run, "parser": adapter.PARSER,
                         "implementation": adapter.IMPL, "extractor": X.EXTRACTOR, "unit": u,
                         "inventory": [s["source_sha256"] for s in out.get("source", [])]},
               tables=out, blobs=blobs)
    return finish(b), stats


def replay(path):
    """Independent byte replay of a saved shard: every blob file's name is its sha256 of the bytes on disk;
    every text row's bytes are rebuilt from its source blob by the extractor with the same hash and page_map.
    A decoded replacement character in a rebuilt text is counted (a replacement is not a lossless proof)."""
    import hashlib
    res = dict(blobs=0, blob_fail=0, texts=0, text_ok=0, failures=[], replacement_texts=0)
    bdir = os.path.join(path, "blobs")
    for name in sorted(os.listdir(bdir)):
        with open(os.path.join(bdir, name), "rb") as f:
            got = hashlib.sha256(f.read()).hexdigest()
        res["blobs"] += 1
        if got != name:
            res["blob_fail"] += 1
            res["failures"].append("blob %s hashes to %s" % (name[:16], got[:16]))
    tp = os.path.join(path, "tables", "text.jsonl")
    rows = [json.loads(l) for l in open(tp, encoding="utf-8")] if os.path.exists(tp) else []
    for t in rows:
        res["texts"] += 1
        try:
            with open(os.path.join(bdir, t["source_sha256"]), "rb") as f:
                src = f.read()
            x = X.extract(src)
            ok = (adapter.sha(src) == t["source_sha256"] and adapter.sha(x["text"]) == t["text_sha256"]
                  and x["page_map"] == t["page_map"])
            if "\ufffd" in x["text"].decode("utf-8"):
                res["replacement_texts"] += 1
        except Exception as e:
            ok = False
            res["failures"].append("text %s: %r" % (t["text_sha256"][:16], e))
        if ok:
            res["text_ok"] += 1
        elif len(res["failures"]) < 20:
            res["failures"].append("text %s not rebuilt with the same hash/page_map" % t["text_sha256"][:16])
    res["ok"] = res["blob_fail"] == 0 and res["text_ok"] == res["texts"]
    res["failures"] = res["failures"][:20]
    return res


def git_head():
    import subprocess
    p = os.path.join(ROOT, "COMMIT")          # an exported tree (git archive) carries its commit here
    if os.path.exists(p):
        return open(p).read().strip()
    try:
        return subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True,
                              timeout=20).stdout.strip() or "unknown"
    except Exception:
        return "unknown"


PINS = {"glc-core-id": "bf5589c", "glc-core-store": "2ce28a5", "glc-verify": "0173ddd",
        "glc-p1-uk": "e5f24c8", "glc-p2-ee": "3a6eafe"}


def write_shard(path, b, stats, host):
    t0 = time.time()
    b.save(path)
    with open(os.path.join(path, "stats.jsonl.tmp"), "w", encoding="utf-8") as f:
        for s in stats:
            f.write(json.dumps(s, sort_keys=True, ensure_ascii=False) + "\n")
    os.replace(os.path.join(path, "stats.jsonl.tmp"), os.path.join(path, "stats.jsonl"))
    saved = Bundle.load(path)
    res, _ = run_all(saved)
    val = dict(ok=all(r["ok"] for r in res), checks=len(res), passed=sum(1 for r in res if r["ok"]),
               failed=[dict(check=r["check"], num=r["num"], den=r["den"], examples=r["examples"])
                       for r in res if not r["ok"]])
    rep = replay(path)
    m = dict(b.manifest, commit=host.get("commit", "unknown"), host=host, digest=saved.digest(), sources=len(stats),
             trees=sum(1 for s in stats if s.get("tree_id")),
             file_errors=sum(1 for s in stats if s.get("errors")),
             validator=val, replay=rep, verify_seconds=round(time.time() - t0, 1))
    with open(os.path.join(path, "manifest.json.tmp"), "w") as f:
        json.dump(m, f, sort_keys=True, indent=1)
    os.replace(os.path.join(path, "manifest.json.tmp"), os.path.join(path, "manifest.json"))
    return dict(shard=os.path.basename(path), validator_ok=val["ok"], validator_failed=[x["check"] for x in val["failed"]],
                replay_ok=rep["ok"], texts=rep["texts"], text_ok=rep["text_ok"], sources=len(stats), trees=m["trees"],
                file_errors=m["file_errors"])


def run_unit(u, recs, out, run, limit=None, host=None, first=None):
    """Shards s00.. under out/ (per unit), or, when first is an int, family-wide shards numbered from
    first directly under out/ (one unit per shard; UNITS.json maps units to shards)."""
    groups = list(group(recs).items())
    if limit:
        groups = groups[:limit]
    verdicts = []
    for i in range(0, max(len(groups), 1), SHARD):
        part = groups[i:i + SHARD]
        if not part:
            break
        b, stats = build(u, part, run)
        name = "s%02d" % ((first + i // SHARD) if first is not None else i // SHARD)
        verdicts.append(write_shard(os.path.join(out, name), b, stats, host))
    return verdicts


def acquisition_conflicts(out):
    """FLAG-70103, family-wide: every acquisition id must name one row across all shards under out.
    Returns [(acquisition_id, shard, shard)] for ids met with different rows (empty when consistent)."""
    first, bad = {}, []
    for name in sorted(os.listdir(out)) if os.path.isdir(out) else []:
        t = os.path.join(out, name, "tables", "acquisition.jsonl")
        if not os.path.isfile(t):
            continue
        for line in open(t, encoding="utf-8"):
            r = json.loads(line)
            k = r["acquisition_id"]
            if k in first and first[k][1] != r:
                bad.append((k, first[k][0], name))
            first.setdefault(k, (name, r))
    return bad


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--unit", action="append")
    ap.add_argument("--all", action="store_true", help="every unit of the family list")
    ap.add_argument("--out", required=True)
    ap.add_argument("--run", default="pdffam-dev")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--stage", default="", help="local prefix holding a read-only copy of each unit root "
                    "(the record keeps the holding's own root; bytes are read from prefix+root)")
    ap.add_argument("--census", default=inventory.CENSUS)
    ap.add_argument("--family", default=inventory.FAMILY)
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--flat", action="store_true", help="family-wide shard numbering under --out, with UNITS.json")
    a = ap.parse_args(argv)
    t0 = time.time()
    host = dict(host=platform.node(), threads=a.threads, nice=os.nice(0), stage=bool(a.stage), python=platform.python_version(),
                commit=git_head(), pins=PINS, extractor=X.EXTRACTOR)
    roots = dict(inventory.units(a.census, a.family))
    summary, code = [], 0
    for u in (list(roots) if a.all else (a.unit or [])):
        root = roots.get(u)
        if not root or not os.path.isdir(a.stage + root):
            summary.append(dict(unit=u, missing=True)); code = 2; continue
        recs, s = inventory.unit_records(u, a.stage + root)
        if a.stage:
            s["root"] = root
            for r in recs:
                r["stage"], r["root"] = a.stage + root, root
        nxt = sum(len(x.get("shards", [])) for x in summary)
        v = run_unit(u, recs, a.out if a.flat else os.path.join(a.out, slug(u)), a.run, a.limit, host,
                     first=nxt if a.flat else None)
        if not all(x["validator_ok"] and x["replay_ok"] for x in v):
            code = max(code, 1)
        summary.append(dict(s, shards=v))
    if a.flat:
        import hashlib
        um = dict(census=inventory.CENSUS, census_copy=("family rows of the census, staged" if a.stage else "census"), census_copy_sha256=hashlib.sha256(open(a.census, "rb").read()).hexdigest(),
                  family_list=inventory.FAMILY, family_sha256=hashlib.sha256(open(a.family, "rb").read()).hexdigest(),
                  family="pdf", shard_size=SHARD, not_pdf_derived=sorted(inventory.NOT_PDF_DERIVED),
                  units=[dict(unit=x["unit"], root=x.get("root"), missing=x.get("missing", False),
                              shards=[y["shard"] for y in x.get("shards", [])],
                              **{k: x[k] for k in ("pdfs", "distinct_sha", "unlinked", "stated_sha", "sealed_skipped") if k in x})
                         for x in summary])
        os.makedirs(a.out, exist_ok=True)
        with open(os.path.join(a.out, "UNITS.json.tmp"), "w") as f:
            json.dump(um, f, sort_keys=True, indent=1)
        os.replace(os.path.join(a.out, "UNITS.json.tmp"), os.path.join(a.out, "UNITS.json"))
    conflicts = acquisition_conflicts(a.out) if a.flat else []
    if conflicts:
        code = max(code, 1)
    rep = dict(host, run=a.run, exit_code=code, acquisition_conflicts=[list(c) for c in conflicts[:50]],
               acquisition_conflicts_n=len(conflicts), elapsed_s=round(time.time() - t0, 1), units=summary)
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "run.json.tmp"), "w") as f:
        json.dump(rep, f, sort_keys=True, indent=1)
    os.replace(os.path.join(a.out, "run.json.tmp"), os.path.join(a.out, "run.json"))
    print(json.dumps(dict(exit_code=code, elapsed_s=rep["elapsed_s"], units=len(summary))))
    return code


if __name__ == "__main__":
    sys.exit(main())
