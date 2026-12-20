"""us_blind_run.py <out_dir> <corpus_root> <gen_dir> [--sample N]: path-blind provision counts for us-sal-split.
Acts come from gen_dir/FILES.tsv.gz (col 3: act folder); each folder is read with us_blind.act_count (text only).
Tree counts come from gen_dir/s*/stats.jsonl (provisions, held acts have no line). Writes
<out>/us-sal-split.usblind.json (totals, agreement) and <out>/us-sal-split.usblind.jsonl.gz (one line per act that
differs, plus every coarse act). One process."""
import sys, os, json, gzip, glob, collections, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import us_blind

UNIT = "2:us-sal-split"


def main(out, root, gen, sample=None):
    acts = [l.rstrip("\n").split("\t")[2] for l in gzip.open(os.path.join(gen, "FILES.tsv.gz"), "rt")]
    acts = list(dict.fromkeys(acts))
    if sample:
        acts = sorted(acts, key=lambda a: hashlib.sha1(a.encode()).hexdigest())[:sample]
    tree = {}
    for p in sorted(glob.glob(os.path.join(gen, "s[0-9]*", "stats.jsonl"))):
        for l in open(p):
            d = json.loads(l)
            if d.get("route") == "emit" and "provisions" in d:
                tree[d["id"].split("/", 1)[1]] = d["provisions"]
    c, cls, diff = collections.Counter(), collections.Counter(), collections.Counter()
    tmp = os.path.join(out, "us-sal-split.usblind.jsonl.gz.tmp")
    with gzip.open(tmp, "wt") as g:
        for a in acts:
            d = os.path.join(root, a)
            files = {n: open(os.path.join(d, n), "rb").read() for n in os.listdir(d) if os.path.isfile(os.path.join(d, n))}
            b, rows = us_blind.act_count(files)
            for r in rows:
                cls[r[0]] += 1
                # reconciliation only (after the blind count): a pre/preamble file the reader finds operative
                if r[3].rsplit(".", 1)[0].lower() in ("pre", "preamble") and r[0] in ("whole", "body"):
                    c["pre_file_operative"] += 1
            coarse = sum(1 for r in rows if len(r[2]) > 1)
            c["acts"] += 1; c["blind"] += b; c["coarse_files"] += coarse
            t = tree.get(a)
            if t is None:
                c["held"] += 1; c["held_blind"] += b; continue
            c["trees"] += 1; c["tree"] += t; c["blind_on_trees"] += b
            k = "equal" if b == t else ("blind_more" if b > t else "blind_fewer")
            c[k] += 1; diff[b - t] += 1
            if k != "equal" or coarse:
                g.write(json.dumps({"act": a, "blind": b, "tree": t, "coarse_files": coarse,
                                    "classes": [r[0] for r in rows][:12],
                                    "files": [[r[3], r[0], r[1]] for r in rows][:12]}) + "\n")
    os.replace(tmp, tmp[:-4])
    res = {"unit": UNIT, "root": root, "gen": gen, "sample": sample, "counts": dict(c), "file_classes": dict(cls),
           "act_agree": round(c["equal"] / c["trees"], 4) if c["trees"] else None,
           "provision_ratio": round(c["blind_on_trees"] / c["tree"], 4) if c["tree"] else None,
           "delta_hist": {str(k): v for k, v in sorted(diff.items()) if abs(k) <= 5 or v >= 20}}
    p = os.path.join(out, "us-sal-split.usblind.json")
    json.dump(res, open(p + ".tmp", "w"), indent=1); os.replace(p + ".tmp", p)
    print(json.dumps({k: res[k] for k in ("counts", "file_classes", "act_agree", "provision_ratio")}))


if __name__ == "__main__":
    a = sys.argv[1:]
    s = None
    if "--sample" in a:
        i = a.index("--sample"); s = int(a[i + 1]); del a[i:i + 2]
    os.makedirs(a[0], exist_ok=True)
    main(a[0], a[1], a[2], s)
