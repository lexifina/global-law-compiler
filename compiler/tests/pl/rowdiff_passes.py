"""Compare the effect rows of two full passes by (shard, row index) on action, position, targets
and anchor. Run in a folder that holds full_<A>/out and full_<B>/out: rowdiff_passes.py <A> <B>.
Prints the manifest sums of both passes, the number of rows that differ and the first 60 of them;
writes all differing rows to /tmp/p4pl_d<A><B>.json. Not a test: pytest does not collect it."""
import json, glob, os, collections, sys
A, B = sys.argv[1], sys.argv[2]
def man(n):
    tot = collections.Counter(); st = collections.Counter(); k = 0
    for p in sorted(glob.glob("full_%s/out/s*/manifest.json" % n)):
        d = json.load(open(p)); k += 1
        for key, v in d.items():
            if isinstance(v, bool) or isinstance(v, str) and len(v) < 12 and key in ("status", "state", "ok"):
                st[(key, v)] += 1
            elif isinstance(v, int):
                tot[key] += v
            elif isinstance(v, dict):
                for k2, v2 in v.items():
                    if isinstance(v2, int) and not isinstance(v2, bool):
                        tot[key + "." + k2] += v2
    return k, dict(st), {a: b for a, b in tot.items() if b < 10**9}
for n in (A, B):
    k, st, tot = man(n)
    print("pass", n, "shards", k, st, str(tot)[:700])
    print("  stats lines", sum(sum(1 for _ in open(p)) for p in glob.glob("full_%s/out/s*/stats.jsonl" % n)))
def rows(n, sh):
    p = "full_%s/out/%s/tables/effect.jsonl" % (n, sh)
    return [json.loads(l) for l in open(p, encoding="utf-8")] if os.path.exists(p) else []
def key(r):
    e = r.get("ext") or {}
    return json.dumps([r.get("action"), r.get("position"), e.get("targets"), e.get("anchor")], ensure_ascii=False, sort_keys=True)
diff = []; na = nb = 0
for sh in sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob("full_%s/out/s*/manifest.json" % A)):
    a, b = rows(A, sh), rows(B, sh); na += len(a); nb += len(b)
    if len(a) != len(b):
        print("ROW COUNT DIFFERS", sh, len(a), len(b)); continue
    for i, (x, y) in enumerate(zip(a, b)):
        if key(x) != key(y):
            diff.append({"shard": sh, "row": i, "a": json.loads(key(x)), "b": json.loads(key(y))})
print("effect rows", na, nb, "differ", len(diff))
json.dump(diff, open("/tmp/p4pl_d%s%s.json" % (A, B), "w"), ensure_ascii=False)
def short(t):
    return "; ".join(" ".join((c[0] + " " + c[1]).strip() for c in p) for p in (t or []))[:230]
for d in diff[:60]:
    print(d["shard"], d["row"], "|", d["a"][0], d["a"][1] or "", "|", short(d["a"][2]), "|| ->", short(d["b"][2]),
          ("| anchor " + " ".join(c[1] for c in (d["a"][3] or [])) + " -> " + " ".join(c[1] for c in (d["b"][3] or []))) if d["a"][3] != d["b"][3] else "")
