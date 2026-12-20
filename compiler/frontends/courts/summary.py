"""Summarise a generation of the family store: gen1/SHARDS.tsv (one line per shard) and gen1/summary.json
(per court and total), from the shard manifests and stats.jsonl lines only."""
import json, os, sys
from compiler.frontends.courts import bulk

def main(store=bulk.STORE):
    lines, per = [], {}
    for c in sorted(os.listdir(store)):
        cd = os.path.join(store, c)
        if not os.path.isdir(cd):
            continue
        for s in sorted(os.listdir(cd)):
            mp = os.path.join(cd, s, "manifest.json")
            if s.endswith(".tmp") or not os.path.exists(mp):
                continue
            m = json.load(open(mp))
            t, h = m["trees"], m["held"]
            stated = unparsed = refs = sha_ok = n = 0
            with open(os.path.join(cd, s, "stats.jsonl"), encoding="utf-8") as f:
                for ln in f:
                    r = json.loads(ln)
                    if "error" in r:
                        continue
                    n += 1; sha_ok += bool(r.get("sha_ok")); unparsed += bool(r.get("unparsed"))
                    refs += r.get("references") or 0; stated += r.get("stated") is not None
            p = per.setdefault(c, dict(shards=0, rows=0, trees=0, provisions=0, nodes=0, validator_ok=0,
                                       validator_ok_but_gap=0, retrieval_gap=0, replay_ok=0, sha_ok=0,
                                       trees_with_unparsed=0, references=0, stated=0, unresolved=0,
                                       held_form={}, csv_sha256=m["input"]["decisions_csv_sha256"],
                                       rows_in_table=m["input"]["rows_in_table"], commits=[]))
            p["shards"] += 1; p["rows"] += h["attempted"]; p["trees"] += t["emitted"]
            for k in ("provisions", "nodes", "validator_ok", "validator_ok_but_gap", "retrieval_gap", "replay_ok"):
                p[k] += t[k]
            p["sha_ok"] += sha_ok; p["trees_with_unparsed"] += unparsed; p["references"] += refs
            p["stated"] += stated; p["unresolved"] += h["unresolved"] + h["read_error"] + h["parse_error"]
            for k, v in t["held_form"].items():
                p["held_form"][k] = p["held_form"].get(k, 0) + v
            if m.get("commit") not in p["commits"]:
                p["commits"].append(m.get("commit"))
            lines.append("\t".join(str(x) for x in (c, s, h["attempted"], t["emitted"], t["validator_ok"],
                         t["retrieval_gap"], t["replay_ok"], t["provisions"], m["bundle_ok"], m.get("commit"),
                         m["input"]["selection"])))
    tot = {k: sum(p[k] for p in per.values()) for k in ("shards", "rows", "trees", "provisions", "nodes",
           "validator_ok", "validator_ok_but_gap", "retrieval_gap", "replay_ok", "sha_ok", "unresolved")}
    tot["units"] = len(per)
    hdr = "court\tshard\trows\ttrees\tvalidator_ok\tretrieval_gap\treplay_ok\tprovisions\tbundle_ok\tcommit\tselection\n"
    with open(os.path.join(store, "SHARDS.tsv.tmp"), "w") as f:
        f.write(hdr + "".join(l + "\n" for l in lines))
    os.replace(os.path.join(store, "SHARDS.tsv.tmp"), os.path.join(store, "SHARDS.tsv"))
    with open(os.path.join(store, "summary.json.tmp"), "w") as f:
        json.dump(dict(total=tot, courts=per), f, indent=1, sort_keys=True)
    os.replace(os.path.join(store, "summary.json.tmp"), os.path.join(store, "summary.json"))
    print(json.dumps(tot))

if __name__ == "__main__":
    main(*sys.argv[1:])
