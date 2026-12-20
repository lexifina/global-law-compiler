"""Build one shard of a held publisher collection.
usage: python -m compiler.frontends.publisher.run --collection NAME --out DIR [--shard N] [--run RUN]
Shard N holds manifest rows [N*2000, (N+1)*2000) in manifest order. Writes manifest.json, tables/,
blobs/, stats.jsonl (one line per emitted tree), attempts.jsonl (one line per manifest row: held,
error or emitted) and verdicts.json (validator checks and the per-tree byte replay, separately)."""
import argparse, hashlib, json, os, platform, socket, subprocess, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
sys.path.insert(0, ROOT)
from compiler.frontends.publisher import idkeys as keys   # identity core contract (pinned, untracked copy)
from glcv.bundle import Bundle
from glcv.checks import Index, run_all, replay_tree, sha as _sha, bare
from compiler.frontends.publisher import adapter, profiles, sources
from compiler.frontends.publisher.scan import ScanError

SHARD = 2000


def finish(b):
    """content and subtree keys (the UK pilot's finish, unchanged)."""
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


def replay_each(ix):
    """Per-tree byte replay verdict (same rule as C03_replay): tree_id -> (ok, reason)."""
    nr = {}
    for r in ix.b.rows("notread"):
        sp = r.get("span")
        if sp:
            nr.setdefault(sp[0], []).append((sp[1], sp[2]))
    out = {}
    for tid, t in ix.trees.items():
        root = ix.by_key.get(t.get("root_key"))
        if root is None:
            out[tid] = (False, "no root"); continue
        rebuilt, gaps = replay_tree(ix, root)
        why = None
        for txt, b_ in rebuilt.items():
            data = ix.text_bytes(txt) or b""
            if data.strip() != b_.strip() or _sha(data) != bare(txt):
                why = "replay differs"
        for g in gaps:
            if not any(s <= g[1] and g[2] <= e for s, e in nr.get(g[0], [])):
                why = why or "unclassified interval"
        out[tid] = (why is None, why)
    return out


def commit():
    try:
        return subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True,
                              timeout=30).stdout.strip() or None
    except Exception:
        return None


def file_sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def build(name, shard, run, rows=None, held=None):
    c = sources.COLLECTIONS[name]
    P = profiles.PROFILES[c["fmt"]]
    rows = rows if rows is not None else sources.manifest(name)
    if held is None:                  # held works: the rows given, unless the caller names the full holding
        held = {sources.work_of(name, r[c["id"]]) for r in rows}
    part = rows[shard * SHARD:(shard + 1) * SHARD]
    out, stats, attempts = {}, [], []
    for r in part:
        oid = r[c["id"]]
        p = sources.path_of(name, r)
        a = dict(id=oid, path=r["path"])
        try:
            with open(p, "rb") as f:
                data = f.read()
        except OSError as e:
            a.update(state="not_held", error=type(e).__name__); attempts.append(a); continue
        t0 = time.time()
        try:
            tid, st = adapter.emit(out, sources.record(name, r, held, data), data, P, held, keys, run)
        except (ScanError, RecursionError, ValueError) as e:
            a.update(state="error", error=str(e)[:200]); attempts.append(a); continue
        st.update(id=oid, tree_id=tid, sha_ok=(sources.file_hash(name, data) == r[c["sha"]]),
                  ms=int(1000 * (time.time() - t0)))
        stats.append(st)
        a.update(state="emitted", tree_id=tid); attempts.append(a)
    blobs = out.pop("_blobs", {})
    b = Bundle(manifest={"key_spec": keys.REF_SPEC, "releasable": False, "run": run,
                         "parser": adapter.parser_name(P), "implementation": adapter.IMPL,
                         "inventory": [s["source_sha256"] for s in out.get("source", [])]},
               tables=out, blobs=blobs)
    return finish(b), stats, attempts, len(rows)


def verdicts(b, stats):
    """validator checks over the shard, and the per-tree byte replay, reported apart; a check that
    cannot run is a failure (run_all), a tree without a verdict is unknown, never a pass."""
    res, ix = run_all(b)
    val = {r["check"]: dict(ok=r["ok"], num=r["num"], den=r["den"], examples=[str(x)[:200] for x in r["examples"]])
           for r in res}
    per = replay_each(ix)
    fails = {}
    for s in stats:
        ok, why = per.get(s["tree_id"], (None, "unknown"))
        s["replay_ok"] = ok
        if not ok:
            fails[why] = fails.get(why, 0) + 1
    rep = dict(den=len(stats), passed=sum(1 for s in stats if s["replay_ok"] is True),
               unknown=sum(1 for s in stats if s["replay_ok"] is None), failures=fails)
    return dict(validator=val, validator_ok=all(v["ok"] for v in val.values()), byte_replay=rep)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--collection", required=True, choices=sorted(sources.COLLECTIONS))
    ap.add_argument("--out", required=True)
    ap.add_argument("--shard", type=int, default=0)
    ap.add_argument("--run", default="run-f-publisher-gen1")
    ap.add_argument("--label", help="family-wide shard name (default sNN of the collection shard)")
    a = ap.parse_args()
    t0 = time.time()
    name = a.collection
    c = sources.COLLECTIONS[name]
    mpath = sources.manifest_file(name)
    b, stats, attempts, nrows = build(name, a.shard, a.run)
    v = verdicts(b, stats)
    b.manifest.update(collection=name, shard=a.label or "s%02d" % a.shard,
                      collection_shard=a.shard, shard_size=SHARD, commit=commit(),
                      host=socket.gethostname(), threads=1, python=platform.python_version(),
                      input=dict(manifest=c.get("manifest_path") or os.path.join(c["root"], c["manifest"]), manifest_sha256=file_sha(mpath),
                                 rows=nrows, order="manifest row order"),
                      counts=dict(attempts=len(attempts),
                                  emitted=sum(1 for x in attempts if x["state"] == "emitted"),
                                  error=sum(1 for x in attempts if x["state"] == "error"),
                                  not_held=sum(1 for x in attempts if x["state"] == "not_held")),
                      evidence=dict(validator_ok=v["validator_ok"], byte_replay=v["byte_replay"],
                                    verdicts="verdicts.json"), digest=None)
    b.manifest["digest"] = b.digest()
    b.save(a.out)
    with open(os.path.join(a.out, "stats.jsonl"), "w") as f:
        for s in stats:
            f.write(json.dumps(s, sort_keys=True) + "\n")
    with open(os.path.join(a.out, "attempts.jsonl"), "w") as f:
        for s in attempts:
            f.write(json.dumps(s, sort_keys=True) + "\n")
    v["elapsed_s"] = round(time.time() - t0, 1)
    with open(os.path.join(a.out, "verdicts.json"), "w") as f:
        json.dump(v, f, sort_keys=True, indent=1)
    print(name, a.label or "s%02d" % a.shard, len(attempts), "rows", len(stats), "trees",
          b.manifest["counts"]["error"], "errors", "validator_ok", v["validator_ok"],
          "replay %d/%d" % (v["byte_replay"]["passed"], v["byte_replay"]["den"]), "%.1fs" % v["elapsed_s"])
    return 0 if v["validator_ok"] and v["byte_replay"]["passed"] == len(stats) else 1


if __name__ == "__main__":
    sys.exit(main())
