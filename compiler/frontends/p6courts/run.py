"""Build P6 decision trees into shards s00, s01, ... of up to 2,000 source files.

python -m p6courts.run --corpora /data/lint/jud/corpora --courts fr-cass,nl-hr --out <gen dir> --run <id>
  [--limit N per court] [--sample K per court, spread evenly] [--first-shard 0]

Shards run continuously across courts. Each shard holds manifest.json, tables/, blobs/, stats.jsonl
(one line per emitted tree) and attempts.jsonl (one line per listed source: emitted, held or error).
Every tree is checked alone with glcv run_all; a tree is emitted only when the replay checks pass and
no other check fails. The sealed holding (coe-ecthr) and any holding with SEALED.md are refused before
any listing."""
import argparse, csv, json, os, socket, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
sys.path.insert(0, os.path.join(ROOT, "compiler", "frontends"))
from glcv import keys  # noqa: F401  (harness reference keys, not used for emitted keys)
from p6courts import idkeys
from glcv.bundle import Bundle
from glcv.checks import Index, run_all
from p6courts import adapter, holdings, resolve, verdicts, SEALED_NAMES, COURTS

SHARD = 2000
REQUIRED = ("C01_replay_source", "C03_replay")
TYPES = {"fr-cass": {"ARRET": "judgment", "ORDONNANCE": "order", "AVIS": "advisory_opinion"},
         "nl-hr": {},
         "pl-nsa": {"wyrok": "judgment", "postanowienie": "order"},
         "de-bverwg": {"U": "judgment", "URTEIL": "judgment", "B": "order", "BESCHLUSS": "order"}}
NSA_COMMIT = "595f2301210eb513c392b437153aa2c5f6683240"
# Download ledgers of the Rechtspraak Open Data intake (bulk Europe-A delivery, 14 Dec 2026): one line per
# fetched body, "<sha256>\t<official content URL>". A held copy whose bytes and ECLI match a ledger line has a
# recorded acquisition; any other copy without commit or release is held back (no file dates stand in).
NL_LEDGER_DIR = os.environ.get("P6_NL_LEDGER_DIR", "/data/lint/work/judicial/bulk/europe-a")
_NL_LEDGER = None


def nl_ledger():
    global _NL_LEDGER
    if _NL_LEDGER is None:
        _NL_LEDGER = {}
        d = NL_LEDGER_DIR
        for n in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if n.startswith("nl") and n.endswith(".sha"):
                with open(os.path.join(d, n), encoding="utf-8", errors="replace") as fh:
                    for line in fh:
                        p = line.rstrip("\n").split("\t")
                        if len(p) >= 2 and len(p[0]) == 64:
                            _NL_LEDGER.setdefault(p[0], (n, p[1]))
    return _NL_LEDGER


def nl_receipt(rec, digest):
    """Release evidence for a Dutch copy from the intake ledger, or None."""
    from urllib.parse import unquote
    hit = nl_ledger().get(digest)
    ecli = (rec.get("official_identifier") or "").upper()
    if not hit or not ecli or not unquote(hit[1]).upper().endswith("ID=" + ecli):
        return None
    return "Rechtspraak Open Data intake, bulk Europe-A delivery 2026-12-14; SHA-256 logged in %s for %s" % hit


class Sealed(Exception):
    pass


def holding_dir(corpora, court):
    if court in SEALED_NAMES:
        raise Sealed(court + " is sealed")
    d = os.path.join(corpora, court)
    if os.path.exists(os.path.join(d, "SEALED.md")):
        raise Sealed(court + " has SEALED.md")
    return d


def dtype(court, raw):
    raw = (raw or "").strip()
    if court == "nl-hr":
        return "judgment"
    if court == "pl-nsa":
        w = raw.split(" ")[0].lower() if raw else ""
        return TYPES[court].get(w, "other")
    return TYPES[court].get(raw.upper(), "other")


def record(court, r):
    """Acquisition facts per row of decisions.csv (licence and authority as the holding records them)."""
    src = r.get("source") or ""
    f = r.get("file") or ""
    rec = dict(court_id=court, key=r["decision_id"], holding="jud/corpora/" + court,
               decision_type=dtype(court, r.get("decision_type")), date=r.get("date") or None,
               official_identifier=r.get("official_identifier") or "", case_number=r.get("case_number") or "", retrieved_from=r.get("official_url") or None)
    if court == "fr-cass":
        rec.update(path=f, licence="Licence Ouverte (Etalab)", authority="official", robots_state="bulk_release",
                   release="Freemium_cass_global_20261108-140000 + listed deltas (RELEASES.csv)")
    elif court == "nl-hr":
        rec.update(path=f, licence="Rechtspraak Open Data (copyright notice per official Atom feed)",
                   authority="official", media_type="application/xml" if f.endswith(".xml") else "text/plain")
    elif court == "pl-nsa":
        rec.update(path=f or "text/%s.txt" % r["decision_id"], authority="third_party", commit=NSA_COMMIT,
                   licence=("CC-BY-4.0 (packaging); original publisher CBOSA" if "CC BY" in src or "CC-BY" in src
                            else "packaging licence not stated; original publisher CBOSA"))
    elif court == "de-bverwg":
        if "Fobbe" in src:
            rec.update(licence="CC0-1.0", authority="third_party", release="Fobbe CE-BVerwG 2024-03-13")
        elif f.endswith(".md"):
            rec.update(licence="as recorded: NeuRIS testphase v1 (no licence line held)", authority="official",
                       release="NeuRIS testphase v1")
        else:
            rec.update(licence="as recorded: official bverwg.de publication (no licence line held)", authority="official")
        rec["path"] = f
    if rec.get("media_type") is None:
        rec["media_type"] = "text/markdown" if rec["path"].endswith(".md") else "text/plain"
    return rec


def listing(corpora, court, limit=None, sample=None):
    d = holding_dir(corpora, court)
    csv.field_size_limit(1 << 30)
    with open(os.path.join(d, "decisions.csv"), newline="", encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(fh)]
    if sample:
        step = max(1, len(rows) // sample)
        rows = rows[::step][:sample]
    if limit:
        rows = rows[:limit]
    return d, rows


def finish(b):
    ix = Index(b)
    for n in ix.nodes:
        n["content_key"] = idkeys.content_key(ix.own_words(n))
    def sk(n):
        parts = [(c["kind"], sk(c)) for c in sorted(ix.children.get(n["node_key"], []), key=lambda c: c["ord"])]
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        n["subtree_key"] = idkeys.subtree_key(n["content_key"], n["kind"], parts, unread)
        return n["subtree_key"]
    sys.setrecursionlimit(20000)
    for t in b.rows("tree"):
        sk(ix.by_key[t["root_key"]])
    return b


# Keys in these rows (t:, n:, c:, b:) are computed in the parser from the pinned core files; they are
# draft keys until the core derives or binds them on promotion (FLAG-70224). Manifest only: no digest
# in adapter.SPEC covers run.py, so tree_ids do not change.
KEY_STATE = {"status": "draft", "fields": ["tree.tree_id", "node.node_key", "node.content_key", "node.subtree_key"],
             "canonical": False, "promotion": "core-derived rows or a pinned reversible binding to canonical t, n, c, b"}


def bundle(out, run):
    out = dict(out)
    blobs = out.pop("_blobs", {})
    return finish(Bundle(manifest={"key_spec": idkeys.KEY_SPEC, "identity": idkeys.manifest(), "releasable": False, "run": run,
                                   "key_state": KEY_STATE,
                                   "parser": adapter.PARSER, "implementation": adapter.IMPL,
                                   "inventory": [s["source_sha256"] for s in out.get("source", [])]},
                         tables=out, blobs=blobs))


_CORPUS = []


def held_corpus():
    """The held works that resolved references may name (resolve.held_works), as a validator corpus."""
    if not _CORPUS:
        from glcv.accept import Corpus
        c = Corpus()
        c.works.update(resolve.held_works())
        _CORPUS.append(c)
    return _CORPUS[0]


def judge(out, run, method):
    """-> (verdict, failing checks, replay verdict) for one tree's rows."""
    res, _ = run_all(bundle(out, run), held_corpus())
    rows = [dict(check=r["check"], ok=r["ok"], den=r["den"]) for r in res]
    asr = method == "as_received"
    have = {r["check"] for r in rows if r["den"]}
    app = {"C01_replay_source": asr, "C03_replay": True}
    if not asr and "C01_replay_source" in have:
        app["C01_replay_source"] = True     # a replay row that ran must pass; it is never ignored
    exp = {k: 1 for k in REQUIRED}
    rep = verdicts.classify([r for r in rows if r["den"] or r["ok"] is False], REQUIRED, app, exp)
    failed = sorted(r["check"] for r in rows if r["ok"] is False)
    val = "fail" if failed else "pass"
    return verdicts.combine(rep, val), failed, rep


def merge(into, out):
    for t, rows in out.items():
        if t == "_blobs":
            into.setdefault("_blobs", {}).update(rows)
        elif t == "source":  # a source is its bytes: identical bytes are one source row
            have = into.setdefault(t, [])
            seen = {s["source_sha256"] for s in have}
            for s in rows:
                if s["source_sha256"] not in seen:
                    have.append(s); seen.add(s["source_sha256"])
        else:
            into.setdefault(t, []).extend(rows)


def build_shard(items, run, d):
    """items: [(court, holding dir, csv row)]. Writes the shard into d; returns its outcome."""
    t0 = time.time()
    allout, stats, attempts, fails = {}, [], [], {}
    for court, hd, r in items:
        rec = record(court, r)
        one = {}
        try:
            with open(os.path.join(hd, rec["path"]), "rb") as fh:
                src = fh.read()
            if court == "nl-hr" and not (rec.get("commit") or rec.get("release")):
                import hashlib
                rel = nl_receipt(rec, hashlib.sha256(src).hexdigest())
                if rel:
                    rec["release"] = rel
            t1 = time.time()
            tid, st = adapter.emit(one, idkeys, run, rec, src)
            v, failed, rep = judge(one, run, st["method"])
            st["sha_ok"] = (rep == "pass")   # replay of the source bytes (C01/C03) as a bool, never null
            if not (rec.get("commit") or rec.get("release") or rec.get("retrieved_at")):
                v = "fail"
                if "C01_acquisition" not in failed:
                    failed.append("C01_acquisition")
        except Exception as e:  # recorded, never silent
            attempts.append(dict(id=r["decision_id"], court=court, status="error", complete=False,
                                 error=type(e).__name__ + ": " + str(e)[:200]))
            continue
        for c in failed:
            fails[c] = fails.get(c, 0) + 1
        if v == "pass":
            merge(allout, one)
            st.update(id=r["decision_id"], court=court, ms=round((time.time() - t1) * 1000, 1))
            stats.append(st)
            attempts.append(dict(id=r["decision_id"], court=court, status="emitted", complete=True, tree_id=tid))
        else:
            attempts.append(dict(id=r["decision_id"], court=court, status="held", complete=False,
                                 verdict=v, replay=rep, failed=failed))
    # decision citations against the held decisions of the citing court (FLAG-60111, K06): after every
    # tree is judged alone, before the shard checks
    cats = {}
    for court, hd, _ in items:
        if court not in cats:
            cats[court] = holdings.court_table(hd)
    hold = holdings.apply(allout, allout.get("_blobs", {}), cats) if stats else {}
    b = bundle(allout, run)
    res, _ = run_all(b, held_corpus()) if stats else ([], None)
    outcome = verdicts.shard_outcome([r["decision_id"] for _, _, r in items], attempts, 0)
    b.manifest.update(courts=sorted({c for c, _, _ in items}), host=socket.gethostname(),
                      elapsed_s=round(time.time() - t0, 1), outcome=outcome, failures_by_check=fails,
                      shard_checks={x["check"]: [x["num"], x["den"], x["ok"]] for x in res},
                      corpus=list(resolve.CORPUS_DIRS),
                      holdings=hold,
                      sources=[{"court": c, "holding": "jud/corpora/" + c} for c in sorted({c for c, _, _ in items})])
    b.save(d)
    with open(os.path.join(d, "stats.jsonl"), "w") as fh:
        for st in stats:
            fh.write(json.dumps(st, sort_keys=True, ensure_ascii=False) + "\n")
    with open(os.path.join(d, "attempts.jsonl"), "w") as fh:
        for a in attempts:
            fh.write(json.dumps(a, sort_keys=True, ensure_ascii=False) + "\n")
    return outcome, b.manifest["shard_checks"]


def git_state():
    """(commit, worktree dirty) of the checkout that builds; ("", True) when git cannot tell."""
    try:
        commit, status = (subprocess.run(["git", "-C", ROOT] + args, capture_output=True, text=True, check=True).stdout.strip()
                          for args in (["rev-parse", "HEAD"], ["status", "--porcelain", "compiler"]))
    except (OSError, subprocess.CalledProcessError):
        return "", True
    return commit, bool(status)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpora", default="/data/lint/jud/corpora")
    ap.add_argument("--courts", default=",".join(COURTS))
    ap.add_argument("--out", required=True)
    ap.add_argument("--run", required=True)
    ap.add_argument("--limit", type=int)
    ap.add_argument("--sample", type=int)
    ap.add_argument("--first-shard", type=int, default=0)
    ap.add_argument("--only-shards", default="", help="comma list of shard numbers to build (others skipped)")
    a = ap.parse_args(argv)
    items = []
    for court in [c for c in a.courts.split(",") if c]:
        if court not in COURTS:
            raise SystemExit("not a P6 court: " + court)
        hd, rows = listing(a.corpora, court, a.limit, a.sample)   # raises Sealed before any listing
        items += [(court, hd, r) for r in rows]
    only = {int(x) for x in a.only_shards.split(",") if x}
    commit, dirty = git_state()
    for k in range(0, len(items), SHARD):
        n = a.first_shard + k // SHARD
        if only and n not in only:
            continue
        d = os.path.join(a.out, "s%02d" % n)
        part = items[k:k + SHARD]
        outcome, checks = build_shard(part, a.run, d)
        mp = os.path.join(d, "manifest.json")
        m = json.load(open(mp))
        m.update(commit=commit, worktree_dirty=dirty, input={"listed": len(part), "first": part[0][2]["decision_id"],
                                                            "last": part[-1][2]["decision_id"]})
        with open(mp + ".new", "w") as fh:
            json.dump(m, fh, sort_keys=True, indent=1)
        os.replace(mp + ".new", mp)
        bad = [c for c, v in checks.items() if not v[2]]
        print("s%02d" % n, json.dumps({k2: outcome[k2] for k2 in ("listed", "emitted", "held", "error", "publish")}),
              "shard_fail=" + ",".join(bad), flush=True)


if __name__ == "__main__":
    main()
