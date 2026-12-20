"""Population summary of one generation of P1 UK bundles (one bundle per shard, sNN/).

usage: python -m frontends.clml.population GEN_DIR MANIFEST_TSV [--harness TESTS_DIR] [--shards LIST_DIR]

Reads only the bundles' stats.jsonl, tables/index_act.jsonl and tables/rendition.jsonl and the
frozen manifest; prints one JSON object. With --harness, also runs the acceptance contract's
checks (glcv.checks.run_all) on each shard bundle, with the corpus works taken from the manifest
(every manifest row is built in the generation; works equality is reported). With --shards, also the
per-shard outcome (attempts, emitted complete trees, held, errors, process exit; publishable only when
all hold) and per-tree verdicts with their applicable denominators (frontends.common.verdicts).
"""
import collections, glob, json, sys


def manifest_works(path):
    return {"w:gb/" + l.split("\t")[0] for l in open(path, encoding="utf-8")
            if l.strip() and not l.startswith("id\t")}


def summarise(gen, manifest):
    st = {}
    for f in sorted(glob.glob(gen + "/s*/stats.jsonl")):
        for l in open(f, encoding="utf-8"):
            s = json.loads(l); st[s["id"]] = s
    ok = [s for s in st.values() if "error" not in s]
    out = {"files": len(st), "errors": len(st) - len(ok),
           "stated_none": sum(1 for s in ok if s.get("stated") is None),
           "count_equal": sum(1 for s in ok if s.get("stated") is not None and s["stated"] == s.get("provisions")),
           "text_exact": sum(1 for s in ok if s.get("sha_ok")),
           "unparsed": sum(s.get("unparsed", 0) for s in ok),
           "nodes": sum(s.get("nodes", 0) for s in ok),
           "references": sum(s.get("references", 0) for s in ok)}
    works = set()
    for f in glob.glob(gen + "/s*/tables/rendition.jsonl"):
        for l in open(f, encoding="utf-8"):
            works.add(json.loads(l)["work"])
    m = manifest_works(manifest)
    out.update(works=len(works), manifest_works=len(m), works_equal=works == m)
    short = expl = 0; unexpl = []; basis = collections.Counter()
    for f in sorted(glob.glob(gen + "/s*/tables/index_act.jsonl")):
        for l in open(f, encoding="utf-8"):
            r = json.loads(l)
            if r.get("provisions") is None or r["act"] not in st:
                continue
            if st[r["act"]].get("provisions", 0) < r["provisions"]:
                short += 1
                if r.get("explanation"):
                    expl += 1
                    for v in ((r.get("crosswalk") or {}).get("unit_basis") or {}).values():
                        basis[v] += 1
                else:
                    unexpl.append(r["act"])
    out.update(legacy_shortfall=short, legacy_explained=expl, legacy_unexplained=len(unexpl),
               unexplained_examples=unexpl[:5], explanation_constructs=basis.most_common(8))
    return out


def harness(gen, manifest, tests_dir):
    sys.path.insert(0, tests_dir)
    from glcv.bundle import Bundle
    from glcv import checks
    from glcv.accept import Corpus
    c = Corpus(); c.works.update(manifest_works(manifest))
    shards = full = 0; fails = {}; agg = collections.defaultdict(lambda: [0, 0])
    for d in sorted(glob.glob(gen + "/s[0-9]*/")):
        res, _ = checks.run_all(Bundle.load(d.rstrip("/")), c)
        shards += 1; full += all(r["ok"] for r in res)
        for r in res:
            a = agg[r["check"]]; a[0] += r["num"] or 0; a[1] += r["den"] or 0
            if not r["ok"]:
                fails.setdefault(d, []).append(r["check"])
    return {"shards": shards, "shards_all_checks_pass": full, "failures": fails,
            "checks": {k: v for k, v in sorted(agg.items())}}


TREE_CHECKS = ("stated_count", "text_rebuilt_exact")


def tree_rows(s):
    """Replay rows of one emitted tree, each over one as-received text (den 1); the stated count applies
    only when the file states one."""
    rows = [{"check": "text_rebuilt_exact", "ok": s.get("sha_ok") is True, "den": 1}]
    app = {"text_rebuilt_exact": True, "stated_count": s.get("stated") is not None}
    if app["stated_count"]:
        rows.append({"check": "stated_count", "ok": s["stated"] == s.get("provisions"), "den": 1})
    return rows, app


def shards(gen, lists):
    """Per shard (lists/sNN.txt = the frozen shard list, gen/run/sNN.json = the process run record):
    verdicts.shard_outcome; per emitted tree: verdicts.classify over TREE_CHECKS with denominator 1."""
    from frontends.common.verdicts import classify, shard_outcome
    by, trees = {}, collections.Counter()
    tc = {k: {"applicable": 0, "pass": 0} for k in TREE_CHECKS}
    for lf in sorted(glob.glob(lists + "/s[0-9]*.txt")):
        sh = lf.rsplit("/", 1)[1][:-4]
        listed = open(lf, encoding="utf-8").read().split()
        att = []
        sp = gen + "/" + sh + "/stats.jsonl"
        for l in (open(sp, encoding="utf-8") if glob.glob(sp) else []):
            s = json.loads(l)
            if "error" in s:
                att.append({"id": s["id"], "status": "error"}); continue
            att.append({"id": s["id"], "status": "emitted", "complete": bool(s.get("tree_id"))})
            rows, app = tree_rows(s)
            trees[classify(rows, TREE_CHECKS, app, {k: 1 for k in TREE_CHECKS if app[k]})] += 1
            for r in rows:
                tc[r["check"]]["applicable"] += 1; tc[r["check"]]["pass"] += r["ok"]
        rp = gen + "/run/" + sh + ".json"
        code = json.load(open(rp)).get("exit_code") if glob.glob(rp) else None
        by[sh] = shard_outcome(listed, att, code)
    return {"shards": len(by), "publishable": sum(o["publish"] for o in by.values()),
            "by_shard": by, "trees": dict(trees), "tree_checks": tc}


if __name__ == "__main__":
    a = sys.argv[1:]
    res = summarise(a[0], a[1])
    if "--harness" in a:
        res["harness"] = harness(a[0], a[1], a[a.index("--harness") + 1])
    if "--shards" in a:
        res["shard_outcomes"] = shards(a[0], a[a.index("--shards") + 1])
    print(json.dumps(res, sort_keys=True))
