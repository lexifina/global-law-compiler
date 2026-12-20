"""B1 evidence bundle of the P6 courts parser (France Cassation, Netherlands Hoge Raad, Poland NSA,
Germany BVerwG). The European Court of Human Rights holding is sealed: run.listing refuses it and it
is never listed, opened or counted.

python -m p6courts.b1 build  [--out D]      eligible list, seeded draw of 2,000 plus country top-ups, shard s00 built at HEAD
python -m p6courts.b1 rerun  --out D --rerun R   second build of the same draw into R, keys compared
python -m p6courts.b1 bundle --out D        bundle.json (written last, atomic rename)

Eligible = every row of decisions.csv of the four courts whose held file has a commit, a release, a
retrieval time or a matching intake-ledger receipt, decided BEFORE the draw from the bytes and the
listing (never by running the parser); COURTS order then file order, one line "court/decision_id".
Rows that may not be drawn are listed with their reason in ineligible.lst.gz.
Draw = random.Random(20261215).sample(range(n), 2000), sorted (the same ids as .sample(eligible, 2000))."""
import argparse, gzip, hashlib, json, os, random, re, shutil, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from p6courts import run, idkeys, COURTS

SEED, N = 20261215, 2000
STORE = "/data/lint/ast-store/glc-p6-courts/b1.1"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for blk in iter(lambda: fh.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


NO_EVIDENCE = "no commit, release, retrieval time or intake-ledger receipt for these bytes"


def eligibility(court, hd, r):
    """None when the row may be drawn, else the reason it may not. Decided from the listing, the held
    file's bytes and the recorded acquisition only: the parser is never run here."""
    rec = run.record(court, r)
    p = os.path.join(hd, rec["path"]) if rec.get("path") else ""
    if not p or not os.path.isfile(p):
        return "file not held"
    if rec.get("commit") or rec.get("release") or rec.get("retrieved_at"):
        return None
    if court == "nl-hr":
        d = sha(p)
        if run.nl_receipt(rec, d):
            return None
        return ("bytes not in the intake ledger" if not run.nl_ledger().get(d)
                else "intake ledger names another identifier for these bytes")
    return NO_EVIDENCE


def items_all(corpora, ineligible=None):
    """Eligible rows [(court, holding dir, csv row)] in COURTS order then file order, and per court
    the listing facts. Rows that may not be drawn go to `ineligible` as (court/decision_id, reason)."""
    out, src = [], {}
    for court in COURTS:
        hd, rows = run.listing(corpora, court)
        src[court] = {"holding": hd, "csv": os.path.join(hd, "decisions.csv"),
                      "csv_sha256": sha(os.path.join(hd, "decisions.csv")), "rows": len(rows)}
        why = {}
        for r in rows:
            w = eligibility(court, hd, r)
            if w is None:
                out.append((court, hd, r))
            else:
                why[w] = why.get(w, 0) + 1
                if ineligible is not None:
                    ineligible.append((court + "/" + r["decision_id"], w))
        src[court].update(eligible=len(rows) - sum(why.values()), ineligible=why)
    return out, src


def git(*a):
    return subprocess.run(["git", "-C", run.ROOT] + list(a), capture_output=True, text=True).stdout.strip()


HEX40 = re.compile(r"[0-9a-f]{40}")
HPATH = "compiler/tests/glcv"


def harness_mismatch(hdir, commit):
    """Files of the harness copy in hdir that differ from the harness committed at `commit`
    (missing, extra or other bytes). [] means hdir is exactly that one commit's harness."""
    if not HEX40.fullmatch(commit or ""):
        return ["GLCV_COMMIT is not a full commit: %r" % commit]
    if subprocess.run(["git", "-C", run.ROOT, "cat-file", "-e", commit + "^{commit}"], capture_output=True).returncode:
        return ["commit %s not in the repository" % commit]
    ls = git("ls-tree", "--name-only", commit, HPATH + "/")
    want = sorted(os.path.basename(x) for x in ls.splitlines() if x.endswith(".py"))
    have = sorted(f for f in os.listdir(hdir) if f.endswith(".py")) if os.path.isdir(hdir) else []
    bad = ["missing " + f for f in want if f not in have] + ["extra " + f for f in have if f not in want]
    for f in want:
        if f in have:
            blob = subprocess.run(["git", "-C", run.ROOT, "show", "%s:%s/%s" % (commit, HPATH, f)],
                                  capture_output=True).stdout
            if open(os.path.join(hdir, f), "rb").read() != blob:
                bad.append("differs " + f)
    return bad


def harness():
    """The one harness commit of this build; a mixed or overlaid copy stops the build."""
    hdir = os.path.join(run.ROOT, HPATH)
    commit = os.environ.get("GLCV_COMMIT", "")
    bad = harness_mismatch(hdir, commit)
    if bad:
        raise SystemExit("harness is not one commit's copy: " + "; ".join(bad[:5]))
    h = hashlib.sha256()
    for fn in sorted(f for f in os.listdir(hdir) if f.endswith(".py")):
        h.update(fn.encode() + b"\0" + open(os.path.join(hdir, fn), "rb").read() + b"\0")
    return {"files_sha256": h.hexdigest(), "commit": commit}


def draw(items):
    return sorted(random.Random(SEED).sample(range(len(items)), min(N, len(items))))


def topups(items, base):
    """Continue the base random stream; only draw among still-unsampled rows of a court."""
    rng = random.Random(SEED)
    if base != sorted(rng.sample(range(len(items)), min(N, len(items)))):
        raise ValueError("base draw differs")
    seen = set(base)
    extra = []
    for court in COURTS:
        need = 600 - sum(items[i][0] == court for i in base)
        if need > 0:
            pool = [i for i, item in enumerate(items) if item[0] == court and i not in seen]
            extra.extend(rng.sample(pool, min(need, len(pool))))
    return sorted(extra)


def write_gz(path, lines):
    # Deterministic gzip (no name, mtime 0) so a rerun gives the same bytes.
    with open(path + ".new", "wb") as raw, gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
        for x in lines:
            gz.write((x + "\n").encode("utf-8"))
    os.replace(path + ".new", path)


def shard_digest(d):
    """Digest of a shard's content: tables/ and blobs/ only (the manifest that carries it is left out)."""
    h = hashlib.sha256()
    for sub in ("tables", "blobs"):
        if os.path.isdir(os.path.join(d, sub)):
            h.update(sub.encode() + b"\0" + tree_digest(os.path.join(d, sub)).encode() + b"\n")
    return h.hexdigest()


def publish(out, name, digest):
    """Readers pin CURRENT.json: the list of complete, immutable shard folders with their digests.
    It is replaced by one atomic rename; the cut it replaces is kept as PREVIOUS.json."""
    cur = os.path.join(out, "CURRENT.json")
    old = json.load(open(cur)) if os.path.exists(cur) else {"shards": {}}
    new = {"shards": dict(old["shards"], **{name: digest}),
           "note": "shard folders listed here are complete and never rewritten; work paths (.part) are not listed"}
    if os.path.exists(cur):
        with open(os.path.join(out, "PREVIOUS.json.new"), "w") as fh:
            json.dump(old, fh, sort_keys=True, indent=1)
        os.replace(os.path.join(out, "PREVIOUS.json.new"), os.path.join(out, "PREVIOUS.json"))
    with open(cur + ".new", "w") as fh:
        json.dump(new, fh, sort_keys=True, indent=1)
    os.replace(cur + ".new", cur)


def build(corpora, out, name="s00"):
    hz = harness()          # one harness commit, checked before anything is listed or drawn
    inel = []
    items, src = items_all(corpora, inel)
    os.makedirs(out, exist_ok=True)
    write_gz(os.path.join(out, "eligible.lst.gz"), [c + "/" + r["decision_id"] for c, _, r in items])
    write_gz(os.path.join(out, "ineligible.lst.gz"), ["%s\t%s" % x for x in inel])
    idx = draw(items)
    extra = topups(items, idx)
    for filename, indices in (("draw.lst", idx), ("topups.lst", extra)):
        dl = os.path.join(out, filename)
        with open(dl + ".new", "w", encoding="utf-8") as fh:
            for i in indices:
                c, _, r = items[i]
                fh.write("%d\t%s/%s\n" % (i, c, r["decision_id"]))
        os.replace(dl + ".new", dl)
    part = [items[i] for i in idx + extra]
    d = os.path.join(out, ".part", name)
    if os.path.exists(d):
        shutil.rmtree(d)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    t0 = time.time()
    outcome, checks = run.build_shard(part, "p6-b1-" + git("rev-parse", "--short", "HEAD"), d)
    mp = os.path.join(d, "manifest.json")
    m = json.load(open(mp))
    m.update(commit=git("rev-parse", "HEAD"), worktree_dirty=bool(git("status", "--porcelain", "compiler/frontends")),
             shard=name, harness=hz, sealed_excluded=["coe-ecthr"], implementation_digest=run.adapter.SPEC,
             shard_digest=shard_digest(d),
             input={"listed": len(part), "draw": "draw.lst", "topups": "topups.lst",
                    "seed": SEED, "courts": sorted({c for c, _, _ in part})})
    with open(mp + ".new", "w") as fh:
        json.dump(m, fh, sort_keys=True, indent=1)
    os.replace(mp + ".new", mp)
    final = os.path.join(out, name)
    if os.path.exists(final):
        raise SystemExit("refusing to overwrite " + final)
    os.rename(d, final)
    os.rmdir(os.path.join(out, ".part"))
    publish(out, name, m["shard_digest"])
    with open(os.path.join(out, "sources.json"), "w") as fh:
        json.dump(src, fh, sort_keys=True, indent=1)
    print(time.strftime("%H:%M:%SZ", time.gmtime()), name, round(time.time() - t0), json.dumps(outcome),
          "shard_fail=" + ",".join(c for c, v in checks.items() if not v[2]), flush=True)


def keyset(d):
    """tree_id -> sorted node_keys, and decision_id -> tree_id, read from a built shard."""
    trees, dec = {}, {}
    with open(os.path.join(d, "tables", "node.jsonl")) as fh:
        for l in fh:
            n = json.loads(l)
            trees.setdefault(n["tree_id"], []).append((n["node_key"], n.get("content_key"), n.get("subtree_key")))
    with open(os.path.join(d, "tables", "decision.jsonl")) as fh:
        for l in fh:
            r = json.loads(l)
            dec[r["decision_id"]] = r["tree_id"]
    return {k: sorted(v) for k, v in trees.items()}, dec


def compare(a, b):
    ka, da = keyset(a)
    kb, db = keyset(b)
    same_dec = da == db
    same_nodes = ka == kb
    diff = sorted(set(ka) ^ set(kb))[:5] + [t for t in ka if t in kb and ka[t] != kb[t]][:5]
    return {"trees_a": len(ka), "trees_b": len(kb), "decisions_a": len(da), "decisions_b": len(db),
            "nodes_a": sum(len(v) for v in ka.values()), "nodes_b": sum(len(v) for v in kb.values()),
            "same_tree_ids": same_dec, "same_node_content_subtree_keys": same_nodes, "differ": diff,
            "compared": "decision_id->tree_id and per tree the sorted (node_key, content_key, subtree_key)"}


def tree_digest(d):
    h = hashlib.sha256()
    for root, dirs, files in sorted(os.walk(d)):
        dirs.sort()
        for f in sorted(files):
            p = os.path.join(root, f)
            h.update(os.path.relpath(p, d).encode() + b"\0" + sha(p).encode() + b"\n")
    return h.hexdigest()


def counts_scope():
    return {"applicable": False,
            "reason": ("no publisher field of these sources states a number of provisions for a decision: "
                       "decisions.csv columns (decision_id, court_id, level, date, case_number, official_identifier, "
                       "decision_type, language, official_url, source, file) carry none; Rechtspraak XML "
                       "(rdf:Description in uitspraak.info: dcterms identifier, date, creator, type, subject, "
                       "relation, references) carries none; the fr-cass, pl-nsa and de-bverwg text heads "
                       "(JURITEXT id, SENTENCJA, Tenor/Gruende) carry none. A decision's paragraphs are counted "
                       "in stats.jsonl as judgment_units (with unit_kinds); provisions=0 because a decision has none, "
                       "and there is no stated total to compare (stated=0)."),
            "fields_checked": ["decisions.csv header", "nl-hr uitspraak.info rdf:Description",
                               "fr-cass text head", "pl-nsa text head", "de-bverwg text and md head"]}


def source_map(out, s00, src):
    """One row per built decision: id, shard, tree_id, absolute held file, source hash. Courts state no
    provision count, so stated_provisions is null (count_kind names the unit counted instead)."""
    tab = lambda t: [json.loads(l) for l in open(os.path.join(s00, "tables", t + ".jsonl"))]
    acq = {a["acquisition_id"]: a for a in tab("acquisition")}
    tre = {t["tree_id"]: t for t in tab("tree")}
    rows = []
    for d in tab("decision"):
        a = acq[tre[d["tree_id"]]["acquisition"]]
        hd = src[d["court_id"]]["holding"]
        rows.append(dict(id=d["decision_id"], shard="s00", tree_id=d["tree_id"], path=os.path.join(os.path.abspath(hd), a["path"]),
                         source_sha256=a["source_sha256"], stated_provisions=None, count_kind="paragraph"))
    rows.sort(key=lambda r: r["id"])
    p = os.path.join(out, "source_map.jsonl")
    with open(p + ".new", "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, sort_keys=True) + "\n")
    os.replace(p + ".new", p)
    return "source_map.jsonl", len(rows)


def main_pin(commit):
    """-> the main commit this build contains (origin/main when it is an ancestor of the build commit), else None."""
    r = subprocess.run(["git", "-C", run.ROOT, "rev-parse", "origin/main"], capture_output=True, text=True)
    mc = r.stdout.strip()
    if r.returncode or not mc:
        return None
    a = subprocess.run(["git", "-C", run.ROOT, "merge-base", "--is-ancestor", mc, commit], capture_output=True)
    return {"commit": mc, "contained": a.returncode == 0, "compiler_ids_from": "main" if a.returncode == 0 else None}


def bundle(out, rerun, held_note):
    s00 = os.path.join(out, "s00")
    m = json.load(open(os.path.join(s00, "manifest.json")))
    rows = {}
    for f in sorted(os.listdir(os.path.join(s00, "tables"))):
        with open(os.path.join(s00, "tables", f)) as fh:
            rows[f[:-6]] = sum(1 for _ in fh)
    att = [json.loads(l) for l in open(os.path.join(s00, "attempts.jsonl"))]
    held = [a for a in att if a["status"] != "emitted"]
    cmp_ = json.load(open(os.path.join(out, "rerun_compare.json")))
    el, dl = os.path.join(out, "eligible.lst.gz"), os.path.join(out, "draw.lst")
    with gzip.open(el, "rt") as fh:
        n_el = sum(1 for _ in fh)
    src = json.load(open(os.path.join(out, "sources.json")))
    with gzip.open(el, "rt", encoding="utf-8") as fh:
        el_ids = [l.rstrip("\n") for l in fh]
    sa_ids = [l.rstrip("\n").split("\t", 1)[1] for l in open(dl, encoding="utf-8")]
    tl = os.path.join(out, "topups.lst")
    extra = [l.rstrip("\n").split("\t", 1)[1] for l in open(tl, encoding="utf-8")]
    report = os.path.join(out, "rule6.json")
    with open(report, encoding="utf-8") as fh:
        rule6 = json.load(fh)
    if rule6["commit"] != m["commit"] or rule6["implementation_digest"] != m["implementation_digest"]:
        raise ValueError("rule 6 evidence does not match this build")
    smap, n_map = source_map(out, s00, src)
    b = {"job": "glc-p6-courts", "branch": "glc-p6-courts", "stage": "B1", "bundle_version": 2,
         "commit": m["commit"], "worktree_dirty": m["worktree_dirty"],
         "harness": m["harness"]["commit"], "identity": idkeys.CORE_COMMIT,
         "main": main_pin(m["commit"]),
         "eligible": el_ids, "seed": SEED, "sample": sa_ids, "store": ["s00"], "source_map": smap,
         "source_map_rows": n_map, "topups": extra, "sample_all": sa_ids + extra,
         "topups_file": {"n": len(extra), "path": tl, "sha256": sha(tl),
                         "rule": "continue seeded stream after base draw; in COURTS order take sample of remaining "
                                 "eligible indices in listing order to reach min(600, eligible) per court; sort extras"},
         "rule6": rule6, "rule6_file": {"path": report, "sha256": sha(report)},
         "damaged_count_sources": [],
         "harness_detail": dict(m["harness"], planted_faults_commit="c51594e"),
         "ids": {"glc-core-id": idkeys.manifest()},
         "key_spec": idkeys.KEY_SPEC,
         "courts": list(COURTS), "sealed_excluded": {"coe-ecthr": "SEALED pending a rights review: never listed, opened or counted"},
         "sources": src,
         "ineligible_file": {"path": os.path.join(out, "ineligible.lst.gz"), "sha256": sha(os.path.join(out, "ineligible.lst.gz")),
                             "rule": "rows not drawable, decided before the draw from the held bytes and recorded acquisition; line court/decision_id<TAB>reason"},
         "eligible_file": {"path": el, "n": n_el, "sha256": sha(el),
                      "rule": "every decisions.csv row of the four courts whose held bytes have a commit, release, retrieval time or matching intake-ledger receipt; COURTS order then file order; line court/decision_id"},
         "sample_file": {"seed": SEED, "n": len(open(dl).read().splitlines()), "path": dl, "sha256": sha(dl),
                    "rule": "random.Random(seed).sample(range(n eligible), 2000), sorted; line index<TAB>court/decision_id"},
         "trees": {"path": s00, "digest": tree_digest(s00), "rows": rows, "outcome": m["outcome"],
                   "shard_checks": m["shard_checks"], "rerun_path": rerun},
         "held": {"n": len(held), "by_check": m.get("failures_by_check", {}), "note": held_note,
                  "ids": [a["id"] for a in held][:200]},
         "rerun": cmp_,
         "counts": counts_scope(),
         "replay": ("git clone /data/lint/glc.git X && cd X && git switch --detach %s && "
                    "cd compiler/frontends && GLCV_COMMIT=%s PYTHONPATH=$PWD:$PWD/../.. nice -n 10 /data/lint/venv/bin/python -m p6courts.b1 "
                    "rerun --out <writable copy of %s> --rerun <empty dir>" % (m["commit"], m["harness"]["commit"], out)),
         "built": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(os.path.getmtime(os.path.join(s00, "manifest.json")))),
         "note": "shard_checks are the builder's own run_all on the shard, not a verdict"}
    p = os.path.join(out, "bundle.json")
    with open(p + ".new", "w") as fh:
        json.dump(b, fh, sort_keys=True, indent=1)
    os.replace(p + ".new", p)
    print("bundle", p, sha(p)[:12])


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["build", "rerun", "bundle"])
    ap.add_argument("--corpora", default="/data/lint/jud/corpora")
    ap.add_argument("--out", default=STORE)
    ap.add_argument("--rerun", default="/data/lint/ast-scratch/glc-p6-courts/b1-rerun")
    ap.add_argument("--held-note", default="")
    a = ap.parse_args(argv)
    if a.cmd == "build":
        build(a.corpora, a.out)
    elif a.cmd == "rerun":
        build(a.corpora, a.rerun)
        res = compare(os.path.join(a.out, "s00"), os.path.join(a.rerun, "s00"))
        for f in ("eligible.lst.gz", "ineligible.lst.gz", "draw.lst", "topups.lst"):
            res["same_" + f] = sha(os.path.join(a.out, f)) == sha(os.path.join(a.rerun, f))
        with open(os.path.join(a.out, "rerun_compare.json"), "w") as fh:
            json.dump(res, fh, sort_keys=True, indent=1)
        print(json.dumps({k: v for k, v in res.items() if k != "differ"}))
    else:
        bundle(a.out, a.rerun, a.held_note)


if __name__ == "__main__":
    main()
