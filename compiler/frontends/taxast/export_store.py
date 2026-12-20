"""Export our own built tax-act trees from a build-store shard to taxast/1 files.

Input: one shard of the build store (<gen>/sNN with tables/{rendition,tree,node,text,source,
acquisition}.jsonl and blobs/<text sha256>) and a selection, one JSON line per tree:
{"rendition": "r:...", "cc": "EU", "act": "32011L0016", "style": "eu", "lang": "en"}.
Output (README section 8): <out>/taxast/<CC>/<ACT>@<expression>.json, one file per rendition (an
act held in several expressions gives several files, the expression in the name and in
"versions"), and <out>/ast_trees.jsonl, the listing the tax effort reads (origin "built").
The source block names the held file: file = acquisition holding/path, sha256 and bytes of the
source, parser "glc-core/<parser>", url = retrieved_from; spans are null (core spans point into the
extracted text, not the source file). "provenance" carries licence and retrieval details.
Tables: the cell texts go into the table node's "rows" (FORMAT.md), row and cell nodes are not
written as nodes; "cols" is empty because core does not mark header rows.
"""
import argparse
import json
import os
import re

from . import exporter, handoff, importer

TABLES = ("rendition", "tree", "text", "source", "acquisition")


def _load(shard, name, key):
    out = {}
    with open(os.path.join(shard, "tables", name + ".jsonl"), encoding="utf-8") as f:
        for l in f:
            r = json.loads(l)
            out[r[key]] = r
    return out


def _tree_rows(shard, tree_ids):
    """Node rows per tree, file order kept; a substring test first keeps the scan cheap."""
    want = {t: [] for t in tree_ids}
    pats = ['"tree_id": "%s"' % t for t in tree_ids] + ['"tree_id":"%s"' % t for t in tree_ids]
    with open(os.path.join(shard, "tables", "node.jsonl"), encoding="utf-8") as f:
        for l in f:
            if any(p in l for p in pats):
                r = json.loads(l)
                if r["tree_id"] in want:
                    want[r["tree_id"]].append(r)
    return want



def _iso(s):
    return bool(s) and bool(re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s))


def _source_block(tree, text, src, acq):
    return {"file": acq.get("path") or acq.get("holding"), "sha256": text["source_sha256"],
            "bytes": src.get("bytes"),
            "parser": "glc-core/" + tree["build_spec"]["digests"]["parser"],
            "url": acq.get("retrieved_from")}


def export_tree(shard, sel, tabs, rows):
    """One selected rendition -> (taxast/1 document, listing fields)."""
    rend = tabs["rendition"][sel["rendition"]]
    tree = next(t for t in tabs["tree"].values() if t["rendition"] == sel["rendition"])
    text = tabs["text"][rend["text"]]
    src = tabs["source"].get(text["source_sha256"], {})
    acq = tabs["acquisition"].get(text["acquisition"], {})
    rows = sorted(rows, key=lambda r: r["parent_key"] is not None)  # root first, order kept
    if rows[0]["node_key"] != tree["root_key"]:
        raise ValueError("root of %s not found" % tree["tree_id"])
    shas = {s[0] for r in rows for s in (r.get("segments") or [])}
    texts = {}
    for th in shas:
        with open(os.path.join(shard, "blobs", th), "rb") as f:
            texts[th] = f.read()
    by_key, kids = exporter._index(rows)
    heads = [h for h in kids.get(rows[0]["node_key"], []) if h["kind"] == "heading"]
    title = sel.get("title") or exporter.heads_title(heads, texts)
    doc = exporter.export_built(rows, texts, sel["cc"], sel["act"], title=title,
                                lang=sel.get("lang"), source=_source_block(tree, text, src, acq),
                                style=sel.get("style"))
    expr = rend["expression"]
    doc["versions"] = [{"version_id": expr, "in_force_from": expr if _iso(expr) else None,
                        "in_force_to": None, "amending_act": None}]
    doc["provenance"] = {"licence": acq.get("licence"), "retrieved_from": acq.get("retrieved_from"),
                         "retrieved_at": acq.get("retrieved_at"), "holding": acq.get("holding"),
                         "acquisition_id": acq.get("acquisition_id")}
    return doc, {"expression": expr, "tree_id": tree["tree_id"],
                 "content": content_check(rows, texts, doc)}


def _nsp(t):
    return len("".join((t or "").split()))


def content_check(rows, texts, doc):
    """Non-space characters: the union of all node ranges below the root in the extracted text
    against what the document carries (titles, own texts, table cells). Equal means every word
    of the tree is written once and none twice."""
    iv = {}
    for r in rows:
        if r["parent_key"] is None:
            continue
        for th, a, b, _role in r.get("segments") or []:
            iv.setdefault(th, []).append((a, b))
    held = 0
    for th, spans in iv.items():
        pos = 0
        for a, b in sorted(spans):
            a = max(a, pos)
            if b > a:
                held += _nsp(texts[th][a:b].decode("utf-8"))
                pos = b
    out = _nsp(doc["title"])
    for n in doc["nodes"]:
        out += _nsp(n["title"])
        out += (sum(_nsp(c) for r in n["rows"] for c in r) if n["kind"] == "table"
                else _nsp(n["text"]))
    root = next(r for r in rows if r["parent_key"] is None)
    whole = sum(_nsp(texts[th][a:b].decode("utf-8")) for th, a, b, _r in root.get("segments") or [])
    return {"held_chars": held, "exported_chars": out, "equal": held == out,
            "root_chars": whole, "root_only_chars": max(whole - held, 0)}


def accounting(rows, doc):
    """Where every core node went: written as a node, a heading carried as its parent's title,
    a row or cell carried in its table's rows, a node inside a cell carried in the cell string,
    or the root (the document itself). Every heading's words go into its parent's title
    (several headings joined). unaccounted must be 0."""
    by_key, kids = exporter._index(rows)
    acc = {"core": len(rows), "root": 1, "written": len(doc["nodes"]), "title": 0,
           "row_cell": 0, "in_cell": 0}
    for r in rows:
        if r["kind"] in ("row", "cell"):
            acc["row_cell"] += 1
        elif _under_cell(r, by_key):
            acc["in_cell"] += 1
        elif r["kind"] == "heading":
            acc["title"] += 1
    acc["unaccounted"] = acc["core"] - sum(acc[k] for k in ("root", "written", "title",
                                                             "row_cell", "in_cell"))
    return acc


def _under_cell(r, by_key):
    p = by_key.get(r["parent_key"])
    while p is not None:
        if p["kind"] == "cell":
            return True
        p = by_key.get(p["parent_key"])
    return False


def file_name(act, expr):
    return "%s@%s.json" % (act.replace("/", "-"), expr.replace("/", "-"))


def run(shard, sels, out):
    tabs = {n: _load(shard, n, k) for n, k in (("rendition", "rendition_id"), ("tree", "tree_id"),
                                                ("text", "text_sha256"), ("source", "source_sha256"),
                                                ("acquisition", "acquisition_id"))}
    tid = {}
    for s in sels:
        tid[s["rendition"]] = next(t["tree_id"] for t in tabs["tree"].values()
                                   if t["rendition"] == s["rendition"])
    node_rows = _tree_rows(shard, list(tid.values()))
    lines, report = [], []
    for s in sels:
        doc, info = export_tree(shard, s, tabs, node_rows[tid[s["rendition"]]])
        raw = exporter.dumps(doc)
        back = json.loads(raw)
        faults = importer.integrity(back)
        d = os.path.join(out, "taxast", s["cc"])
        os.makedirs(d, exist_ok=True)
        fn = os.path.join(d, file_name(s["act"], info["expression"]))
        with open(fn + ".tmp", "wb") as f:
            f.write(raw)
        os.replace(fn + ".tmp", fn)
        place = os.path.relpath(fn, out)
        lines.append(handoff.line("%s/%s" % (s["cc"], s["act"]), s.get("lang"), info["expression"],
                                  info["tree_id"], "built", place))
        acc = accounting(node_rows[tid[s["rendition"]]], doc)
        report.append({"file": place, "tree_id": info["tree_id"], "nodes": len(doc["nodes"]),
                       "accounting": acc, "content": info["content"],
                       "tables": doc["stats"]["tables"], "integrity_faults": len(faults),
                       "sha256": exporter.sha256(raw)})
    handoff.write(os.path.join(out, "ast_trees.jsonl"), lines)
    return report


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("shard")
    ap.add_argument("selection", help="JSON lines: rendition, cc, act, style, lang")
    ap.add_argument("out")
    a = ap.parse_args(argv)
    with open(a.selection, encoding="utf-8") as f:
        sels = [json.loads(l) for l in f if l.strip()]
    for r in run(a.shard, sels, a.out):
        print(json.dumps(r, ensure_ascii=False))


if __name__ == "__main__":
    main()
