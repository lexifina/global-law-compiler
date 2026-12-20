"""Coverage of a repositories-per-act generation (pattern: glc-f-land-act c1c4b9f summary.py), from the shards' stats.jsonl lines and manifests only.

  python -m compiler.frontends.repo_prov.summary --scope <gen1> [--out SUMMARY.json]

Counts: units (in scope, with at least one tree), files by route, trees, provisions (tree and census),
sha_ok, held / quarantine reasons, per-tree byte replay and validator verdicts (reported separately: a missing verdict is
"unknown", never a pass), shard validator results, and the same by language (UNITS.json langs; a
unit with several languages counts in each) and for print-derived units (P8 row)."""
from __future__ import annotations

import argparse
import json
import os
from collections import Counter, defaultdict


def blank():
    return Counter()


def add(c, s):
    c["files"] += 1
    c["route_" + s.get("route", "unknown")] += 1
    if s.get("reason"):
        c["reason_" + s["reason"]] += 1
    if s.get("route") != "emit":
        return
    c["trees"] += 1
    c["provisions"] += s.get("provisions") or 0
    c["nodes"] += s.get("nodes") or 0
    legacy = s.get("stated_legacy", s.get("stated") if "stated_basis" not in s else None)
    if isinstance(legacy, int):
        c["stated_legacy"] += legacy
        c["stated_legacy_trees"] += 1
        c["provisions_match_legacy"] += s.get("provisions") == legacy
    if s.get("stated_basis") == "source" and isinstance(s.get("stated"), int):
        c["stated"] += s["stated"]
        c["stated_trees"] += 1
        c["provisions_match_stated"] += s.get("provisions") == s["stated"]
    c["sha_ok_" + {True: "true", False: "false"}.get(s.get("sha_ok"), "unknown")] += 1
    c["replay_" + (s.get("replay") or "unknown")] += 1
    c["validator_" + (s.get("validator") or "unknown")] += 1
    c["basic_pass"] += (s.get("sha_ok") is True and s.get("replay") == "pass" and s.get("validator") == "pass")
    c["whole_text"] += bool(s.get("whole_text"))
    c["with_divisions"] += bool(s.get("divisions"))
    c["unparsed"] += s.get("unparsed") or 0


def share(c):
    t = c.get("trees", 0)
    return {k: (round(c.get(k, 0) / t, 4) if t else None)
            for k in ("basic_pass", "sha_ok_true", "replay_pass", "validator_pass", "whole_text")}


def summarise(scope):
    doc = json.load(open(os.path.join(scope, "UNITS.json")))
    units = {e["unit"]: e for e in doc["units"]}
    tot, by_lang, p8, seen_units, shards, shard_ok = blank(), defaultdict(blank), blank(), set(), 0, Counter()
    fails = Counter()
    for name in sorted(os.listdir(scope)):
        d = os.path.join(scope, name)
        if not (name.startswith("s") and name[1:].isdigit() and os.path.exists(os.path.join(d, "stats.jsonl"))):
            continue
        shards += 1
        man = json.load(open(os.path.join(d, "manifest.json")))
        shard_ok[str(man.get("verdicts", {}).get("validator_shard_ok", "unknown")).lower()] += 1
        for r in man.get("validator_shard", []):
            if not r["ok"]:
                fails["shard:" + r["check"]] += 1
        for line in open(os.path.join(d, "stats.jsonl")):
            s = json.loads(line)
            e = units.get(s["unit"], {})
            add(tot, s)
            for lg in [x for x in (e.get("languages") or "").split(",") if x] or ["und"]:
                add(by_lang[lg], s)
            if e.get("print_derived"):
                add(p8, s)
            if s.get("route") == "emit":
                seen_units.add(s["unit"])
            for f in s.get("failed_checks") or []:
                fails["tree:" + f] += 1
    out = dict(scope=scope, units_in_scope=len(units), units_with_trees=len(seen_units),
               shards_planned=doc.get("shards"), shards_done=shards, shard_validator=dict(shard_ok),
               files_planned=sum(e.get("files") or 0 for e in units.values()),
               census_provisions=sum(e.get("manifest_provisions") or 0 for e in units.values()),
               units_excluded={u: e["excluded"] for u, e in units.items() if "excluded" in e},
               total=dict(tot), shares=share(tot), failed_checks=dict(fails.most_common(40)),
               print_derived=dict(counts=dict(p8), shares=share(p8),
                                  units=sum(1 for e in units.values() if e.get("print_derived"))),
               by_language={lg: dict(counts=dict(c), shares=share(c))
                            for lg, c in sorted(by_lang.items(), key=lambda x: -x[1]["provisions"])})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scope", required=True)
    ap.add_argument("--out")
    a = ap.parse_args()
    s = summarise(a.scope)
    data = json.dumps(s, indent=1, sort_keys=True)
    if a.out:
        with open(a.out + ".tmp", "w") as f:
            f.write(data)
        os.replace(a.out + ".tmp", a.out)
    t = s["total"]
    print("units %d/%d shards %d/%s trees %d provisions %d basic_pass %s" % (
        s["units_with_trees"], s["units_in_scope"], s["shards_done"], s["shards_planned"], t.get("trees", 0),
        t.get("provisions", 0), s["shares"]["basic_pass"]))


if __name__ == "__main__":
    main()
