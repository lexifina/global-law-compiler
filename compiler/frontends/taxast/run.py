"""Import every upstream tax tree of one snapshot, export it again and compare bytes.

python -m compiler.frontends.taxast.run <snapshot dir> <out dir> [--limit N]
<snapshot dir> holds ast/ (trees and ast/src), global/ and meta3.jsonl (the upstream listing).
Writes trees.jsonl, nodes.jsonl.gz, ids.jsonl, quarantine.jsonl, opaque.jsonl, summary.json.
Read only on the snapshot. One process; run under nice.
"""
import gzip
import hashlib
import json
import os
import sys
from collections import Counter

from . import exporter, ids, importer, spans

SRC_PREFIX = os.environ.get("TAXAST_SRC", "src/")


def resolve_source(snap, s):
    if s is None:
        return None
    if s.startswith("/"):
        cand = [os.path.join(snap, "ast/src", s[len(SRC_PREFIX):])] if s.startswith(SRC_PREFIX) else []
    else:
        cand = [os.path.join(snap, "global", s), os.path.join(snap, "ast/src", s)]
    for c in cand:
        if os.path.isfile(c):
            return c
    return None


def id_list_sha(idl):
    return hashlib.sha256(ids.lp(idl)).hexdigest()


def one(snap, snapshot, meta, out):
    f = meta["file"]
    raw = open(os.path.join(snap, "ast", f), "rb").read()
    rec = {"file": f, "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw)}
    if rec["sha256"] != meta.get("sha256"):
        return dict(rec, status="quarantine", reason="file sha256 differs from listing")
    try:
        doc = json.loads(raw)
    except ValueError as e:
        return dict(rec, status="opaque", reason="not JSON: %s" % e)
    if not isinstance(doc, dict) or doc.get("format") != "taxast/1":
        return dict(rec, status="opaque", reason="not a taxast/1 tree (data side file)")
    sp = resolve_source(snap, doc["source"].get("file"))
    sb = open(sp, "rb").read() if sp else None
    try:
        r = importer.import_tree(raw, f, snapshot, sb, meta)
    except importer.IntegrityError as e:
        return dict(rec, status="quarantine", reason="integrity: %s" % e)
    # stored form: JSON lines; the round trip reads the stored form back, not the objects
    lines = [json.dumps(n, ensure_ascii=False) for n in r["nodes"]]  # key order is payload: never sort_keys
    back = [json.loads(x) for x in lines]
    again = exporter.dumps(exporter.export_imported(back, sb))
    rt = again == raw
    # scoped id -> occurrence -> scoped id
    occ, coll, lost = {}, 0, 0
    for n in back:
        t = n["ext"].get("tax", {})
        if "id" in t:
            k = ids.scoped_id(snapshot, f, t["id"])
            if k in occ:
                coll += 1
            occ[k] = n["node_key"]
    by_key = {n["node_key"]: n for n in back}
    for k, nk in occ.items():
        if ids.scoped_id(snapshot, t_file(by_key[nk], f), by_key[nk]["ext"]["tax"]["id"]) != k:
            lost += 1
    up_ids = [n["id"] for n in doc["nodes"]]
    my_ids = [n["ext"]["tax"]["id"] for n in sorted((n for n in back if "seq" in n["ext"].get("tax", {})),
                                                     key=lambda n: n["ext"]["tax"]["seq"])]
    for x in lines:
        out["nodes"].write(x + "\n")
    out["ids"].write(json.dumps({"file": f, "n": len(up_ids), "tilde": sum("~" in i for i in up_ids),
                                 "sha_upstream": id_list_sha(up_ids), "sha_core": id_list_sha(my_ids)}) + "\n")
    for nid, why in r["faults"]:
        out["q"].write(json.dumps({"file": f, "id": nid, "fault": why}, ensure_ascii=False) + "\n")
    rec.update(status="imported", nodes=len(doc["nodes"]), rows=len(r["nodes"]), roundtrip=rt,
               id_collisions=coll, id_lost=lost, ids_equal=up_ids == my_ids,
               gaps=r["tree"]["gaps"], tree_key=r["tree"]["tree_id"], faults=len(r["faults"]),
               counters=r["tree"]["counters"], eligible=r["tree"]["counters"]["eligible"],
               checks=dict(Counter(r["checks"].values())), cc=doc.get("cc"), act=doc.get("act"),
               lang=doc.get("lang"), fault_names=dict(Counter(w for _, w in r["faults"])), text=r["tree"]["text"], source=sp and os.path.relpath(sp, snap))
    return rec


def t_file(row, f):
    return f  # every row of one import carries the file of its root (ext.tax.file on the root)


def main(argv):
    snap, outd = argv[0], argv[1]
    limit = int(argv[argv.index("--limit") + 1]) if "--limit" in argv else None
    snapshot = os.path.basename(os.path.normpath(snap))
    os.makedirs(outd, exist_ok=True)
    metas = [json.loads(x) for x in open(os.path.join(snap, "meta3.jsonl"))][:limit]
    out = {"nodes": gzip.open(os.path.join(outd, "nodes.jsonl.gz"), "wt", encoding="utf-8"),
           "ids": open(os.path.join(outd, "ids.jsonl"), "w"),
           "q": open(os.path.join(outd, "quarantine.jsonl"), "w", encoding="utf-8")}
    tot = Counter()
    checks = Counter()
    faults = Counter()
    with open(os.path.join(outd, "trees.jsonl"), "w", encoding="utf-8") as tf:
        for m in metas:
            rec = one(snap, snapshot, m, out)
            tf.write(json.dumps(rec, ensure_ascii=False) + "\n")
            tot["files"] += 1
            tot["status:" + rec["status"]] += 1
            if rec["status"] == "imported":
                tot["trees"] += 1
                tot["nodes"] += rec["nodes"]
                tot["rows"] += rec["rows"]
                tot["roundtrip_ok"] += rec["roundtrip"]
                tot["ids_equal"] += rec["ids_equal"]
                tot["id_collisions"] += rec["id_collisions"]
                tot["id_lost"] += rec["id_lost"]
                tot["faults"] += rec["faults"]
                tot["eligible_trees"] += rec["eligible"]
                for k, v in rec["counters"].items():
                    if k != "eligible":
                        tot["counter:" + k] += v
                faults.update(rec["fault_names"])
                for g in rec["gaps"]:
                    tot["gap:" + g.split(":")[0]] += 1
                checks.update(rec["checks"])
    for v in out.values():
        v.close()
    exact = sum(v for k, v in checks.items() if k in spans.EXACT)
    approx = sum(v for k, v in checks.items() if k in spans.APPROX)
    s = {"snapshot": snapshot, "totals": dict(tot), "span_checks": dict(checks), "faults": dict(faults),
         "span_exact": exact, "span_approx": approx, "span_exact_set": list(spans.EXACT),
         "span_approx_set": list(spans.APPROX), "importer": ids.IMPORTER_VERSION, "hash_encoding": ids.HASH_ENCODING}
    json.dump(s, open(os.path.join(outd, "summary.json"), "w"), indent=1, sort_keys=True)
    print(json.dumps(s, sort_keys=True))


if __name__ == "__main__":
    main(sys.argv[1:])
