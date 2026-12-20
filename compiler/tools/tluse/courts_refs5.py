"""Read-only: per court shard, count references by resolution/type/cited_as per court,
check spans, collect docket texts of case citations and the dockets of decisions held.
Court of a reference = court_id of the decision whose tree holds the reference's from_key
(from_key -> node.tree_id -> decision.court_id). Fix for FLAG-20203 (was: last decision row).
usage: courts_refs5.py <shard_dir> <job> <tag> <out.json.gz>"""
import sys, os, re, json, gzip, collections
def norm(s): return re.sub(r"[\s.]+", "", s).upper()
def run(d, job, tag):
    T = d + "/tables/"
    def op(n):
        p = T + n
        if os.path.exists(p + ".gz"): return gzip.open(p + ".gz", "rt")
        return open(p) if os.path.exists(p) else None
    held = []; tree_court = {}
    f = op("decision.jsonl")
    if f:
        for l in f:
            r = json.loads(l); c = r.get("court_id")
            tree_court[r["tree_id"]] = c
            ks = [v for _, v in r.get("official_ids") or []]
            row = (r.get("ext") or {}).get("row") or {}
            if row.get("case_number"): ks.append(row["case_number"])
            held.append([r["tree_id"], r["decision_id"], sorted({norm(k) for k in ks if k}), c])
    node_tree = {}
    f = op("node.jsonl")
    if f:
        rk = re.compile(r"\"node_key\":\s*\"([^\"]+)\""); rt = re.compile(r"\"tree_id\":\s*\"([^\"]+)\"")
        for l in f:
            m = rk.search(l); t = rt.search(l)
            if m: node_tree[m.group(1)] = t.group(1) if t else None
    cnt = collections.defaultdict(collections.Counter)
    cited = collections.defaultdict(collections.Counter); ex = []
    blobcache = {}
    def txt(s, a, b):
        p = d + "/blobs/" + s
        if s not in blobcache:
            if len(blobcache) > 64: blobcache.clear()
            blobcache[s] = open(p, "rb").read() if os.path.exists(p) else None
        t = blobcache[s]
        if t is None: return None
        if not (0 <= a < b <= len(t)): return ""
        return t[a:b].decode("utf8", "replace")
    f = op("reference.jsonl"); n = 0
    if f:
        for l in f:
            r = json.loads(l); n += 1
            fk = r.get("from_key") or ""
            if fk not in node_tree:
                court = "?unmapped"; cnt[court]["bad:from_key_not_in_tree"] += 1
            else:
                court = tree_court.get(node_tree[fk], "?no_decision_row")
            ty = (r.get("ext") or {}).get("type"); ca = r.get("cited_as")
            cnt[court]["%s|%s|%s|%s" % (r.get("resolution"), ty, ca, r.get("temporal_mode"))] += 1
            cnt[court]["refs"] += 1
            sp = r.get("span") or []
            t = txt(*sp) if len(sp) == 3 else None
            if t is None: cnt[court]["bad:no_blob"] += 1
            elif t.strip() == "": cnt[court]["bad:empty_or_out_of_range_span"] += 1
            if t and (ty == "case" or ca in ("docket", "reporter")): cited[court][norm(t)] += 1
            if t is not None and len(ex) < 40 and n % 97 == 1:
                ex.append({"ref_id": r["ref_id"], "court": court, "res": r.get("resolution"), "type": ty,
                           "cited_as": ca, "text": t[:120], "from_key": r.get("from_key"), "span": sp})
    dec = collections.Counter(c for *_, c in held)
    by_court = {c: {"refs": cnt[c]["refs"], "decisions": dec.get(c, 0), "counts": dict(cnt[c]),
                    "cited": dict(cited[c])} for c in set(cnt) | set(dec)}
    return {"schema": 5, "job": job, "tag": tag, "refs": n, "decisions": len(held),
            "by_court": by_court, "held": held, "ex": ex}
if __name__ == "__main__":
    d, job, tag, outf = sys.argv[1:5]
    o = run(d, job, tag)
    json.dump(o, gzip.open(outf, "wt"))
    print("ok", job, tag, o["refs"], o["decisions"], sorted(o["by_court"]))
