"""Blind gold sample for an independent reader (verify2): per script, short heading-like lines from the layout lanes'
blobs and from held corpus files, about half read by hook.designation and half not (so misses and false reads both
show). The sample file carries no hook answer; the key file (hook answers) is kept apart. Read only.

  python -m scripts.goldsample <coverage.tsv> <out dir> [per script = 40] [seed = 20261215] [--exclude=<earlier sample.jsonl> ...]
  [--jsonl=<unit>,<corpus root>,<staged sample.jsonl> ...]   (draw from staged per-unit samples only)"""
from __future__ import annotations

import csv
import glob
import hashlib
import json
import os
import random
import re
import sys

from . import hook

STAGE = os.environ.get("GLC_STAGE", "")   # a read-only local copy of the same paths, when set
_LINK = re.compile(r"^[-*]\s+(.+?):\s*\S+\.md$")   # a table-of-contents item: "- 第 1 條: article/1.md"
LANES = ["/data/lint/ast-store/glc-f-land-act/gen1/s603", "/data/lint/ast-store/glc-f-repo-act/dev/s00"]
CORPUS = {  # script -> (unit, glob of held files, bounded)
    "Kore": [("n:kr", "/data/lint/corpora/south-korea-law/법률/19[5-9]?/*/art-*.md"),
             ("s:kr-49", "/data/lint/sub/corpora/korea-jeju-law/acts/jorye/2026/*.md")],
    "Hant": [("n:tw", "/data/lint/corpora/taiwan-law/law/19[5-9]?/*/structure.md")],
    "Armn": [("n:am", "/data/lint/corpora/armenia-law/law/19[6-9]?/*/*.md")],
}


def lane_texts(cov):
    for sd in LANES:
        for l in open(STAGE + os.path.join(sd, "tables", "node.jsonl"), encoding="utf-8"):
            d = json.loads(l)
            if d["kind"] != "instrument":
                continue
            u = (d.get("ext") or {}).get("unit")
            if u in cov and d.get("segments"):
                sha = d["segments"][0][0]
                p = STAGE + os.path.join(sd, "blobs", sha)
                if os.path.exists(p):
                    yield u, "blob:" + sha, open(p, "rb").read().decode("utf-8", "replace")


def corpus_texts(rng, max_files=400):
    for script, specs in CORPUS.items():
        for u, pat in specs:
            fs = sorted(glob.glob(STAGE + pat))
            for f in rng.sample(fs, min(max_files, len(fs))):
                yield u, "file:" + f[len(STAGE):], open(f, encoding="utf-8", errors="replace").read()


def jsonl_texts(specs):
    """specs: (unit, corpus root, staged jsonl of {"f": path under root, "t": text prefix}) -> texts.
    Used for rounds drawn from per-unit staged samples instead of LANES and CORPUS."""
    for u, root, path in specs:
        for l in open(path, encoding="utf-8"):
            d = json.loads(l)
            yield u, "file:" + os.path.join(root, d["f"]), d["t"]


def nonlatin_share(s):
    k = [hook.script_of(c) for c in s]
    k = [x for x in k if x is not None]
    return 0.0 if len(k) < 2 else sum(x not in ("LATIN", "OTHER") for x in k) / len(k)


def candidates(cov, rng, jsonl=()):
    texts = list(jsonl_texts(jsonl)) if jsonl else list(lane_texts(cov)) + list(corpus_texts(rng))
    for u, src, txt in texts:
        r = cov.get(u)
        if r is None:
            continue
        # per-file units: the grammar is chosen once from the whole file's text (a one-line sample has
        # too few letters and abstains), as the layout lanes call it
        g = hook.grammar_for(r["languages"].split(","), u, sample=txt[:20000]) if r["grammar"] == "per-file" else r["grammar"]
        g = None if g in ("none", None) else g
        for i, line in enumerate(txt.splitlines()[:4000], 1):
            s = line.strip()
            m = _LINK.match(s)
            s = m.group(1).strip() if m else s
            if not s or s.startswith("---"):
                continue
            lead = None
            if g and g.startswith("bn-Beng"):
                # bn sections print their number at the start of the first body line (lead_designation);
                # the body runs on, so the line is cut to 90 characters for the reader
                lead = hook.lead_designation(g, s)
                if lead is not None:
                    s = s[:90]
            if len(s) > 90:
                continue
            lab = lead if lead is not None else hook.designation(g, s)
            hit = lab is not None
            if not hit and nonlatin_share(s) < 0.5:
                continue        # negatives: own-script lines only
            yield r["script"], hit, {"unit": u, "source": src, "line_no": i, "line": s}, (g, lab)


def gold_id(rec):
    return "g-" + hashlib.sha256((rec["source"] + str(rec["line_no"])).encode()).hexdigest()[:12]


def main(covp, out, per=40, seed=20261215, exclude=(), jsonl=()):
    """exclude: sample files of earlier rounds; their gold ids are never drawn again (fresh rounds)."""
    seen = set()
    for ep in exclude:
        seen |= {json.loads(l)["gold_id"] for l in open(ep, encoding="utf-8")}
    rng = random.Random(seed)
    cov = {r["unit"]: r for r in csv.DictReader(open(covp, encoding="utf-8"), delimiter="\t")}
    pools = {}
    for sc, hit, rec, key in candidates(cov, rng, jsonl):
        if gold_id(rec) not in seen:
            pools.setdefault((sc, hit), []).append((rec, key))
    os.makedirs(out, exist_ok=True)
    sample, keys, n = [], [], {}
    for sc in sorted({k[0] for k in pools}):
        pos, neg = pools.get((sc, True), []), pools.get((sc, False), [])
        take = rng.sample(pos, min(per // 2, len(pos)))
        take += rng.sample(neg, min(per - len(take), len(neg)))
        rng.shuffle(take)
        for rec, (g, lab) in take:
            gid = gold_id(rec)
            sample.append(dict(rec, gold_id=gid, script=sc))
            keys.append({"gold_id": gid, "grammar": g, "kind": lab.kind if lab else None,
                         "step": lab.step if lab else None, "label": lab.label if lab else None,
                         "end": lab.end if lab else None})
        n[sc] = len(take)
    with open(os.path.join(out, "sample.jsonl"), "w", encoding="utf-8") as f:
        f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in sample)
    with open(os.path.join(out, "hook-key.jsonl"), "w", encoding="utf-8") as f:
        f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in keys)
    print(json.dumps(n))
    return n


if __name__ == "__main__":
    a = sys.argv[1:]
    ex = [x.split("=", 1)[1] for x in a if x.startswith("--exclude=")]
    js = [tuple(x.split("=", 1)[1].split(",")) for x in a if x.startswith("--jsonl=")]
    a = [x for x in a if not x.startswith(("--exclude=", "--jsonl="))]
    main(a[0], a[1], int(a[2]) if len(a) > 2 else 40, int(a[3]) if len(a) > 3 else 20261215, ex, js)
