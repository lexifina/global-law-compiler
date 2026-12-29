"""Build decision trees for one court into shards s00, s01, ... of up to 2,000 source files.

Each shard holds manifest.json, tables/, blobs/ and stats.jsonl (one line per tree). Every tree is
also checked alone with glcv run_all: its validator verdict (all checks) and its byte-replay verdict
(C01_replay_source, C03_replay) go into stats.jsonl and are counted in the shard manifest, with the
failing checks named. Unknown is never a pass: a check that cannot run counts as failed."""
import argparse, gzip, hashlib, json, os, re, socket, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
sys.path.insert(0, os.path.join(ROOT, "compiler", "frontends"))
from compiler.ids import keys as K
from glcv.bundle import Bundle
from glcv.checks import Index, run_all
from courts2 import common, rules_br_tst, rules_tr, rules_hr
from courts2.exact import court_checks

SHARD = 2000
REPLAY = ("C01_replay_source", "C03_replay", "C03_replay_exact")
COURTS = {
    "br-tst": dict(rules=rules_br_tst, holding="jud/corpora/br-tst", authority="official_copy",
                   licence="not_recorded", types=lambda raw: "judgment" if (raw or "").lower() == "acórdão" else "other"),
    "tr-danistay": dict(rules=rules_tr, holding="jud/corpora/tr-danistay", authority="third_party",
                        licence="CC0-1.0", types=lambda raw: "judgment" if (raw or "").lower() == "karar" else "other"),
    "hr-vsrh": dict(rules=rules_hr, holding="jud/corpora/hr-vsrh", authority="official_copy",
                    licence="public-domain-official-text (HR copyright act exclusion; arrangement CC0-1.0)",
                    commit="01d4bfe40563d6d3d62824605d4c56fcbfd79d41", types=rules_hr.decision_type),
}


# Terms and rights as held for each court (FLAG-70117). Unknown rights are stated as unknown and
# the build is not releasable; nothing is presumed.
TERMS = {
    "hr-vsrh": dict(terms_ref={"where": "jud/corpora/hr-vsrh/SOURCE.md", "read": "2026-12-16",
                               "sha256": "0202079fbf9133d19cd9aaee427bc74a6dc7c1536d74b192bb64310b561251ea"},
                    rights={"hold": "yes", "process_internal": "yes", "show_explorer": "unknown",
                            "release_outside": "unknown"}),
    "br-tst": dict(terms_ref={"where": "jud/corpora/br-tst/README.md", "read": "2026-12-16",
                              "sha256": "4e3ee3b6abe3fdd4c0c34f4b2791ef88480d253ee2e7a54ff8f595d8dc4e66db"},
                   rights={"hold": "yes", "process_internal": "unknown", "show_explorer": "unknown",
                           "release_outside": "unknown"}),
    "tr-danistay": dict(terms_ref={"where": "turkey-law repository licence, commit a3442863", "read": None,
                                   "sha256": None, "note": "not re-read in this build"},
                        rights={"hold": "yes", "process_internal": "unknown", "show_explorer": "unknown",
                                "release_outside": "unknown"}),
}


def implementation_digest():
    """SHA-256 over the front end's sources (sorted file names, each name, a NUL and its bytes)."""
    h, d = hashlib.sha256(), os.path.dirname(os.path.abspath(__file__))
    for fn in sorted(f for f in os.listdir(d) if f.endswith(".py")):
        with open(os.path.join(d, fn), "rb") as f:
            h.update(fn.encode() + b"\0" + hashlib.sha256(f.read()).digest())
    return h.hexdigest()


def finish(b):
    ix = Index(b)
    for n in ix.nodes:
        n["content_key"] = K.content_key(ix.own_words(n))
    def sk(n):
        ch = ix.children.get(n["node_key"], [])
        parts = [(c["kind"], sk(c)) for c in ch]
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        n["subtree_key"] = K.subtree_key(n["content_key"], n["kind"], parts, not_read=unread)
        return n["subtree_key"]
    sys.setrecursionlimit(20000)
    for t in b.rows("tree"):
        sk(ix.by_key[t["root_key"]])
    return b


def bundle(out, run):
    out = dict(out)
    blobs = out.pop("_blobs", {})
    return finish(Bundle(manifest={"key_spec": common.KEY_SPEC, "core_pin": common.CORE_PIN, "releasable": False, "run": run,
                                   "parser": common.PARSER, "implementation": common.IMPL,
                                   "inventory": [s["source_sha256"] for s in out.get("source", [])]},
                         tables=out, blobs=blobs))


def record(court, r):
    c = COURTS[court]
    rec = dict(court_id=court, key=r["decision_id"], path=r["_path"], holding=c["holding"],
               licence=c["licence"], authority=c["authority"], retrieved_from=r.get("official_url") or None,
               decision_type=c["types"](r.get("decision_type")), date=r.get("date") or None,
               sha256=r.get("sha256") or None)
    rec.update(revision_of(court, r))
    rec.update(TERMS[court])
    rv = rec.get("commit") or rec.get("release")
    if rv:
        rec["retrieval_basis"] = ("repository commit " if rec.get("commit") else "release ") + rv
    return rec


TR_COMMIT = "a3442863794ae57c89a22a2b043a0c766de43107"  # held turkey-law copy (pinned row by row)
HEX40 = re.compile(r"\b[0-9a-f]{40}\b")


def revision_of(court, r):
    """{commit|release: value} from the court's fixed pin or the csv's source column; {} when the
    source names no commit or release (such rows get no tree: the error is recorded)."""
    c, s = COURTS[court], r.get("source") or ""
    if r.get("release"):
        return {"release": r["release"]}
    if c.get("commit"):
        return {"commit": c["commit"]}
    if court == "tr-danistay" and (s.startswith("Held Turkey-law copy") or s.startswith("Danıştay Karar Arama")):
        return {"commit": TR_COMMIT}
    if court == "br-tst" and ("RepoJus snapshot" in s or s.startswith("Brazil-law held TST PDF text snapshot")):
        m = HEX40.search(s)
        if m:
            return {"commit": m.group(0)}
    return {}


def verdict(results):
    failed = [x["check"] for x in results if not x["ok"]]
    rep = [x["check"] for x in results if x["check"] in REPLAY and not x["ok"]]
    missing = [c for c in REPLAY if c not in {x["check"] for x in results}]
    rep += missing; failed += missing  # a replay check that did not run is not a pass
    return failed, rep


def build_shard(court, recs, run, minter=None):
    """minter: common.Minter (work and expression keys); a fresh in-memory one if None."""
    minter = minter or common.Minter()
    out, stats = {}, []
    for r in recs:
        rec = record(court, r)
        if "_file" in r:  # bulk: the held file's bytes, unchanged
            with open(r["_file"], "rb") as f:
                src = f.read()
        else:
            src = r["_text"].encode("utf-8")
        one = {}
        try:
            tid, st = common.emit(one, minter, run, rec, src, COURTS[court]["rules"])
        except Exception as e:  # recorded, never a pass
            stats.append(dict(id=rec["key"], error=repr(e)[:200], valid=False, replay=False)); continue
        tb = bundle(one, run)
        res = run_all(tb)[0] + court_checks(tb)
        failed, rep = verdict(res)
        st.update(id=rec["key"], valid=not failed, replay=not rep, failed_checks=failed,
                  examples={x["check"]: [str(e)[:160] for e in x["examples"][:2]] for x in res if not x["ok"]})
        stats.append(st)
        for t, rows in one.items():
            if t == "_blobs":
                out.setdefault("_blobs", {}).update(rows)
            else:
                out.setdefault(t, []).extend(rows)
    return bundle(out, run), stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--court", required=True, choices=sorted(COURTS))
    ap.add_argument("--sample", required=True, help="jsonl.gz of csv rows with _path and _text")
    ap.add_argument("--out", required=True)
    ap.add_argument("--run", default="run-courts2-dev")
    ap.add_argument("--first-shard", type=int, default=0, help="number of the first shard written (s%02d)")
    ap.add_argument("--registry", help="registry file (append-only) for work and expression keys; "
                    "in memory if absent")
    ap.add_argument("--idcount", help="idcount.json from premint.py (official ids one-to-one per court)")
    ap.add_argument("--frozen", action="store_true", help="the registry was preminted: mint nothing new")
    ap.add_argument("--pin", help="json file with the input pins (csv sha256, rows, row range), copied to the manifest")
    a = ap.parse_args()
    t0 = time.time()
    recs = [json.loads(l) for l in gzip.open(a.sample, "rt", encoding="utf-8")]
    recs = sorted((r for r in recs if r.get("court_id") == a.court), key=lambda r: r["decision_id"])
    pin = json.load(open(a.pin, encoding="utf-8")) if a.pin else None
    commit = subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    st = subprocess.run(["git", "-C", ROOT, "status", "--porcelain", "compiler"], capture_output=True, text=True)
    dirty = st.returncode != 0 or bool(st.stdout.strip())   # not known to be clean when git cannot tell
    if not a.registry:
        ap.error("--registry is required: published keys need the shared binding store")
    minter = common.Minter(a.registry, frozen=a.frozen)
    if a.idcount:
        common.load_id_counts(a.idcount)
    impl = implementation_digest()
    for k in range(0, len(recs), SHARD):
        part = recs[k:k + SHARD]
        d = os.path.join(a.out, "s%02d" % (a.first_shard + k // SHARD))
        ts = time.time()
        b, stats = build_shard(a.court, part, a.run, minter)
        shard_res = run_all(b)[0] + court_checks(b)
        cnt = lambda f: sum(1 for s in stats if s.get(f))
        fails = {}
        for s in stats:
            for c in s.get("failed_checks", []) + (["error"] if "error" in s else []):
                fails[c] = fails.get(c, 0) + 1
        b.manifest.update(court=a.court, sources=len(part), host=socket.gethostname(), threads=1,
                          commit=commit, worktree_dirty=dirty, input=os.path.basename(a.sample),
                          elapsed_s=round(time.time() - ts, 1),
                          per_tree=dict(trees=cnt("tree_id"), validator_pass=cnt("valid"), replay_pass=cnt("replay"),
                                        errors=sum(1 for s in stats if "error" in s), failures_by_check=fails),
                          shard_checks={x["check"]: [x["num"], x["den"], bool(x["ok"])] for x in shard_res})
        if pin:
            b.manifest["input_pin"] = pin
        b.manifest.update(implementation_digest=impl, shard_digest=b.digest(), bind_head=minter.head(),
                          registry_head=minter.reg.head(), id_counts=(a.idcount and os.path.basename(a.idcount)),
                          id_counts_sha256=(a.idcount and hashlib.sha256(open(a.idcount, "rb").read()).hexdigest()))
        b.save(d)
        with open(os.path.join(d, "stats.jsonl"), "w") as f:
            for s in stats:
                f.write(json.dumps(s, sort_keys=True) + "\n")
        print(d, len(part), "valid", cnt("valid"), "replay", cnt("replay"), "fails", fails)
    print("elapsed_s", round(time.time() - t0, 1), "exit 0")


if __name__ == "__main__":
    main()
