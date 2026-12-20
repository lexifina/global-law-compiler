"""Heading audit by language over a landact build-store generation (mechanical; reading samples for readers).

For every heading node in every complete shard (stats.jsonl present) the heading's bytes are read back from the
shard's blob and classed:
  title      the instrument's title line ("# ..."), role title;
  struct     first word is a division word known to the engine's splitter (part, chapter, Titel, Hoofdstuk ...);
  numbered   starts with a number, a roman numeral with a stop, "§" or a CJK ordinal;
  other      anything else (text that is not obviously a heading label: kept, counted, sampled);
  empty      no visible character (a fault);
and flagged long (more than 300 characters or more than 3 lines: a heading that swallowed body text).
pass = not empty and not long and class in (title, struct, numbered). Per language (UNITS.json langs; a unit with
several languages counts in each) the counts, the pass share and a fixed sample of 30 headings (lowest
sha256(node_key)) for a reading audit. Unknown is never a pass: headings whose blob is missing count as unread."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict

try:   # the pinned lint engine (compiler/frontends/LINT_ENGINE_PIN); GLC_LINT_ENGINE overrides it
    from compiler.frontends.lint_engine import engine_on_path
except ImportError:   # imported with compiler/frontends, not the repository root, on sys.path
    from lint_engine import engine_on_path
ENGINE = engine_on_path()
from lawlint.adapters import core  # noqa: E402

WORDS = {w.lower() for w in list(core.UNIT) + list(core._STRUCT_WORDS) + list(core._PROV_WORDS)}
WORDS |= {"hoofdstuk", "afdeling", "paragraaf", "titel", "deel", "boek", "kapittel", "avsnitt", "luku", "osa",
          "rozdział", "dział", "oddział", "capítulo", "sección", "seção", "secção", "sezione", "capo", "titolo",
          "abschnitt", "unterabschnitt", "anlage", "anhang", "bijlage", "annexe", "annex", "schedule", "appendix"}
NUM = re.compile(r"^(?:§|第|[0-9]|[IVXLCDM]+\.|[一二三四五六七八九十]+|[A-Z]\.|[a-z]\))")
SAMPLE = 30


def classify(text: str, role: str | None) -> tuple[str, bool]:
    t = text.strip()
    long_ = len(t) > 300 or t.count("\n") >= 3
    if role == "title" and t.startswith("#"):
        return "title", long_
    t = re.sub(r"^[#*_>\s]+", "", t).strip()
    if not t:
        return "empty", long_
    w = re.split(r"[\s.:\-–—)(]+", t, maxsplit=1)[0].strip("*_").lower()
    if w in WORDS or w.rstrip("s") in WORDS:
        return "struct", long_
    if NUM.match(t):
        return "numbered", long_
    return "other", long_


def audit_shard(d: str, units: dict, acc, samples):
    tree_unit, heads = {}, []
    for line in open(os.path.join(d, "tables", "node.jsonl")):
        n = json.loads(line)
        if n["kind"] == "instrument":
            tree_unit[n["tree_id"]] = (n.get("ext") or {}).get("unit")
        elif n["kind"] == "heading":
            heads.append(n)
    cache = {}
    for n in heads:
        langs = (units.get(tree_unit.get(n["tree_id"])) or {}).get("langs") or ["und"]
        segs = [g for g in (n.get("segments") or []) if g[1] < g[2]]
        if not segs or len({g[0] for g in segs}) != 1:
            for lg in langs:
                acc[lg]["unread"] += 1
            continue
        # hull of the node's pieces in its one blob (a heading printed in pieces reads as one line range)
        seg = (segs[0][0], min(g[1] for g in segs), max(g[2] for g in segs))
        b = cache.get(seg[0])
        if b is None:
            p = os.path.join(d, "blobs", seg[0])
            b = open(p, "rb").read() if os.path.exists(p) else b""
            cache = {seg[0]: b}
        if not b:
            for lg in langs:
                acc[lg]["unread"] += 1
            continue
        text = b[seg[1]:seg[2]].decode("utf-8", "replace")
        cls, long_ = classify(text, (n.get("ext") or {}).get("role"))
        ok = cls in ("title", "struct", "numbered") and not long_
        h = hashlib.sha256(n["node_key"].encode()).hexdigest()
        for lg in langs:
            c = acc[lg]
            c["headings"] += 1; c[cls] += 1; c["long"] += long_; c["pass"] += ok
            s = samples[lg]
            s.append((h, n["node_key"], n["tree_id"], cls, long_, text[:300]))
            if len(s) > 4 * SAMPLE:
                s.sort(); del s[SAMPLE:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gen", required=True, help="generation folder with UNITS.json and sNN shards")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    units = {e["unit"]: e for e in json.load(open(os.path.join(a.gen, "UNITS.json")))["units"]}
    acc, samples, shards = defaultdict(Counter), defaultdict(list), 0
    for name in sorted(os.listdir(a.gen)):
        d = os.path.join(a.gen, name)
        if name.startswith("s") and name[1:].isdigit() and os.path.exists(os.path.join(d, "stats.jsonl")):
            audit_shard(d, units, acc, samples); shards += 1
    out = dict(gen=a.gen, shards=shards, method=__doc__.split("\n\n")[0], by_language={})
    for lg, c in sorted(acc.items(), key=lambda x: -x[1]["headings"]):
        s = sorted(samples[lg])[:SAMPLE]
        out["by_language"][lg] = dict(counts=dict(c), pass_share=round(c["pass"] / c["headings"], 4) if c["headings"] else None,
                                      sample=[dict(node_key=x[1], tree_id=x[2], cls=x[3], long=x[4], text=x[5]) for x in s])
    tmp = a.out + ".tmp"
    json.dump(out, open(tmp, "w"), ensure_ascii=False, indent=1); os.rename(tmp, a.out)
    print("shards %d languages %d headings %d pass %d" % (shards, len(acc), sum(c["headings"] for c in acc.values()),
                                                         sum(c["pass"] for c in acc.values())))


if __name__ == "__main__":
    main()
