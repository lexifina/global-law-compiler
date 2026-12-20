"""Sum courts_refs5 outputs per (job, court) and cross-resolve case citations within the same court.
usage: crsum5.py <glob of cr5 json.gz> <out_summary.json>"""
import glob, gzip, json, collections, re, sys
TOK = re.compile(r"[0-9A-Z][0-9A-Z_./-]*\d")
def longest(s):
    t = [x for x in TOK.findall(s) if sum(c.isdigit() for c in x) >= 5]
    return max(t, key=len) if t else None
def summarise(docs):
    tot = collections.defaultdict(collections.Counter); cited = collections.defaultdict(collections.Counter)
    held = collections.defaultdict(dict); shards = collections.defaultdict(list)
    for d in docs:
        shards[d["job"]].append(d["tag"])
        for c, v in d["by_court"].items():
            k = "%s|%s" % (d["job"], c)
            tot[k]["refs"] += v["refs"]; tot[k]["decisions"] += v["decisions"]
            for a, b in v["counts"].items():
                if a != "refs": tot[k][a] += b
            for a, b in v["cited"].items(): cited[c][a] += b
        for tid, did, ks, c in d["held"]:
            for x in filter(None, map(longest, ks)): held[c].setdefault(x, tid)
    strict = {}
    for c, cc in cited.items():
        s = collections.Counter()
        for t, n in cc.items():
            s["cited"] += n; x = longest(t)
            if x and x in held[c]: s["strict_same_court_match"] += n
        strict[c] = dict(s)
    return {"by_court": {k: dict(v) for k, v in tot.items()}, "strict": strict,
            "held_per_court": {c: len(v) for c, v in held.items()},
            "shards": {j: sorted(v) for j, v in shards.items()}}
if __name__ == "__main__":
    out = summarise(json.load(gzip.open(f)) for f in sorted(glob.glob(sys.argv[1])))
    json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
    for k, v in sorted(out["by_court"].items()): print(k, v["refs"], v["decisions"])
