"""Act-level reconciliation of index rows against a whole-text tree (check C08).

The legacy index cuts a whole-text act (one text file) at every printed designation it finds. In a
statute that amends other acts, many of those designations name the target of an amendment
("Paragraph (3) of section 330(c) ... is amended"), a parcel in a land description ("Section 13: All,")
or a reference inside a running sentence ("paragraph (1) does not apply"). Such pieces are not provisions
of the act. This module classifies each index row of an act mechanically and gives a measured reason
only when every body row falls into one of those classes and the tree holds the file whole; any row it
cannot classify leaves the act unexplained (C08 stays red).

  python -m compiler.frontends.landprov.reconcile --scope <gen1> [--acts <file of act ids>]
writes <scope>/acceptance/c08_whole.jsonl: one line per act (act, stated, stated_pre, tree_provisions,
classes, explained, explanation, rows: [line, path, class]).
"""
from __future__ import annotations

import collections
import re

NONBODY = ("pre", "sig", "toc")
AMEND = re.compile(r"\b(is|are)\s+(hereby\s+)?(further\s+)?(amended|repealed|redesignated|struck|stricken)\b")
IN_SENTENCE = re.compile(r"^\s*(does not|did not|shall not|shall|applies|apply|of subsection|of section|and|or|for|as)\b")
LAND = re.compile(r"^\s*Sections?\s+[\d, and]+\s*:")
TOWNSHIP = re.compile(r"\bTownship\b|^\s*(T\.|R\.)\s*\d")
CLASSES = ("amendment_instruction", "land_description", "reference_in_sentence", "inside_quotation")
WHY = {"amendment_instruction": "amendment instruction naming a designation of another act",
       "land_description": "parcel line of a land description",
       "reference_in_sentence": "designation cited inside a running sentence",
       "inside_quotation": "designation inside quoted matter"}


def _open_quotes(lines, i):
    s = "\n".join(lines[:i])
    return s.count("\u201c") - s.count("\u201d")


def classify(row, lines):
    """One index row (path, label_raw, text, line_start) of a whole-text act -> class name."""
    lab, t = row.get("label_raw") or "", row.get("text") or ""
    p = str((list(row.get("path") or []) or [""])[0])
    if p.split(":")[0] in NONBODY:
        return "nonbody"
    i = (row.get("line_start") or 1) - 1
    ln = lines[i] if 0 <= i < len(lines) else ""
    if TOWNSHIP.search(t[:80]) or LAND.match(ln):
        return "land_description"
    if lab[:1].islower():
        return "reference_in_sentence"
    if AMEND.search((lab + " " + t)[:400]):
        return "amendment_instruction"
    if IN_SENTENCE.match(t):
        return "reference_in_sentence"
    if _open_quotes(lines, i) > 0:
        return "inside_quotation"
    return "other"


def reconcile(act, stated, stated_pre, tree_provisions, rows, text, whole_held):
    """whole_held: the tree holds the file's whole text in its provision nodes (no byte outside a node)."""
    lines = text.split("\n")
    cls = [classify(r, lines) for r in rows]
    c = collections.Counter(x for x in cls if x != "nonbody")
    ok = bool(c) and whole_held and all(k in CLASSES for k in c)
    expl = None
    if ok:
        expl = ("index rows are not provisions of this act (measured per row): "
                + "; ".join("%d %s" % (c[k], WHY[k]) for k in CLASSES if c[k])
                + "; the text is held whole in %d provision node(s)" % tree_provisions)
    return dict(act=act, stated=stated, stated_pre=stated_pre, tree_provisions=tree_provisions,
                classes=dict(c), explained=ok, explanation=expl,
                rows=[[r.get("line_start"), list(r.get("path") or []), k] for r, k in zip(rows, cls)])


def uncovered(nodes, th, text_bytes):
    """Non-blank bytes of the text th that no node below the root covers (0: the tree holds it whole)."""
    cov = []
    for n in nodes:
        if n.get("parent_key") is None:
            continue
        for t, s, e, *_ in n.get("segments") or []:
            if t == th and e > s:
                cov.append((s, e))
    cov.sort()
    miss, pos = 0, 0
    for s, e in cov + [(len(text_bytes), len(text_bytes))]:
        if s > pos:
            miss += len(text_bytes[pos:s].strip())
        pos = max(pos, e)
    return miss


def collect(units_path, out_path):
    """Index rows of every act whose rows all come from one whole-text file and that has more than one body
    row: the only acts where the index can count more pieces than the tree's whole-text split."""
    import gzip
    import io
    import json
    import pyarrow.parquet as pq
    n = 0
    with gzip.GzipFile(out_path + ".tmp", "wb", mtime=0) as gz, io.TextIOWrapper(gz, encoding="utf-8") as f:
        for u in json.load(open(units_path))["units"]:
            cols = ["act_id", "path", "label_raw", "text", "line_start", "file"]
            by = collections.defaultdict(list)
            for r in pq.read_table(u["index"] + "/provisions.parquet", columns=cols).to_pylist():
                by[r["act_id"]].append(r)
            for a, rs in by.items():
                if len({r["file"] for r in rs}) != 1 or not rs[0]["file"].endswith("/text.md"):
                    continue
                body = [r for r in rs if str((list(r["path"] or []) or [""])[0]).split(":")[0] not in NONBODY]
                if len(body) < 2:
                    continue
                f.write(json.dumps(dict(unit=u["unit"], act=a, rows=[
                    dict(path=list(r["path"] or []), label_raw=r["label_raw"], text=(r["text"] or "")[:400],
                         line_start=r["line_start"]) for r in rs]), ensure_ascii=False) + "\n")
                n += 1
    import os
    os.replace(out_path + ".tmp", out_path)
    return n


def load(path):
    import gzip
    import json
    import os
    if not os.path.exists(path):
        return {}
    with gzip.open(path, "rt") as f:
        return {(d["unit"], d["act"]): d["rows"] for d in map(json.loads, f)}


def main(argv=None):
    import argparse
    import os
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("collect",))
    ap.add_argument("--scope", required=True)
    a = ap.parse_args(argv)
    os.makedirs(os.path.join(a.scope, "inputs"), exist_ok=True)
    print(collect(os.path.join(a.scope, "UNITS.json"), os.path.join(a.scope, "inputs", "whole_index_rows.jsonl.gz")))


if __name__ == "__main__":
    main()
