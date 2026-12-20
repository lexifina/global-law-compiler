"""B1 baseline bundle for the publisher family (work/glc/B1.md): one pinned commit, a seeded sample of
2,000 eligible inputs drawn over the whole family, the sample built at that commit into one shard s00
(manifest.json, tables/, blobs/, stats.jsonl), and the builder's own computation of the checks (a
self-test; the verdict is the verifier's).
Eligible inputs: every manifest row of every held collection in sources.COLLECTIONS, named
"<collection>:<official_id>" (manifest rows are unique ids), listed in id order. Sample:
random.Random(SEED).sample(eligible in id order, n), listed in id order (the redraw rule of the harness
reader glcv.baseline); one global draw, no per-collection forcing. Held works for citation resolution come from the FULL manifests."""
from __future__ import annotations
import argparse, hashlib, json, os, random, subprocess, sys, time
from compiler.frontends.publisher import run as R
from compiler.frontends.publisher import sources, adapter
from glcv.bundle import Bundle

SEED0 = 20261216005                # first seed of the precommitted rule (ASSIGN 09:35:32Z)
SEED = SEED0                       # the seed used (set by pick_seed; bundle "seed")
SEED_LABEL = "glc-f-publisher/B1/5"
MAX_TRIES = 50
# Pinned before the build (ORCH ruling 09:45Z; ASSIGN 09:46:30Z): eligible order and stated-ID set hashes.
PRECOMMIT = "/data/lint/ast-store/glc-f-publisher/b1-precommit-B1-5/PRECOMMIT.json"
PRECOMMIT_SHA256 = "5d4b079ebbd0412ab3e5d147d997add07a4f2b6229e493b8a0467f9499143799"
ELIGIBLE_SHA256 = "6cd6e469beb779df58a5b04814adf6040a63bf0fc17aa45bd152853b98fe3177"
STATED_SHA256 = "a7c2633c259abe6c39fd5b10064a01af1f93531b0c22e91c93493e3093d3db70"
N = 2000
HARNESS = "f523c07910aa38355e7dbeb3f8383a3e51081e3f"   # glc-verify head (FLAG-10222)
IDENTITY = "9499c8f977519c4ae0bcb4434e87d58f23015093"   # main commit compiler/ids is read from
IDS = {"main": IDENTITY}
OUT = "/data/lint/ast-store/glc-f-publisher/b1"
RUN = "b1-f-publisher"


def rank(seed, iid):
    return hashlib.sha256(("%s\0%s" % (seed, iid)).encode()).hexdigest()


def draw(ids, n=N, seed=SEED):
    """random.Random(seed).sample(the distinct ids in id order, n) (all when fewer), listed in id order."""
    el = sorted(set(ids))
    return sorted(random.Random(seed).sample(el, n) if len(el) > n else el)


def pick_seed(ids, stated_ids, seed0=SEED0, n=N, tries=MAX_TRIES):
    """Precommitted rule (ASSIGN 09:35:32Z): the plain draw with seed0; only when it holds no id with a
    stated count, seed0+1, +2, ... The rule looks only at whether stated ids are present, never at any check
    outcome. -> (seed, [(seed tried, stated ids in its draw)])."""
    tried = []
    for k in range(tries):
        sd = seed0 + k
        got = sum(1 for i in draw(ids, n, sd) if i in stated_ids)
        tried.append((sd, got))
        if got:
            return sd, tried
    raise ValueError("no seed in %d tries draws a stated id" % tries)


def stated_ids(man):
    """Eligible ids whose manifest row states a provision count."""
    out = set()
    for name, rows in man.items():
        c = sources.COLLECTIONS[name]
        if not c.get("stated"):
            continue
        out.update("%s:%s" % (name, r[c["id"]]) for r in rows if sources._int(r.get(c["stated"])) is not None)
    return out


def list_hash(ids):
    return hashlib.sha256("".join(p + "\n" for p in ids).encode()).hexdigest()


def eligible():
    """-> (ids, {collection: manifest rows}, {collection: held works})."""
    ids, man, held = [], {}, {}
    for name in sorted(sources.COLLECTIONS):
        c = sources.COLLECTIONS[name]
        rows = sources.manifest(name)
        man[name] = rows
        held[name] = {sources.work_of(name, r[c["id"]]) for r in rows}
        ids.extend("%s:%s" % (name, r[c["id"]]) for r in rows)
    return ids, man, held


def build(sample, man, held):
    """One bundle over the drawn rows: built per collection (shard 0 of the drawn subset, held from the
    full manifest), tables and blobs merged in collection order."""
    want = {}
    for iid in sample:
        name, oid = iid.split(":", 1)
        want.setdefault(name, set()).add(oid)
    tables, blobs, stats, attempts, parsers, per = {}, {}, [], [], {}, {}
    for name in sorted(want):
        c = sources.COLLECTIONS[name]
        rows = [r for r in man[name] if r[c["id"]] in want[name]]
        assert len(rows) <= R.SHARD and len(rows) == len(want[name])
        b, st, at, _ = R.build(name, 0, RUN, rows=rows, held=held[name])
        for t, rr in b.tables.items():
            tables.setdefault(t, []).extend(rr)
        blobs.update(b.blobs)
        for s in st:
            s["collection"] = name
        for a in at:
            a["collection"] = name
        stats += st
        attempts += at
        parsers[name] = b.manifest["parser"]
        per[name] = dict(drawn=len(rows), emitted=len(st), manifest_rows=len(man[name]),
                         manifest_sha256=sources.manifest_sha(name))
    m = {"key_spec": R.keys.REF_SPEC, "releasable": False, "run": RUN, "parser": parsers,
         "implementation": adapter.IMPL, "inventory": [s["source_sha256"] for s in tables.get("source", [])]}
    return Bundle(manifest=m, tables=tables, blobs=blobs), stats, attempts, per, want


def _w(path, text):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


def _jl(rows):
    return "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in rows)


def key_rows(b):
    """tree keys (tree_id -> root node key) and node keys (node_key -> content, subtree key)."""
    return ({t["tree_id"]: t.get("root_key") for t in b.rows("tree")},
            {n["node_key"]: (n.get("content_key"), n.get("subtree_key")) for n in b.rows("node")})


def count_check(stats):
    """Check 4 evidence: per drawn tree whose source states a count (CA bill_sections, USLM and DE
    provisions in the manifest), the stated count against the provisions in the tree. Trees whose
    source states no count (the Senate AKN files) are listed apart, never counted as passes."""
    with_c = [s for s in stats if s.get("stated") is not None]
    eq = [s for s in with_c if s["provisions"] == s["stated"]]
    exc = [dict(id="%s:%s" % (s["collection"], s["id"]), stated=s["stated"], provisions=s["provisions"])
           for s in with_c if s["provisions"] != s["stated"]]
    by = {}
    for s in stats:
        d = by.setdefault(s["collection"], dict(trees=0, stated=0, equal=0))
        d["trees"] += 1
        if s.get("stated") is not None:
            d["stated"] += 1
            d["equal"] += s["provisions"] == s["stated"]
    return dict(trees=len(stats), stated=len(with_c), equal=len(eq),
                ratio=round(len(eq) / len(with_c), 5) if with_c else None,
                no_stated_count=len(stats) - len(with_c), exceptions=exc, by_collection=by)


def sha_file(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--harness", default=HARNESS)
    ap.add_argument("--at", help="store folder the bundle is published at, if built elsewhere and copied (default --out)")
    a = ap.parse_args()
    t0 = time.time()
    s00 = os.path.join(a.out, "sample", "s00")
    os.makedirs(s00, exist_ok=True)
    ids, man, held = eligible()
    global SEED
    st = sorted(stated_ids(man))
    if list_hash(sorted(set(ids))) != ELIGIBLE_SHA256 or list_hash(st) != STATED_SHA256:
        raise SystemExit("eligible or stated set differs from the precommitment; not building")
    SEED, tried = pick_seed(ids, set(st))
    sample = draw(ids, N, SEED)
    b, stats, attempts, per, want = build(sample, man, held)
    v = R.verdicts(b, stats)
    b.manifest.update(shard="s00", shard_size=R.SHARD, commit=R.commit(), harness_commit=a.harness,
                      ids=IDS, sample=dict(seed=SEED, label=SEED_LABEL, n=len(sample), sha256=list_hash(sample)),
                      input=per, counts=dict(attempts=len(attempts),
                                             emitted=sum(1 for x in attempts if x["state"] == "emitted"),
                                             error=sum(1 for x in attempts if x["state"] == "error"),
                                             not_held=sum(1 for x in attempts if x["state"] == "not_held")),
                      evidence=dict(validator_ok=v["validator_ok"], byte_replay=v["byte_replay"],
                                    verdicts="verdicts.json"), digest=None)
    b.manifest["digest"] = b.digest()
    b.save(s00)
    _w(os.path.join(s00, "stats.jsonl"), _jl(stats))
    _w(os.path.join(s00, "attempts.jsonl"), _jl(attempts))
    _w(os.path.join(s00, "verdicts.json"), json.dumps(v, sort_keys=True, indent=1))
    # the saved shard, reloaded, is what the self-check reads
    from glcv.checks import run_all
    from glcv import accept
    L = Bundle.load(s00)
    res = run_all(L)
    res = res[0] if isinstance(res, tuple) else res
    self_check = {r["check"]: [r["num"], r["den"], bool(r["ok"])] for r in res}
    bad = {r["check"]: [str(x)[:160] for x in (r["examples"] or [])[:3]] for r in res if not r["ok"]}
    b2, stats2, _, _, _ = build(sample, man, held)
    b2.manifest.update({k: b.manifest[k] for k in b.manifest if k != "digest"})
    b2.manifest["digest"] = b2.digest()
    b2.save(os.path.join(a.out, "rerun", "s00"))
    t1, n1 = key_rows(L)
    t2, n2 = key_rows(b2)
    keys = dict(trees=len(t1), nodes=len(n1), rerun_tree_keys_equal=t1 == t2, rerun_node_keys_equal=n1 == n2,
                rerun_tree_ids_equal=sorted(s["tree_id"] for s in stats) == sorted(s["tree_id"] for s in stats2),
                rerun_bundle_digest_equal=b2.digest() == L.digest())
    pl = accept.planted_row(L, None, scope="live")
    cc = count_check(stats)
    src = []
    for s in stats:
        name = s["collection"]
        c = sources.COLLECTIONS[name]
        row = next(r for r in man[name] if r[c["id"]] == s["id"])
        p = sources.path_of(name, row)   # the copy read (GLC_PUB_ROOT_*); the path listed is the held one
        src.append(dict(id="%s:%s" % (name, s["id"]), tree_id=s["tree_id"], source_sha256=sha_file(p),
                        path=os.path.join(c["root"], row["path"]),
                        shard="s00", stated_provisions=s.get("stated"),
                        count_basis=("manifest:" + c["stated"]) if c.get("stated") else "none stated"))
    _w(os.path.join(a.out, "sources.jsonl"), _jl(src))
    _w(os.path.join(a.out, "eligible.txt"), "".join(p + "\n" for p in sorted(ids)))
    _w(os.path.join(a.out, "stated.txt"), "".join(p + "\n" for p in st))
    _w(os.path.join(a.out, "sample.txt"), "".join(p + "\n" for p in sample))
    _w(os.path.join(a.out, "counts.json"), json.dumps(cc, indent=1, ensure_ascii=False))
    at = a.at or a.out
    s00_at = os.path.join(at, "sample", "s00")
    bundle = {
        "job": "glc-f-publisher", "branch": "glc-f-publisher", "stage": "B1",
        "commit": R.commit(), "harness": a.harness, "identity": IDENTITY, "ids": IDS,
        "eligible": sorted(ids), "eligible_sha256": list_hash(sorted(ids)),
        "seed": SEED, "sample": list(sample), "store": ["sample/s00"], "source_map": "sources.jsonl",
        "rerun_store": "rerun", "host": os.uname().nodename,
        "eligible_info": {"path": os.path.join(at, "eligible.txt"), "n": len(ids), "sha256": list_hash(sorted(ids)),
                     "rule": "every manifest row of the held publisher collections (sources.COLLECTIONS), "
                             "id <collection>:<official_id>, listed in id order",
                     "by_collection": {k: len(v_) for k, v_ in sorted(man.items())}},
        "sample_info": {"seed": SEED, "label": SEED_LABEL, "n": len(sample), "path": os.path.join(at, "sample.txt"),
                   "sha256": list_hash(sample), "rule": "random.Random(seed).sample(eligible in id order, n), listed in id order; one global draw",
                   "seed_rule": "precommitted ASSIGN 09:35:32Z: first seed from %d whose draw holds at least one stated id" % SEED0,
                   "seeds_tried": [dict(seed=x, stated_in_draw=g) for x, g in tried],
                   "stated_set": {"path": os.path.join(at, "stated.txt"), "n": len(st), "sha256": list_hash(st),
                                  "rule": "eligible ids whose source manifest row has an integer in the collection's stated column"},
                   "precommit": {"path": PRECOMMIT, "sha256": PRECOMMIT_SHA256, "eligible_sha256": ELIGIBLE_SHA256,
                                 "stated_sha256": STATED_SHA256, "posted": "2026-12-16T09:46:30Z"},
                   "by_collection": {k: len(v_) for k, v_ in sorted(want.items())}},
        "trees": {"path": s00_at, "digest": L.digest(), "rows": {t: len(r) for t, r in sorted(L.tables.items())},
                  "sources": os.path.join(at, "sources.jsonl")},
        "keys": keys,
        "byte_replay": v["byte_replay"],
        "counts": dict(cc, basis="manifest stated count per source file (CA bill_sections; USLM, DE provisions); "
                                 "the Senate AKN files state none", detail=os.path.join(at, "counts.json")),
        "planted": {k: pl.get(k) for k in ("status", "value", "den", "measured_on", "not_rejected", "inapplicable")
                    if k in pl} if isinstance(pl, dict) else str(pl),
        "self_check": self_check, "self_check_bad": bad,
        "replay": "cd <clone at commit> && git archive %s compiler/tests/glcv compiler/tests/fixtures | tar -x -C <harness dir> "
                  "&& PYTHONPATH=.:<harness dir>/compiler/tests nice -n 10 /data/lint/venv/bin/python -m "
                  "compiler.frontends.publisher.b1 --out <dir>  (compiler/ids from main %s)" % (a.harness, IDENTITY),
        "machine": os.uname().nodename,
        "seconds": round(time.time() - t0, 1), "built": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "note": "self_check is the builder's own computation, not a verdict. Built on " + os.uname().nodename + " under nice 10 "
                "from copies of the drawn files and the four manifests (same bytes, hashes in sources.jsonl). harness f523c07 is the glc-verify head (FLAG-10222). rerun/s00 "
                "(written to rerun/s00) is a second build of the same sample at the same commit on the same host.",
    }
    _w(os.path.join(a.out, "bundle.json"), json.dumps(bundle, indent=1, ensure_ascii=False, default=str))
    print(json.dumps({k: bundle[k] for k in ("commit", "sample_info", "keys", "counts", "planted", "self_check_bad",
                                             "byte_replay")}, default=str)[:3500])


if __name__ == "__main__":
    main()
