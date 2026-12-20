"""Summarise a landprov build scope: per unit and total counts from every shard's stats.jsonl, plus each
shard's manifest hash and any red shard-level validator check.  Missing verdicts are counted as unknown,
never as pass.  python -m compiler.frontends.landprov.summary --scope <gen dir> [--commit X]"""
import argparse, glob, hashlib, json, os, sys, time
from collections import Counter, defaultdict

F = ("acts", "emit", "held", "gap", "error", "profile", "empty", "validator_pass", "validator_fail",
     "validator_unknown", "replay_pass", "replay_fail", "replay_unknown", "sha_ok", "prov", "stated_body",
     "fewer", "nodes", "unparsed")


def summarise(scope):
    units, shards, failed = defaultdict(Counter), {}, Counter()
    for d in sorted(glob.glob(os.path.join(scope, "s[0-9]*"))):
        if d.endswith(".part") or not os.path.exists(os.path.join(d, "stats.jsonl")):
            continue
        raw = open(os.path.join(d, "manifest.json"), "rb").read()
        m = json.loads(raw)
        red = [x["check"] for x in m.get("validator_shard", []) if not x.get("ok")]
        shards[os.path.basename(d)] = dict(manifest_sha256=hashlib.sha256(raw).hexdigest(), host=m.get("host"),
                                           pins=m.get("pins"), red_shard_checks=red)
        for c in red:
            failed[c] += 1
        for l in open(os.path.join(d, "stats.jsonl")):
            s = json.loads(l)
            u = units[s["unit"]]
            u["acts"] += 1
            r = s.get("route")
            u[r] += 1
            if r != "emit":
                continue
            for k in ("validator", "replay"):
                v = s.get(k)
                u["%s_%s" % (k, v if v in ("pass", "fail") else "unknown")] += 1
            u["sha_ok"] += s.get("sha_ok") is True
            u["prov"] += s.get("provisions", 0)
            u["nodes"] += s.get("nodes", 0)
            u["unparsed"] += s.get("unparsed", 0)
            indexed = s.get("stated_legacy", s.get("stated"))
            if indexed is not None:
                body = indexed - s.get("stated_pre", 0)
                u["stated_body"] += body
                u["fewer"] += s.get("provisions", 0) < body
    tot = Counter()
    for u in units.values():
        tot.update(u)
    pick = lambda c: {k: c.get(k, 0) for k in F}
    return dict(units={k: pick(v) for k, v in sorted(units.items())}, total=pick(tot),
                shards=shards, red_shard_checks=dict(failed))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--scope", required=True)
    ap.add_argument("--commit")
    a = ap.parse_args(argv)
    out = dict(commit=a.commit, built=time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime()), **summarise(a.scope))
    p = os.path.join(a.scope, "SUMMARY.json")
    with open(p + ".tmp", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    os.replace(p + ".tmp", p)
    print(json.dumps(out["total"]), "red", out["red_shard_checks"], "shards", len(out["shards"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
