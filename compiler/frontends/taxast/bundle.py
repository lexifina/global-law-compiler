"""Land the imported tax trees in the build store as gen shards.

A shard is a directory (same layout as the other pilots' gen1 shards):
  manifest.json            run, commit, digest, counters, releasable false
  tables/<table>.jsonl     node, tree, source, acquisition, quarantine, ids
  blobs/<sha256>           bytes of every upstream tree file and every held source file
  stats.jsonl              one line per tree
Nothing is parsed here: rows are the importer's rows from an import run (trees.jsonl,
nodes.jsonl.gz, ids.jsonl, quarantine.jsonl). Each node row gains one field, tree_id;
reload drops it, and the replay check exports every tree from the reloaded shard and
compares the bytes with the upstream file blob.
"""
import gzip
import hashlib
import json
import os
import time

from . import exporter, ids, spans
from .align import Alignment

TABLES = ("node", "tree", "text", "notread", "source", "acquisition", "quarantine", "ids")
# kinds whose nodes hold words around their children (the core content model)
CONTAINER_WORDS = {"provision", "paragraph", "subparagraph", "point", "indent", "recital", "cell"}
CODE = ("bundle.py", "b1.py", "importer.py", "exporter.py", "profile.py", "align.py", "spans.py", "ids.py")


def canon(r):
    return json.dumps(r, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def _atomic(p, data):
    tmp = p + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, p)


def sha256(b):
    return hashlib.sha256(b).hexdigest()


class Shard:
    def __init__(self, manifest=None, tables=None, blobs=None, stats=None):
        self.manifest = manifest or {}
        self.tables = tables or {t: [] for t in TABLES}
        self.blobs = blobs or {}
        self.stats = stats or []

    def digest(self):
        h = hashlib.sha256()
        for t in sorted(self.tables):
            h.update(t.encode() + b"\0")
            for line in sorted(canon(r) for r in self.tables[t]):
                h.update(line.encode() + b"\n")
        for k in sorted(self.blobs):
            h.update(k.encode() + hashlib.sha256(self.blobs[k]).digest())
        return h.hexdigest()

    def save(self, path):
        os.makedirs(os.path.join(path, "tables"), exist_ok=True)
        os.makedirs(os.path.join(path, "blobs"), exist_ok=True)
        for t, rows in self.tables.items():
            # node rows keep their stored key order (key order is payload for the round trip)
            data = "".join((json.dumps(r, ensure_ascii=False) if t == "node" else canon(r)) + "\n" for r in rows)
            _atomic(os.path.join(path, "tables", t + ".jsonl"), data.encode("utf-8"))
        for h, b in self.blobs.items():
            _atomic(os.path.join(path, "blobs", h), b)
        _atomic(os.path.join(path, "stats.jsonl"), "".join(canon(s) + "\n" for s in self.stats).encode())
        _atomic(os.path.join(path, "manifest.json"), json.dumps(self.manifest, sort_keys=True, indent=1).encode())

    @classmethod
    def load(cls, path):
        man = json.load(open(os.path.join(path, "manifest.json"), encoding="utf-8"))
        tables = {}
        for fn in sorted(os.listdir(os.path.join(path, "tables"))):
            if fn.endswith(".jsonl"):
                with open(os.path.join(path, "tables", fn), encoding="utf-8") as f:
                    tables[fn[:-6]] = [json.loads(x) for x in f if x.strip()]
        blobs = {}
        for fn in os.listdir(os.path.join(path, "blobs")):
            with open(os.path.join(path, "blobs", fn), "rb") as f:
                blobs[fn] = f.read()
        stats = [json.loads(x) for x in open(os.path.join(path, "stats.jsonl"), encoding="utf-8") if x.strip()]
        return cls(man, tables, blobs, stats)


def replay(shard):
    """Export every imported tree from the shard rows and compare with the upstream file blob."""
    grouped = {}
    for r in shard.tables["node"]:
        grouped.setdefault(r["tree_id"], []).append(r)
    rows_by = {k: export_rows(v) for k, v in grouped.items()}
    ok, bad = 0, []
    for t in shard.tables["tree"]:
        if t["status"] != "imported":
            continue
        src = shard.blobs.get(t["source_sha256"]) if t.get("source_sha256") else None
        out = exporter.dumps(exporter.export_imported(rows_by.get(t["tree_id"], []), src))
        if out == shard.blobs.get(t["sha256"]):
            ok += 1
        else:
            bad.append(t["file"])
    return ok, bad


def split_runs(node_lines):
    """nodes.jsonl.gz holds the rows of each imported tree in file order, root first."""
    cur = None
    for x in node_lines:
        r = json.loads(x)
        if r.get("path") == [] and r.get("parent_key") is None:
            if cur is not None:
                yield cur
            cur = []
        cur.append(r)
    if cur is not None:
        yield cur


def acquisition(meta, rec, snapshot):
    return {"acquisition_id": "acq:" + sha256(("taxast|%s|%s" % (snapshot, rec["file"])).encode())[:16],
            "authority": "third_party", "holder": "tax_effort", "robots_state": "not_recorded",
            "holding": "tax", "snapshot": snapshot,
            "path": rec["file"], "source_sha256": rec["sha256"], "media_type": "application/json",
            "official_url": meta.get("official_url"), "url_from": meta.get("url_from"),
            "declared_source": meta.get("src"), "declared_url": meta.get("url"),
            "licence": "not_stated_upstream", "retrieved_from": None,
            "gaps": ["licence_not_stated_upstream", "retrieval_not_stated_upstream"]
            + ([] if meta.get("official_url") else ["official_url_absent_upstream"])}


MEDIA = {".md": "text/markdown", ".txt": "text/plain", ".html": "text/html", ".htm": "text/html",
         ".xml": "application/xml", ".json": "application/json"}


def held_acquisition(rec, snapshot, sha, size):
    """The held source file the tree's spans point into (source.file of the taxast/1 file)."""
    path = rec["source"]
    return {"acquisition_id": "acq:" + sha256(("taxast-src|%s|%s" % (snapshot, path)).encode())[:16],
            "authority": "third_party", "holder": "tax_effort", "robots_state": "not_recorded",
            "holding": "tax", "snapshot": snapshot, "path": path, "source_sha256": sha,
            "bytes": size, "media_type": MEDIA.get(os.path.splitext(path)[1].lower(), "application/octet-stream"),
            "licence": "not_stated_upstream", "retrieved_from": None, "for_file": rec["file"],
            "gaps": ["licence_not_stated_upstream", "retrieval_not_stated_upstream"]}


def tree_identity(rec, raw, snapshot):
    """Recompute the identity fields of the tree row from the upstream file and its text."""
    doc = json.loads(raw)
    tsha = rec["text"]["text_sha256"] if rec.get("text") else (doc["source"].get("sha256") or rec["sha256"])
    spec = ids.build_spec(rec["sha256"])
    work = ids.work_id(rec["file"], None)
    expr = ids.expression_id(snapshot, rec["file"])
    rend = ids.rendition_id(expr, tsha, spans.source_mode(doc["source"].get("file")) == "markup")
    tkey = ids.tree_key(work, expr, rend, spec)
    assert tkey == rec["tree_key"], rec["file"]
    return {"rendition": rend, "work": work, "expression": expr, "rendition_text_sha256": tsha,
            "build_spec": {"profile": "taxast/1", "importer": ids.IMPORTER_VERSION,
                           "hash_encoding": ids.HASH_ENCODING, "digests": spec}}


def implementation_sha(here=os.path.dirname(os.path.abspath(__file__))):
    h = hashlib.sha256()
    for fn in CODE:
        h.update(fn.encode() + b"\0" + open(os.path.join(here, fn), "rb").read())
    return h.hexdigest()


def build(snap, rundir, outdir, commit, per_shard=250, run="run-p7-tax-gen1", host=None, ownership=None):
    """snap: upstream snapshot (meta3.jsonl, ast/, global/); rundir: an import run; outdir: gen dir."""
    t0 = time.time()
    snapshot = os.path.basename(os.path.normpath(snap))
    metas = {m["file"]: m for m in map(json.loads, open(os.path.join(snap, "meta3.jsonl"), encoding="utf-8"))}
    recs = [json.loads(x) for x in open(os.path.join(rundir, "trees.jsonl"), encoding="utf-8")]
    idrows = {r["file"]: r for r in map(json.loads, open(os.path.join(rundir, "ids.jsonl")))}
    qrows = {}
    for x in open(os.path.join(rundir, "quarantine.jsonl"), encoding="utf-8"):
        q = json.loads(x)
        qrows.setdefault(q["file"], []).append(q)
    runs = split_runs(gzip.open(os.path.join(rundir, "nodes.jsonl.gz"), "rt", encoding="utf-8"))
    run_sum = sha256(open(os.path.join(rundir, "summary.json"), "rb").read())
    impl = implementation_sha()
    index = []
    for si in range(0, len(recs), per_shard):
        part = recs[si:si + per_shard]
        sh = Shard()
        for rec in part:
            f = rec["file"]
            raw = open(os.path.join(snap, "ast", f), "rb").read()
            assert sha256(raw) == rec["sha256"] == metas[f]["sha256"], f
            sh.blobs[rec["sha256"]] = raw
            sh.tables["source"].append({"source_sha256": rec["sha256"], "bytes": len(raw), "role": "taxast_file"})
            sh.tables["acquisition"].append(acquisition(metas[f], rec, snapshot))
            t = {k: v for k, v in rec.items() if k not in ("text",)}
            t["text"] = rec.get("text")
            t["tree_id"] = rec.get("tree_key") or "opaque:" + rec["sha256"]
            t["source_sha256"] = None
            if rec["status"] == "imported":
                rows = next(runs)
                assert rows[0]["ext"]["tax"]["file"] == f and len(rows) == rec["rows"], f
                t.update(tree_identity(rec, raw, snapshot))
                t.update(root_key=rows[0]["node_key"], origin="imported", first_run=run)
                tx = rec.get("text")
                if rec.get("source"):
                    sb = open(os.path.join(snap, rec["source"]), "rb").read()
                    t["source_sha256"] = sha256(sb)
                    if t["source_sha256"] not in sh.blobs:
                        sh.blobs[t["source_sha256"]] = sb
                        sh.tables["source"].append({"source_sha256": t["source_sha256"], "bytes": len(sb),
                                                    "role": "held_source", "path": rec["source"]})
                        sh.tables["acquisition"].append(held_acquisition(rec, snapshot, t["source_sha256"], len(sb)))
                    if tx:
                        assert tx["source_sha256"] == t["source_sha256"], f
                        if tx["text_sha256"] not in sh.blobs:
                            sh.blobs[tx["text_sha256"]] = Alignment(sb).text
                        assert sha256(sh.blobs[tx["text_sha256"]]) == tx["text_sha256"], f
                        if all(x["text_sha256"] != tx["text_sha256"] for x in sh.tables["text"]):
                            acq = next(a["acquisition_id"] for a in sh.tables["acquisition"]
                                       if a["source_sha256"] == t["source_sha256"] and a.get("for_file"))
                            sh.tables["text"].append(dict(tx, acquisition=acq))
                core_segments(rows, tx["text_sha256"] if tx and rec.get("source") else None,
                              tx["bytes"] if tx else 0)
                for r in rows:
                    r["tree_id"] = t["tree_id"]
                    sh.tables["node"].append(r)
                sh.tables["ids"].append(idrows[f])
                sh.tables["quarantine"].extend(qrows.get(f, []))
            sh.tables["tree"].append(t)
            sh.stats.append({"id": f, "tree_id": t["tree_id"], "kind": "taxast_tree" if rec["status"] == "imported"
                             else "opaque_side_file", "status": rec["status"], "nodes": rec.get("nodes", 0),
                             "rows": rec.get("rows", 0), "provisions": sum(1 for r in sh.tables["node"][-rec.get("rows", 0):]
                                                                           if rec.get("rows") and r["kind"] == "provision"),
                             "sha_ok": True, "roundtrip": rec.get("roundtrip"), "ids_equal": rec.get("ids_equal"),
                             "eligible": rec.get("eligible"), "faults": rec.get("faults", 0)})
        name = "s%02d" % (si // per_shard)
        ok, bad = replay(sh)
        imported = sum(1 for t in sh.tables["tree"] if t["status"] == "imported")
        sh.manifest = {"run": run, "shard": name, "commit": commit, "implementation": impl, "host": host,
                       "importer": "glc-taxast-import/1", "parser": None, "profile": "taxast/1",
                       "expression": "x:tax:taxast:" + snapshot, "pin": snapshot, "key_spec": ids.HASH_ENCODING,
                       "input": {"snapshot": snap, "run": rundir, "run_summary_sha256": run_sum, "holding": "tax"},
                       "files": len(part), "trees": imported, "opaque": len(part) - imported,
                       "nodes": len(sh.tables["node"]), "quarantined_trees": sum(1 for t in sh.tables["tree"]
                                                                               if t["status"] == "imported" and not t["eligible"]),
                       "held": sum(1 for s in sh.tables["source"] if s["role"] == "held_source"),
                       "replay": {"applicable": imported, "ok": ok, "bad": bad}, "releasable": False,
                       "ownership": ownership, "nice": os.nice(0), "threads": 1, "exit_code": 0,
                       "inventory": sorted(sh.blobs)}
        sh.manifest["digest"] = sh.digest()
        d = os.path.join(outdir, name)
        sh.save(d + ".tmp")
        back = Shard.load(d + ".tmp")
        sh.manifest["reload_digest_equal"] = back.digest() == sh.manifest["digest"]
        sh.manifest["reload_replay_ok"] = replay(back)[0]
        sh.manifest["elapsed_s"] = round(time.time() - t0, 1)
        _atomic(os.path.join(d + ".tmp", "manifest.json"), json.dumps(sh.manifest, sort_keys=True, indent=1).encode())
        os.replace(d + ".tmp", d)
        index.append({k: sh.manifest[k] for k in ("shard", "digest", "files", "trees", "nodes", "reload_digest_equal",
                                                   "reload_replay_ok", "quarantined_trees")})
    assert next(runs, None) is None
    return index


def main(argv):
    import argparse
    import socket
    ap = argparse.ArgumentParser()
    ap.add_argument("snap")
    ap.add_argument("rundir")
    ap.add_argument("outdir")
    ap.add_argument("--commit", required=True)
    ap.add_argument("--per-shard", type=int, default=250)
    ap.add_argument("--ownership-map")
    a = ap.parse_args(argv)
    own = None
    if a.ownership_map:
        own = {"map_sha256": sha256(open(a.ownership_map, "rb").read()), "signed_off_by": None,
               "note": "map v3 is unsigned; ownership not cleared"}
    os.makedirs(a.outdir, exist_ok=True)
    idx = build(a.snap, a.rundir, a.outdir, a.commit, a.per_shard, host=socket.gethostname(), ownership=own)
    _atomic(os.path.join(a.outdir, "shards.json"), json.dumps(idx, indent=1, sort_keys=True).encode())
    print(json.dumps({"shards": len(idx), "files": sum(x["files"] for x in idx), "trees": sum(x["trees"] for x in idx),
                      "nodes": sum(x["nodes"] for x in idx),
                      "reload_equal": all(x["reload_digest_equal"] for x in idx),
                      "replay_ok": sum(x["reload_replay_ok"] for x in idx)}))


def _merge(iv):
    out = []
    for a, b in sorted(iv):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [tuple(x) for x in out]


def _minus(iv, cut):
    out = []
    for a, b in iv:
        pos = a
        for cs, ce in cut:
            if ce <= pos or cs >= b:
                continue
            if cs > pos:
                out.append((pos, cs))
            pos = max(pos, ce)
        if pos < b:
            out.append((pos, b))
    return out


def core_segments(rows, text_sha, text_len):
    """Core segments of one tree's rows (root first), for the core replay contract.

    The importer's segments (roles own, envelope, overlap, heading evidence) stay in
    ext.tax.seg, and the exporter reads them from there. In core, a node covers the union of its
    own and envelope spans and of what its children cover (a heading node with no own span
    covers its evidence span only when clear of sibling subtrees; other evidence and overlap spans are not extents: their bytes stay
    with the enclosing node); the root covers the whole text,
    and a node of a kind that holds words with children covers the hull of that union.
    A node of a kind that holds words (spec CONTAINER_WORDS) with children marks the bytes it
    covers outside its children as lead_in, between and closing pieces; any other node has the
    intervals it covers as plain segments. The rows are changed in place and returned.
    """
    kids = {}
    for r in rows:
        if r["parent_key"] is not None:
            kids.setdefault(r["parent_key"], []).append(r)
    cov = {}
    for r in rows:
        r["ext"].setdefault("tax", {})["seg"] = [list(x) for x in r["segments"]]
    for r in sorted(rows, key=lambda r: -len(r["path"])):
        got = [(a, b) for h, a, b, role in r["segments"] if role in ("own", "envelope") and h == text_sha]
        children = kids.get(r["node_key"], [])
        covered = [iv for c in children for iv in cov[c["node_key"]]]
        # A title is evidence within its parent, not a second claim on a
        # table header or paragraph. Resolve it after all siblings, including
        # their descendants, have been projected. Keep a title whole or not at all.
        for c in children:
            if c["kind"] != "heading" or cov[c["node_key"]] or not text_sha:
                continue
            title = _merge((a, b) for h, a, b, role in c["segments"]
                           if role == "evidence" and h == text_sha)
            if not any(a < y and x < b for a, b in title for x, y in covered):
                cov[c["node_key"]] = title
                covered.extend(title)
        got.extend(covered)
        if r["parent_key"] is None:
            got.append((0, text_len))
        m = _merge(got) if text_sha else []
        if m and r["parent_key"] is not None and r["kind"] in CONTAINER_WORDS and kids.get(r["node_key"]):
            m = [(m[0][0], m[-1][1])]   # a node that holds words lies over one interval
        cov[r["node_key"]] = m
    for r in rows:
        k = r["node_key"]
        mine = cov[k]
        cut = _merge(x for c in kids.get(k, []) for x in cov[c["node_key"]])
        if mine and not cut and r["parent_key"] is not None and r["kind"] in CONTAINER_WORDS \
                and kids.get(k):
            # children without bytes (a heading known only by its text): the words come after
            # a heading child, before any other child
            role = "closing" if all(c["kind"] == "heading" for c in kids[k]) else "lead_in"
            r["segments"] = [[text_sha, a, b, role] for a, b in mine]
            continue
        if not mine or r["parent_key"] is None or r["kind"] not in CONTAINER_WORDS or not cut:
            r["segments"] = [[text_sha, a, b, None] for a, b in mine]
            continue
        pieces = _minus(mine, cut)
        first, last = cut[0][0], cut[-1][1]
        r["segments"] = [[text_sha, x, y, "lead_in" if y <= first else "closing" if x >= last else "between"]
                         for x, y in pieces] or [[text_sha, a, b, None] for a, b in mine]
    return rows


def export_rows(rows):
    """Rows as the exporter reads them: the importer's segments back, tree_id dropped."""
    out = []
    for r in rows:
        x = {k: v for k, v in r.items() if k != "tree_id"}
        tax = (x.get("ext") or {}).get("tax")
        if tax is not None and "seg" in tax:
            x["segments"] = [tuple(s) for s in tax["seg"]]
            x["ext"] = dict(x["ext"], tax={k: v for k, v in tax.items() if k != "seg"})
        out.append(x)
    return out


if __name__ == "__main__":
    import sys
    main(sys.argv[1:])
