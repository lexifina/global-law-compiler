"""Label score of a JP build against the publisher's README listing (gold, column 1).

Per emitted tree with a gold label:
  raw      the tree's printed label (label_raw of the first provision, the suppl/annex container
           label, or the role name of title/toc/enact/main/preamble) equals the gold string;
  spacing  equal after removing U+3000 and ASCII spaces (the listing drops the printed spacing
           of 附　則 headings; the trees keep the printed form);
  annex    also counts as equal when the gold equals the annex's whole first line (heading_full).
A tree whose label is None counts as missed. Denominators are per role.
  python -m jp_git.score DIR [DIR ...]      (shard folders or gen roots)
"""
from __future__ import annotations
import json
import os
import sys

_SP = str.maketrans("", "", "\u3000 ")


def judge(x: dict) -> tuple[bool, bool]:
    g = x.get("gold")
    lab = x.get("role_label") if x.get("role") in ("title", "toc", "enact", "main", "preamble") else x.get("label")
    cands = [lab] + ([x.get("heading_full")] if x.get("role") == "annex" else [])
    cands = [c for c in cands if c]
    raw = any(c == g for c in cands)
    sp = raw or any(c.translate(_SP) == g.translate(_SP) for c in cands)
    return raw, sp


def score(paths) -> dict:
    by, miss = {}, {}
    for p in paths:
        shards = [p] if os.path.exists(os.path.join(p, "stats.jsonl")) else \
            sorted(os.path.join(p, d) for d in os.listdir(p) if d.startswith("s") and d[1:].isdigit())
        for s in shards:
            with open(os.path.join(s, "stats.jsonl"), encoding="utf-8") as f:
                for l in f:
                    x = json.loads(l)
                    if x.get("route") != "emit" or not x.get("gold"):
                        continue
                    raw, sp = judge(x)
                    r = by.setdefault(x.get("role") or "?", [0, 0, 0])
                    r[0] += raw
                    r[1] += sp
                    r[2] += 1
                    if not sp and len(miss.setdefault(x.get("role"), [])) < 5:
                        miss[x["role"]].append([x["id"], x["gold"], x.get("label")])
    tot = [sum(v[i] for v in by.values()) for i in range(3)]
    return {"by_role": {k: {"raw": v[0], "spacing": v[1], "den": v[2]} for k, v in sorted(by.items())},
            "total": {"raw": tot[0], "spacing": tot[1], "den": tot[2],
                      "raw_rate": round(tot[0] / tot[2], 5) if tot[2] else None,
                      "spacing_rate": round(tot[1] / tot[2], 5) if tot[2] else None},
            "misses": miss}


if __name__ == "__main__":
    print(json.dumps(score(sys.argv[1:]), ensure_ascii=False, indent=1))
