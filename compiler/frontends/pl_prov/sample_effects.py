"""Seeded draw of effect rows from a published pl_prov store generation.

Reads shard tables (tree.jsonl, effect.jsonl) and blobs, excludes files and
provisions of the prototype fixture, and writes a review fixture holding, for
each drawn effect: file, provision text, acting span, action span words,
target span words, anchor, act date and the recorded operation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
from pathlib import Path


def span_text(blobs: Path, span):
    if not span:
        return None
    sha, a, b = span[0], span[1], span[2]
    data = (blobs / sha).read_bytes()
    return data[a:b].decode("utf-8")


def _tree_file(t):
    """Source file of a tree row: legacy digests.file, else the expression's fragment."""
    d = t.get("build_spec", {})
    f = d.get("digests", {}).get("file")
    if f:
        return f
    x = d.get("expression") or t.get("expression")
    return x.split("#", 1)[1] if x and "#" in x else None


def collect(gen: Path):
    rows = []
    for shard in sorted(p for p in gen.iterdir() if p.is_dir() and not p.name.endswith(".tmp")):
        by_text, by_tree = {}, {}
        for line in (shard / "tables" / "tree.jsonl").open(encoding="utf-8"):
            t = json.loads(line)
            f = _tree_file(t)
            txt = t.get("build_spec", {}).get("digests", {}).get("text")
            if txt:
                by_text[txt] = f
            if t.get("tree_id"):
                by_tree[t["tree_id"]] = f
        node_tree = {}
        nodes = shard / "tables" / "node.jsonl"
        if nodes.exists():
            for line in nodes.open(encoding="utf-8"):
                n = json.loads(line)
                node_tree[n["node_key"]] = n.get("tree_id")
        eff = shard / "tables" / "effect.jsonl"
        for line in eff.open(encoding="utf-8"):
            e = json.loads(line)
            f = None
            tid = node_tree.get(e.get("acting_node"))
            if tid is not None:
                f = by_tree.get(tid)
            if f is None:
                f = by_text.get(e["action_span"][0])
            rows.append((shard, f, e))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--gen", required=True)
    ap.add_argument("--exclude", required=True, action="append",
                    help="fixture json to exclude (list, or {meta, items}); may repeat")
    ap.add_argument("--seed", type=int, default=20261215)
    ap.add_argument("--n", type=int, default=30)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    gen = Path(a.gen)
    ex_files, ex_acts = set(), set()
    for x in a.exclude:
        d = json.loads(Path(x).read_text(encoding="utf-8"))
        for p in (d["items"] if isinstance(d, dict) else d):
            ex_files.add(p["file"])
            ex_acts.add(p.get("act_id") or p["file"].rsplit("/", 1)[0])
    rows = collect(gen)
    pool = []
    for shard, f, e in rows:
        if f is None or f in ex_files:
            continue
        if f.rsplit("/", 1)[0] in ex_acts:
            continue
        pool.append((e["effect_id"], shard, f, e))
    pool.sort(key=lambda r: r[0])
    rng = random.Random(a.seed)
    pick = rng.sample(pool, a.n)
    out = []
    for i, (eid, shard, f, e) in enumerate(sorted(pick, key=lambda r: r[0])):
        blobs = shard / "blobs"
        sha = e["action_span"][0]
        text = (blobs / sha).read_bytes().decode("utf-8")
        ext = e.get("ext") or {}
        out.append({
            "n": i, "effect_id": eid, "shard": shard.name, "file": f,
            "text_sha256": sha,
            "text_sha_ok": hashlib.sha256(text.encode("utf-8")).hexdigest() == sha,
            "text": text,
            "operation": e["action"],
            "action_words": span_text(blobs, e["action_span"]),
            "acting_text": span_text(blobs, ext.get("acting_span")),
            "act_words": span_text(blobs, ext.get("act_span")),
            "group_words": span_text(blobs, ext.get("group_span")),
            "target_words": span_text(blobs, e.get("target_raw")),
            "targets": ext.get("targets"),
            "anchor": e.get("anchor_raw") if not isinstance(e.get("anchor_raw"), list) else span_text(blobs, e["anchor_raw"]),
            "position": e.get("position"), "within": e.get("within"),
            "item": ext.get("item"), "level": ext.get("level"),
            "act_date": (ext.get("act") or {}).get("date"),
            "new_text_start": (span_text(blobs, ext.get("new_text_span")) or "")[:160] or None,
            "old_text": span_text(blobs, e.get("old_text_span")),
            "row": e,
        })
    meta = {"gen": str(gen), "seed": a.seed, "pool": len(pool), "rows_total": len(rows),
            "exclude": [Path(x).name for x in a.exclude],
            "excluded_files": len(ex_files), "excluded_acts": len(ex_acts), "n": len(out)}
    Path(a.out).write_text(json.dumps({"meta": meta, "items": out}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(meta))


if __name__ == "__main__":
    main()
