"""Old -> new tree and provision map between two generations of pdffam trees.

Answers FLAG-70274: every provision of the old generation is bound to the new
generation (same candidate key, same byte span under a new key) or marked
retired by a parser change; every new provision not in the old generation is
marked added. Trees are matched on (source id, sha256). Output: tree_map,
provision_map (gzip JSON lines) and MIGRATION.json (pins, hash versions,
parser commits, counts).
"""
import collections, glob, gzip, json, os


def _pkey(n):
    return n.get("provision_key") or (n.get("ext") or {}).get("provision_candidate")


def load(gen_dir):
    trees, prov = {}, collections.defaultdict(list)
    for sh in sorted(glob.glob(os.path.join(gen_dir, "s[0-9]*"))):
        for line in open(os.path.join(sh, "stats.jsonl")):
            r = json.loads(line)
            trees[(r["id"], r["sha256"])] = (r["tree_id"], os.path.basename(sh), r.get("provisions"))
        nf = os.path.join(sh, "tables", "node.jsonl")
        if not os.path.exists(nf):
            continue
        for line in open(nf):
            n = json.loads(line)
            if n.get("kind") != "provision":
                continue
            seg = tuple(tuple(s[:3]) for s in n["segments"])
            prov[n["tree_id"]].append((_pkey(n), n.get("label_raw"), seg, n["node_key"]))
    return trees, prov


def classify(old, new):
    """old, new: lists of (p, label, seg, node). Yields map rows (without tree ids)."""
    by_p = {x[0]: x for x in new}
    by_seg = {x[2]: x for x in new}
    bound = set()
    for p, lab, seg, nk in old:
        m = by_p.get(p)
        if m:
            st = "same_candidate_key" if m[2] == seg else "same_candidate_key_span_changed"
        elif seg in by_seg:
            m = by_seg[seg]
            st = "same_span_new_key"
        else:
            m, st = None, "retired_parser_change"
        if m:
            bound.add(m[3])
        yield {"old_p": p, "old_label": lab, "old_node": nk,
               "new_p_candidate": m[0] if m else None, "new_node": m[3] if m else None,
               "new_label": m[1] if m else None, "status": st}
    for x in new:
        if x[3] not in bound:
            yield {"old_p": None, "new_p_candidate": x[0], "new_node": x[3],
                   "new_label": x[1], "status": "added_parser_change"}


def _hash_version(gen_dir):
    for sh in sorted(glob.glob(os.path.join(gen_dir, "s[0-9]*"))):
        nf = os.path.join(sh, "tables", "node.jsonl")
        if os.path.exists(nf):
            # the first provision states where its key is; the first row is the root, which has none
            with open(nf) as f:
                rows = map(json.loads, f)
                first = next(rows)
                n = next((r for r in rows if r.get("kind") == "provision"), first)
            return {"subtree_key_prefix": n["subtree_key"][:2],
                    "provision_key_field": "provision_key" if "provision_key" in n or not n.get("ext", {}).get("identity_pending") else "ext.provision_candidate",
                    "identity_pending": (n.get("ext") or {}).get("identity_pending")}
    return {}


def migrate(old_dir, new_dir, out_dir, reason):
    t1, p1 = load(old_dir)
    t2, p2 = load(new_dir)
    os.makedirs(out_dir, exist_ok=True)
    c = collections.Counter()
    per_tree = collections.Counter()
    with gzip.open(os.path.join(out_dir, "tree_map.jsonl.gz"), "wt") as tm, \
         gzip.open(os.path.join(out_dir, "provision_map.jsonl.gz"), "wt") as pm:
        for k, (a, sa, na) in sorted(t1.items()):
            b = t2.get(k)
            row = {"source_id": k[0], "sha256": k[1], "old_tree": a, "old_shard": sa,
                   "new_tree": b[0] if b else None, "new_shard": b[1] if b else None,
                   "old_provisions": na, "new_provisions": b[2] if b else None}
            if not b:
                c["tree_retired"] += 1
                row["change"] = "retired"
                for r in classify(p1.get(a, ()), ()):
                    c[r["status"]] += 1
                    pm.write(json.dumps(dict(old_tree=a, new_tree=None, **r)) + "\n")
            else:
                c["tree_mapped"] += 1
                sts = collections.Counter()
                for r in classify(p1[a], p2[b[0]]):
                    sts[r["status"]] += 1
                    pm.write(json.dumps(dict(old_tree=a, new_tree=b[0], **r)) + "\n")
                c.update(sts)
                ch = "unchanged" if set(sts) <= {"same_candidate_key"} else (
                    "spans_only" if set(sts) <= {"same_candidate_key", "same_candidate_key_span_changed"} else "structure")
                row["change"] = ch
                row["statuses"] = dict(sts)
                per_tree[ch] += 1
            tm.write(json.dumps(row) + "\n")
        born = sorted(k for k in t2 if k not in t1)
        c["new_trees_unmapped"] = len(born)
        for k in born:
            for r in classify((), p2.get(t2[k][0], ())):
                c[r["status"]] += 1
                pm.write(json.dumps(dict(old_tree=None, new_tree=t2[k][0], **r)) + "\n")
    runs = {}
    for tag, d in (("old", old_dir), ("new", new_dir)):
        try:
            r = json.load(open(os.path.join(d, "run.json")))
            runs[tag] = {"dir": d, "commit": r.get("commit"), "pins": r.get("pins"), "extractor": r.get("extractor")}
        except OSError:
            runs[tag] = {"dir": d}
        runs[tag]["hash_version"] = _hash_version(d)
    summary = {"runs": runs, "reason": reason, "provisions": dict(c), "trees_by_change": dict(per_tree),
               "files": ["tree_map.jsonl.gz", "provision_map.jsonl.gz"],
               "note": "Trees matched on (source id, sha256). No provision is deleted: every old provision is bound or retired by a parser change."}
    tmp = os.path.join(out_dir, "MIGRATION.json.tmp")
    json.dump(summary, open(tmp, "w"), indent=1, sort_keys=True)
    os.replace(tmp, os.path.join(out_dir, "MIGRATION.json"))
    return summary


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("old"); ap.add_argument("new"); ap.add_argument("out")
    ap.add_argument("--reason", default="")
    a = ap.parse_args()
    s = migrate(a.old, a.new, a.out, a.reason)
    print(json.dumps({"provisions": s["provisions"], "trees_by_change": s["trees_by_change"]}))
