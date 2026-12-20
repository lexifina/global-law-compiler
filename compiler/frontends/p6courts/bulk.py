"""Bulk build of the P6 shards, one worker of W.

python bulk.py --out <gen dir> --run <id> --worker w --workers W [--max-load 40] [--shards a-b]

Lists every court once (same order as run.py: COURTS order, decisions.csv row order, shards of 2,000
continuous across courts), takes shards n with n % W == w, and builds each into <out>/.part/sNN; only a
complete shard is renamed to <out>/sNN (published). A shard already present in <out> is skipped. Before
each shard the 1-minute load is read; above --max-load the worker waits. The sealed holding is refused
by run.listing before any listing."""
import hashlib, argparse, json, os, sys, time, shutil
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from p6courts import run, COURTS


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpora", default="/data/lint/jud/corpora")
    ap.add_argument("--out", required=True)
    ap.add_argument("--run", required=True)
    ap.add_argument("--worker", type=int, required=True)
    ap.add_argument("--workers", type=int, required=True)
    ap.add_argument("--max-load", type=float, default=40.0)
    ap.add_argument("--shards", default="")
    a = ap.parse_args(argv)
    items = []
    for court in COURTS:
        hd, rows = run.listing(a.corpora, court)
        items += [(court, hd, r) for r in rows]
    lo, hi = (0, 10 ** 9)
    if a.shards:
        lo, hi = (int(x) for x in a.shards.split("-"))
    commit, dirty = run.subprocess.run(["git", "-C", run.ROOT, "rev-parse", "HEAD"], capture_output=True,
                                       text=True).stdout.strip(), False
    dirty = bool(run.subprocess.run(["git", "-C", run.ROOT, "status", "--porcelain", "compiler"],
                                    capture_output=True, text=True).stdout.strip())
    # the harness is an untracked fetched copy: pin it by the digest of its files
    hdir = os.path.join(run.ROOT, "compiler", "tests", "glcv")
    hd = hashlib.sha256()
    for fn in sorted(f for f in os.listdir(hdir) if f.endswith(".py")):
        hd.update(fn.encode() + b"\0" + open(os.path.join(hdir, fn), "rb").read() + b"\0")
    harness = {"files_sha256": hd.hexdigest(), "commit": os.environ.get("GLCV_COMMIT", "")}
    part_dir = os.path.join(a.out, ".part")
    os.makedirs(part_dir, exist_ok=True)
    for k in range(0, len(items), run.SHARD):
        n = k // run.SHARD
        if n % a.workers != a.worker or not lo <= n <= hi:
            continue
        name = "s%02d" % n
        final = os.path.join(a.out, name)
        if os.path.exists(final):
            continue
        while os.getloadavg()[0] > a.max_load:
            time.sleep(60)
        d = os.path.join(part_dir, name)
        if os.path.exists(d):
            shutil.rmtree(d)
        part = items[k:k + run.SHARD]
        t0 = time.time()
        outcome, checks = run.build_shard(part, a.run, d)
        mp = os.path.join(d, "manifest.json")
        m = json.load(open(mp))
        m.update(commit=commit, worktree_dirty=dirty, shard=name, harness=harness,
                 input={"listed": len(part), "first": part[0][2]["decision_id"], "last": part[-1][2]["decision_id"],
                        "courts": sorted({c for c, _, _ in part})})
        with open(mp + ".new", "w") as fh:
            json.dump(m, fh, sort_keys=True, indent=1)
        os.replace(mp + ".new", mp)
        os.rename(d, final)
        bad = [c for c, v in checks.items() if not v[2]]
        print(time.strftime("%H:%M:%SZ", time.gmtime()), name, round(time.time() - t0),
              json.dumps({x: outcome[x] for x in ("listed", "emitted", "held", "error", "publish")}),
              "shard_fail=" + ",".join(bad), flush=True)


if __name__ == "__main__":
    main()
