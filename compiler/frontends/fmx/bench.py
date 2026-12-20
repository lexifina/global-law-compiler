"""P3 acceptance "A" on a frozen benchmark: consecutive consolidated versions of EU acts.
usage: python -m compiler.frontends.fmx.bench --scope scope-eu.tsv --shard DIR [--shard DIR ...] --out DIR
The scope lists (work|language, from, to) pairs; a tree belongs to work celex.split('-')[0] + '|' + language
and its version is the expression day without dashes. The newer view of each pair is aligned to the older
one (tree_view prev), so unlabelled siblings keep their address across insertions and deletions.
Memory: one streaming pass splits a shard's node table into one file per tree in a scratch folder under
--out (deleted at the end); text blobs are read from disk on demand; only the two trees of the pair being
compared are held at a time. A rerun after an interruption skips the pairs already in pairs.partial.jsonl.
Writes pairs.jsonl (one line per pair) and rates.json."""
import argparse, csv, json, os, shutil, sys
from collections import Counter, defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
sys.path.insert(0, ROOT)
from glcv.bundle import Bundle
from glcv.checks import Index
from compiler.frontends.fmx.versions import tree_view, compare, rates

SMALL = ("tree", "text", "source", "acquisition", "rendition")


def scope(path):
    with open(path, encoding="utf-8") as f:
        return [(r["work_language"], r["from"], r["to"]) for r in csv.DictReader(f, delimiter="\t")]


class DiskBlobs(dict):
    """Blob store read on demand from a shard's blobs/ folder."""
    def __init__(self, d):
        super().__init__()
        self.d = d

    def __bool__(self):  # Bundle() replaces a falsy blob store with {}
        return True

    def __contains__(self, h):
        return bool(h) and os.path.isfile(os.path.join(self.d, h))

    def get(self, h, default=None):
        p = os.path.join(self.d, h) if h else None
        if not p or not os.path.isfile(p):
            return default
        with open(p, "rb") as f:
            return f.read()


def _rows(path):
    if not os.path.isfile(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def tree_key(t, language):
    ext = t.get("ext") or {}
    key = ext.get("celex", "").split("-")[0] + "|" + language
    day = (t.get("build_spec") or {}).get("expression", "").replace("-", "")
    return key, day


def shard_trees(d, want, language, scratch):
    """Split one shard's node table into one file per wanted tree (a single streaming pass).
    -> (small tables, manifest, {work: {day: tree}}, multi Counter)."""
    tdir = os.path.join(d, "tables")
    small = {t: _rows(os.path.join(tdir, t + ".jsonl")) for t in SMALL}
    with open(os.path.join(d, "manifest.json"), encoding="utf-8") as f:
        man = json.load(f)
    days, multi, names = defaultdict(dict), Counter(), {}
    for t in small["tree"]:
        k, day = tree_key(t, language)
        if k not in want:
            continue
        if day in days[k]:
            multi[k] += 1
            continue
        days[k][day] = t
        names[t.get("tree_id")] = "t%05d.jsonl" % len(names)
    os.makedirs(scratch, exist_ok=True)
    outs = {}
    try:
        with open(os.path.join(tdir, "node.jsonl"), encoding="utf-8") as f:
            for line in f:
                i = line.find('"tree_id":"')
                tid = line[i + 11:line.index('"', i + 11)] if i >= 0 else json.loads(line).get("tree_id")
                if tid not in names:
                    continue
                if tid not in outs:
                    if len(outs) > 200:
                        for o in outs.values():
                            o.close()
                        outs = {}
                    outs[tid] = open(os.path.join(scratch, names[tid]), "a", encoding="utf-8")
                outs[tid].write(line)
    finally:
        for o in outs.values():
            o.close()
    return small, man, days, multi, names


def pair_index(small, man, blobs, d, scratch, names, trees):
    """Index over just the given trees (their nodes read from the split files)."""
    tables = dict(small)
    tables["tree"] = list(trees)
    tables["node"] = [r for t in trees for r in _rows(os.path.join(scratch, names[t.get("tree_id")]))]
    return Index(Bundle(man, tables, blobs, d))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scope", required=True)
    ap.add_argument("--shard", action="append", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--language", default="en")
    a = ap.parse_args()
    pairs = scope(a.scope)
    by_work = defaultdict(list)
    for k, x, y in pairs:
        by_work[k].append((x, y))
    os.makedirs(a.out, exist_ok=True)
    scratch = os.path.join(a.out, ".split")
    pooled, done, multi, lines = Counter(), set(), Counter(), {}
    # resumable: finished pairs are appended to pairs.partial.jsonl and skipped on a rerun
    part = os.path.join(a.out, "pairs.partial.jsonl")
    if os.path.isfile(part):
        for r in _rows(part):
            p = (r["work"], r["frm"], r["to"])
            if p not in done:
                done.add(p)
                pooled.update(r["counts"])
                lines[p] = json.dumps(r, sort_keys=True)
    pf = open(part, "a", encoding="utf-8")
    try:
        for si, d in enumerate(a.shard):
            sd = os.path.join(scratch, "s%02d" % si)
            todo = {k for k, ps in by_work.items() if any((k, x, y) not in done for x, y in ps)}
            if not todo:
                continue
            small, man, days, m, names = shard_trees(d, todo, a.language, sd)
            multi.update(m)
            blobs = DiskBlobs(os.path.join(d, "blobs"))
            for k in sorted(days):
                for x, y in by_work[k]:
                    if (k, x, y) in done or x not in days[k] or y not in days[k]:
                        continue
                    to, tn = days[k][x], days[k][y]
                    ix = pair_index(small, man, blobs, d, sd, names, [to, tn])
                    vo = tree_view(ix, to)
                    c = compare(vo, tree_view(ix, tn, prev=vo))
                    del ix, vo
                    pooled.update(c)
                    done.add((k, x, y))
                    lines[(k, x, y)] = json.dumps(dict(work=k, frm=x, to=y, counts=c, rates=rates(c)), sort_keys=True)
                    pf.write(lines[(k, x, y)] + "\n")
                    pf.flush()
            shutil.rmtree(sd, ignore_errors=True)
    finally:
        pf.close()
        shutil.rmtree(scratch, ignore_errors=True)
    missing = [[k, x, y] for k, x, y in pairs if (k, x, y) not in done]
    with open(os.path.join(a.out, "pairs.jsonl"), "w", encoding="utf-8") as f:
        for p in pairs:
            if p in lines:
                f.write(lines[p] + "\n")
    os.remove(part)
    res = dict(pairs=len(pairs), compared=len(pairs) - len(missing), missing=missing,
               multi={k: v for k, v in multi.items() if v}, pooled_counts=pooled, pooled=rates(pooled))
    with open(os.path.join(a.out, "rates.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, sort_keys=True)
    print(json.dumps(dict(compared=res["compared"], missing=len(missing), pooled=res["pooled"])))


if __name__ == "__main__":
    main()
