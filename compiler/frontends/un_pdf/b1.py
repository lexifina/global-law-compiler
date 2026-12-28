"""B1 baseline bundle for P8 (UN treaty PDFs, text layer): one pinned commit, a seeded sample of
2,000 of the frozen input ids, the sample's trees built twice at that commit, the identity
contract keys (compiler/ids) and the builder's own computation of the glcv checks (a self-test;
the verdict is the verifier's).

Eligible inputs: the ids of the frozen list (ast-scratch/glc-p8-pdf/frozen.json: [id, path,
sha256]) whose metadata file hash equals the frozen hash. Sample: random.Random(seed).sample(eligible, n)
over the eligible list in the order written in bundle.json (the rule of glcv/baseline.py), listed in id order.

Keys per tree:
  q: acquisition_key(source sha, holding, path, "retrieved_at", held instant only; otherwise pending)
  m: rendition_key(x:, "print_text_layer", [(text sha, "un-pdf-text-layer@poppler-<v>-layout")])
  t: tree_key(w:, x:, m:, build_spec)   build_spec: schema "ast/1", implementation digest (incl. shared modules), extract.py,
     adapter.py for labels (the label rules live in adapter.py)
  n: node_key(t:, ord path), the root path is [] (FLAG-70148); c: content_key(own words);
  b: subtree_key(c:, kind, children, not_read per C04)
  e: pexpr_key(enacted_text(spans)) for provisions: ordered segments minus the printed label on the
     heading line. Rows with ext.identity_pending get no p: and are counted by group."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import random
import shutil
import subprocess
import sys

from compiler.frontends.common.enacted_spans import enacted_spans
import time

SEED = "glc-p8-pdf/B1/1"
N = 2000
HARNESS = "c51594e51da5d22c6aeb3757f2eefa9ed7556108"
# compiler/ids is taken from main at this commit (keys.py equal to the 6675c9d pin)
IDENTITY = "9499c8f977519c4ae0bcb4434e87d58f23015093"
IDS = {"glc-core-id": IDENTITY, "glc-core-store": "81e3d1f"}
OUT = "/data/lint/ast-store/glc-p8-pdf/b1"
FROZEN = "/data/lint/ast-scratch/glc-p8-pdf/frozen.json"
FORMAT = "print_text_layer"
PKG = os.path.dirname(os.path.abspath(__file__))



def counts_block(smap, att, sample, tid_of, so, damaged=()):
    """The counts block of the bundle: the basis, how many sampled sources state a count, the reasons
    the others state none, and the damaged-source list (rule 3: listed, never repaired)."""
    why = {}
    for s in att:
        if s.get("id") in sample and s.get("stated") is None:
            k = s.get("stated_none") or "no declared or printed count"
            why[k] = why.get(k, 0) + 1
    return {"stated": sum(1 for r in smap if r["stated_provisions"] is not None),
            "basis": "stated_provisions: the number of articles the text declares in words, for texts "
                     "without article heading lines (adapter.stated_count); otherwise the printed article "
                     "sequence, when every language run is 1..N with no gap, no repeat, equal N and no "
                     "unnumbered heading line (adapter.printed_sequence); others state no count",
            "not_stated": dict(sorted(why.items())), "damaged_sources": list(damaged),
            "source_map": os.path.join(so, "source_map.jsonl")}

def _sha(b):
    return hashlib.sha256(b).hexdigest()


def rank(seed, i):
    return _sha(("%s\0%s" % (seed, i)).encode())


def draw(ids, n=N, seed=SEED):
    """The harness rule (glcv/baseline.py): random.Random(seed).sample(ids, n) over ids in the
    order given (the eligible order written in bundle.json), or all when fewer; listed in id order."""
    ids = list(ids)
    return sorted(random.Random(seed).sample(ids, n) if len(ids) > n else ids)


def stated_sample(path, frozen):
    """The ids of an earlier sample, one per line, to rebuild the same documents. Every id must be in
    the frozen list and stand once; the list is used as it is, never topped up or redrawn."""
    with open(path, encoding="utf-8") as f:
        ids = f.read().split()
    known = {r[0] for r in frozen}
    if not ids or len(set(ids)) != len(ids) or not set(ids) <= known:
        raise ValueError("stated sample: empty, repeated or unknown id")
    return sorted(ids)


def _check_frozen(frozen, man):
    seen = set()
    for i, path, digest in frozen:
        row = man.get(i)
        if (i in seen or not row or row['id'] != i or row['path'] != path or
                not digest or row.get('sha256') != digest):
            raise ValueError(f'duplicate or inconsistent frozen entry: {i}')
        seen.add(i)


def layer_reason(item):
    """Readability before the draw: None when the held file is readable, else the reason.

    too_large: file bytes above adapter.TOO_LARGE; no_text_layer: the extracted text layer
    is blank on every page. The held file's sha256 is recomputed first (also for too_large) and
    must equal the frozen hash.
    """
    from compiler.frontends.un_pdf import adapter, extract
    i, path, digest = item
    held = os.path.join(adapter.READ_ROOT, path)
    size = os.path.getsize(held)
    row = dict(id=i, path=path, source_sha256=digest, bytes=size, pages=None)
    # FLAG-20188: the frozen hash is checked before any exclusion, so an excluded file is
    # still bound to the frozen bytes
    with open(held, 'rb') as f:
        if hashlib.file_digest(f, 'sha256').hexdigest() != digest:
            raise ValueError(f'held hash changed: {i}')
    if size > adapter.TOO_LARGE:
        return dict(row, reason='too_large')
    ex = extract.extract(held)
    if ex['text'].strip():
        return None
    return dict(row, pages=ex.get('pages'), reason='no_text_layer')


def layer_pool(frozen, man, workers=8):
    """Default cohort: every frozen id whose held PDF is readable (size and text layer)."""
    _check_frozen(frozen, man)
    items = sorted(frozen)
    if workers > 1:
        import multiprocessing as mp
        with mp.get_context('spawn').Pool(workers) as pool:
            res = pool.map(layer_reason, items, chunksize=8)
    else:
        res = [layer_reason(x) for x in items]
    eligible = [it[0] for it, r in zip(items, res) if r is None]
    excluded = [r for r in res if r is not None]
    return eligible, excluded


def receipt_pool(frozen, man):
    """Optional strict cohort: an actual retrieval instant, locator and readable layer.

    Keep first exclusion per id. Inventory drift and extraction failures are errors,
    not reasons to redraw. No inference of instants from days or parent metadata.
    """
    from glcv.checks import utc_instant
    _check_frozen(frozen, man)
    eligible, excluded = [], []
    for i, path, digest in sorted(frozen):
        ds = man[i].get('document_source') or {}
        at = ds.get('retrieved_at_utc')
        url = ds.get('url') or man[i].get('official_url')
        if not at:
            reason = 'day_only' if ds.get('retrieved_date_utc') else 'no_revision'
        elif not isinstance(at, str) or not utc_instant(at[:-6] + 'Z' if at.endswith('+00:00') else at):
            reason = 'invalid_instant'
        elif not isinstance(url, str) or not url.strip():
            reason = 'no_locator'
        else:
            r = layer_reason((i, path, digest))
            if r is None:
                eligible.append(i)
                continue
            excluded.append(r)
            continue
        excluded.append(dict(id=i, path=path, source_sha256=digest, reason=reason))
    return eligible, excluded


def list_hash(xs):
    return _sha("".join(x + "\n" for x in xs).encode())


def build_spec(pkg_dir=PKG, schema_version="ast/1"):
    from compiler.frontends.un_pdf.adapter import _impl_digest
    rd = lambda *n: b"".join(open(os.path.join(pkg_dir, x), "rb").read() for x in n)
    return {"schema": _sha(schema_version.encode()), "adapter": _impl_digest(pkg_dir),
            "rules": _sha(rd("extract.py")), "labels": _sha(rd("adapter.py"))}


def recipe(extractor):
    """'text-layer@poppler-24.02.0-layout' -> 'un-pdf-text-layer@poppler-24.02.0-layout'."""
    return "un-pdf-" + extractor


class Bound:
    def __init__(self):
        self.tree, self.node, self.minted = {}, {}, {"work": {}, "expression": {}}
        self.errors, self.counts, self.pending = {}, {}, {}

    def err(self, code):
        self.errors[code] = self.errors.get(code, 0) + 1

    def inc(self, k, n=1):
        self.counts[k] = self.counts.get(k, 0) + n


def _enacted_spans(data, th, segments, label, b):
    # A later segment resumes after another stream or running matter. Only
    # the first segment starts at the printed heading; never hash the gaps.
    head, *rest = segments
    spans = enacted_spans(data, th, head[:3], label, b)
    return [*spans, *(seg[:3] for seg in rest)]


def bind(tables, blob, ids, registry, generation, spec):
    """tables: {name: [rows]}; blob(sha) -> bytes; ids: compiler.ids with .keys and .canon."""
    K, E = ids.keys, ids.canon.IdentityError
    b = Bound()
    acq = {r["acquisition_id"]: r for r in tables["acquisition"]}
    rend = {r["rendition_id"]: r for r in tables["rendition"]}
    from glcv.bundle import Bundle
    from glcv.checks import Index
    ix = Index(Bundle(tables=tables))
    texts = ix.b.blobs
    trow = {(r["text_sha256"], r["acquisition"]): r for r in tables["text"]}
    trees = sorted(tables["tree"], key=lambda t: acq[rend[t["rendition"]]["ext"]["acquisition"]]["path"])
    for addr in sorted({rend[t["rendition"]]["work"] for t in trees}):
        b.minted["work"][addr] = registry.mint("work", "first_seen", generation)
    for wx in sorted({(rend[t["rendition"]]["work"], rend[t["rendition"]]["expression"]) for t in trees}):
        b.minted["expression"][wx] = registry.mint("expression", "first_seen", generation)
    work_of = {t["tree_id"]: rend[t["rendition"]]["work"] for t in trees}
    byt = {}
    for n in tables["node"]:
        byt.setdefault(n["tree_id"], []).append(n)
    provs = []
    for t in trees:
        r = rend[t["rendition"]]
        try:
            data = blob(r["text"])
            if K.text_key(data) != r["text"]:
                raise E("text_hash_mismatch")
            tr = trow.get((r["text"], r["ext"]["acquisition"]))
            if tr is None or tr.get("method") != "text_layer":
                raise E("text_method_unsupported")
            a = acq[tr["acquisition"]]
            src = blob(tr["source_sha256"])
            if K.source_key(src) != tr["source_sha256"] or tr["source_sha256"] != a["source_sha256"]:
                raise E("source_hash_mismatch")
            del src
            ext = a.get("ext") or {}
            rev = a.get("retrieved_at")
            q = None
            if rev:
                b.inc("revision_instant")
                q = K.acquisition_key(a["source_sha256"], a["holding"], a["path"], "retrieved_at", rev)
            else:
                # Acquisition evidence is independent of the tree namespace. Keep the gap visible.
                b.inc("revision_day_only" if ext.get("retrieved_date") else "acquisition_no_revision")
                b.inc("acquisition_pending")
            w, x = b.minted["work"][r["work"]], b.minted["expression"][(r["work"], r["expression"])]
            m = K.rendition_key(x, FORMAT, [(r["text"], recipe(tr["extractor"]))])
            tk = K.tree_key(w, x, m, spec)
        except E as e:
            b.err(e.code); continue
        texts[r["text"]] = data
        b.tree[t["tree_id"]] = {"q": q, "m": m, "t": tk, "w": w, "x": x}
        nodes = {n["node_key"]: n for n in byt.get(t["tree_id"], [])}
        kids = {}
        for n in nodes.values():
            kids.setdefault(n["parent_key"], []).append(n)

        def walk(n, path):
            ch = sorted(kids.get(n["node_key"], []), key=lambda c: c["ord"])
            subs = [(c["kind"], walk(c, path + [c["ord"]])) for c in ch]
            c_ = K.content_key(ix.own_words(n))
            unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
            s_ = K.subtree_key(c_, n["kind"], subs, not_read=unread)
            b.node[n["node_key"]] = {"n": K.node_key(tk, path), "c": c_, "b": s_}
            if n["kind"] == "provision":
                provs.append((n, r["text"], n["segments"]))
            return s_
        try:
            walk(nodes[t["root_key"]], [])
        except E as e:
            b.err(e.code)
    for n, th, segments in provs:
        try:
            lab = n.get("label_raw") if n.get("label_source") == "text" else None
            sp = _enacted_spans(texts[th], th, segments, lab, b)
            b.node[n["node_key"]]["e"] = K.pexpr_key(K.enacted_text({th: texts[th]}, sp))
        except E as e:
            b.err(e.code)
    for n, _, _ in provs:
        ext = n.get("ext") or {}
        if ext.get("identity_pending"):
            g = (work_of[n["tree_id"]], ext.get("number"))
            b.pending[g] = b.pending.get(g, 0) + 1
        else:
            b.inc("provision_without_key")
    b.inc("trees", len(b.tree)); b.inc("nodes", len(b.node)); b.inc("provisions", len(provs))
    b.inc("pending_rows", sum(b.pending.values())); b.inc("pending_groups", len(b.pending))
    for k, v in b.minted.items():
        b.inc("minted_" + k, len(v))
    return b


def persist(bundle, attempts, ids, spec):
    """Replace temporary identifiers before saving, scoring or hashing either build."""
    b = bind(bundle.tables, bundle.blobs.__getitem__, ids, ids.registry.Registry(), "p8-un-b1", spec)
    for table, mapping, field in (("tree", b.tree, "t"), ("node", b.node, "n")):
        if b.errors or len(bundle.rows(table)) != len(mapping) or len({v[field] for v in mapping.values()}) != len(mapping):
            raise ValueError(f"incomplete or nonunique {table} binding: {b.errors}")
    rend = {r["rendition_id"]: r for r in bundle.rows("rendition")}
    for t in bundle.rows("tree"):
        v = b.tree[t["tree_id"]]
        r = rend[t["rendition"]]
        r["ext"].update(source_work=r["work"], source_expression=r["expression"])
        r.update(work=v["w"], expression=v["x"], rendition_id=v["m"])
        t.update(tree_id=v["t"], rendition=v["m"], root_key=b.node[t["root_key"]]["n"],
                 build_spec={"expression": v["x"], "digests": spec})
    for n in bundle.rows("node"):
        v = b.node[n["node_key"]]
        if n["parent_key"] is not None:
            n["parent_key"] = b.node[n["parent_key"]]["n"]
        n.update(tree_id=b.tree[n["tree_id"]]["t"], node_key=v["n"], content_key=v["c"], subtree_key=v["b"])
    for a in attempts:
        if a.get("tree_id"):
            a["tree_id"] = b.tree[a["tree_id"]]["t"]
    bundle.manifest["key_spec"] = "identity/1@" + IDS["glc-core-id"]
    return b


def _ids(root):
    import importlib
    import compiler
    extra = os.path.join(root, "compiler") if root else None
    if extra and extra not in list(compiler.__path__):
        compiler.__path__.append(extra)
    ids = importlib.import_module("compiler.ids")
    for m in ("keys", "canon", "registry"):
        importlib.import_module("compiler.ids." + m)
    return ids


def _w(path, text):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


def git_head(path):
    if os.environ.get("GLC_COMMIT"):
        return os.environ["GLC_COMMIT"]
    return subprocess.run(["git", "-C", path, "rev-parse", "HEAD"], capture_output=True,
                          check=True, text=True).stdout.strip()


def pdftotext_info():
    p = shutil.which("pdftotext")
    return {"path": p, "sha256": _sha(open(p, "rb").read()) if p else None,
            "ld_library_path": os.environ.get("LD_LIBRARY_PATH")}


def _planted(accept, L):
    try:
        pl = accept.planted_row(L, None, scope="live")
    except TypeError:
        pl = accept.planted_row(L, None)
    if isinstance(pl, dict):
        return {k: pl.get(k) for k in ("status", "value", "den", "measured_on", "not_rejected", "inapplicable") if k in pl}
    return str(pl)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--frozen", default=os.environ.get("GLC_UN_FROZEN", FROZEN))
    ap.add_argument("--ids", default=os.environ.get("GLC_IDS", ""), help="extra compiler/ids root (default: the one in this tree)")
    ap.add_argument("--receipt-baseline", action="store_true",
                    help="strict receipt cohort and baseline schema; supply full --harness and fresh --out")
    ap.add_argument("--sample", help="file with the ids of an earlier sample: rebuild those documents instead of a new draw")
    ap.add_argument("--harness")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--run", default="run-p8-un-b1")
    ap.add_argument("--store-out", default=None, help="path the bundle will have in the store (written into bundle.json)")
    a = ap.parse_args()
    if a.sample and a.receipt_baseline:
        ap.error("--sample rebuilds an earlier sample; --receipt-baseline draws a new one")
    if a.receipt_baseline:
        if not a.out or not a.harness or len(a.harness) != 40 or set(a.harness) - set("0123456789abcdef"):
            ap.error("receipt baseline requires explicit --out and full --harness")
        if any(os.path.lexists(os.path.join(a.out, name)) for name in
               ("bundle.json", "trees", "_rerun", "exclusions.jsonl")):
            ap.error("use a fresh output directory")
    a.out = a.out or OUT
    a.harness = a.harness or HARNESS
    from compiler.frontends.un_pdf import run as R, shards as S, adapter
    from compiler.frontends.un_pdf import extract as X
    from glcv.checks import run_all, Index
    from glcv import accept
    t0 = time.time()
    os.makedirs(a.out, exist_ok=True)
    so = a.store_out or a.out
    fz = json.load(open(a.frozen), object_pairs_hook=R.inventory_object)
    man, msha = R.rows()
    R.check_inventory(fz, man)
    if msha != fz["metadata_sha256"]:
        raise SystemExit("metadata hash differs from the frozen list")
    if a.receipt_baseline:
        eligible, excluded = receipt_pool(fz["ids"], man)
        S._jsonl(os.path.join(a.out, "exclusions.jsonl"), excluded)
        if not eligible:
            raise SystemExit("no eligible receipts; exclusions recorded, no bundle")
        sample = draw(eligible)
    else:
        eligible, excluded = layer_pool(fz["ids"], man, a.workers)
        S._jsonl(os.path.join(a.out, "exclusions.jsonl"), excluded)
        sample = stated_sample(a.sample, fz["ids"]) if a.sample else draw(eligible)
    trees, rerun = os.path.join(a.out, "trees"), os.path.join(a.out, "_rerun", "trees")
    for d in (trees, rerun):
        if os.path.exists(d):
            shutil.rmtree(d)
    pins = dict(branch="glc-p8-pdf", commit=git_head(R.ROOT), harness_commit=a.harness,
                metadata_sha256=msha, stage="B1", sample_sha256=list_hash(sample))
    b, att = S.build(sample, man, a.run, trees, a.workers)
    ids, spec = _ids(a.ids), build_spec()
    k1 = persist(b, att, ids, spec)
    b.manifest.update(pins)
    S._save(b, trees)
    pt = S.per_tree(Index(b))
    stats = []
    for s in att:
        if s.get("tree_id"):
            ok, den, g = pt.get(s["tree_id"], (0, 0, 0))
            stats.append(dict(s, replay_num=ok, replay_den=den, replay_gaps=g,
                              replay_ok=(den > 0 and ok == den and g == 0)))
    S._jsonl(os.path.join(trees, "stats.jsonl"), stats)
    S._jsonl(os.path.join(trees, "attempts.jsonl"), att)
    t1 = time.time()
    b2, att2 = S.build(sample, man, a.run, rerun, a.workers)
    k2 = persist(b2, att2, ids, spec)
    b2.manifest.update(pins)
    S._save(b2, rerun)
    S._jsonl(os.path.join(rerun, "attempts.jsonl"), att2)
    res = run_all(b)
    res = res[0] if isinstance(res, tuple) else res
    self_check = {r["check"]: [r["num"], r["den"], bool(r["ok"])] for r in res}
    bad = {r["check"]: [str(x)[:160] for x in (r["examples"] or [])[:3]] for r in res if not r["ok"]}
    d1, d2 = b.digest(), b2.digest()
    keys = {"trees": len(k1.tree), "nodes": len(k1.node), "errors": k1.errors, "counts": k1.counts,
            "pending_groups_example": [list(g) + [v] for g, v in sorted(k1.pending.items(), key=str)[:5]],
            "rerun_tree_keys_equal": k1.tree == k2.tree, "rerun_node_keys_equal": k1.node == k2.node,
            "rerun_bundle_digest_equal": d1 == d2, "rerun_digest": d2}
    del b2
    kmap = [{"node_key": v["n"], **v} for nk, v in sorted(k1.node.items())]
    _w(os.path.join(a.out, "keys.jsonl"), "".join(json.dumps(r, sort_keys=True) + "\n" for r in kmap))
    tmap = [{"tree_id": v["t"], **v} for tid, v in sorted(k1.tree.items())]
    _w(os.path.join(a.out, "tree_keys.jsonl"), "".join(json.dumps(r, sort_keys=True) + "\n" for r in tmap))
    pl = _planted(accept, b)
    _w(os.path.join(a.out, "eligible.txt"), "".join(i + "\n" for i in eligible))
    _w(os.path.join(a.out, "sample.txt"), "".join(i + "\n" for i in sample))
    tid_of = {s["id"]: s.get("tree_id") for s in att}
    st_of = {s["id"]: (s.get("stated"), s.get("stated_basis")) for s in att}
    smap = [{"id": i, "tree_id": tid_of.get(i), "source_sha256": man[i].get("sha256"), "path": man[i]["path"],
             "stated_provisions": st_of[i][0], "count_kind": "provision",
             "count_basis": st_of[i][1] or "source states no count"} for i in sample if tid_of.get(i)]
    absent = [s["id"] for s in att if not s.get("tree_id")]
    for row in smap:
        # every row names the bundle shard that holds its tree (bundle["store"] == ["trees"])
        row["shard"] = "trees"
        if a.receipt_baseline:
            row["path"] = os.path.join(adapter.HOLDING, row["path"])
    _w(os.path.join(a.out, "source_map.jsonl"), "".join(json.dumps(r, sort_keys=True) + "\n" for r in smap))
    reasons = {}
    for n in b.tables.get("node", []):
        if n["kind"] == "unparsed":
            k = (n.get("ext") or {}).get("reason_code") or "none"
            reasons[k] = reasons.get(k, 0) + 1
    outc = {}
    for s in att:
        outc[s["outcome"]] = outc.get(s["outcome"], 0) + 1
    bundle = {
        "job": "glc-p8-pdf", "branch": "glc-p8-pdf", "stage": "B1",
        "commit": pins["commit"], "harness_commit": a.harness, "ids": IDS,
        "metadata": {"path": getattr(R, "META", None), "sha256": msha},
        "eligible_info": {"path": os.path.join(so, "eligible.txt"), "n": len(eligible),
                     "sha256": list_hash(eligible), "rule": ("ids of frozen.json, metadata hash equal, held sha256 equal, bytes <= TOO_LARGE, "
                              "text layer not blank (decided before the draw)")},
        "exclusions": {"path": os.path.join(so, "exclusions.jsonl"), "n": len(excluded),
                       "reasons": {r: sum(1 for x in excluded if x["reason"] == r) for r in sorted({x["reason"] for x in excluded})}},
        "sample_info": {"seed": SEED, "n": len(sample), "path": os.path.join(so, "sample.txt"),
                   "sha256": list_hash(sample), "rule": ("the ids of an earlier sample, rebuilt; not a new draw (%s)" % os.path.abspath(a.sample) if a.sample else
                            "random.Random(seed).sample(eligible, %d) over eligible in bundle order, or all when fewer; listed in id order" % N)},
        "absent": {"n": len(absent), "ids": absent, "note": "drawn, attempted, no tree; see attempts.jsonl"},
        "rerun": {"path": os.path.join(so, "_rerun", "trees"), "digest": d2},
        "trees": {"path": os.path.join(so, "trees"), "digest": d1,
                  "rows": {t: len(v) for t, v in sorted(b.tables.items())}},
        "keys": {"path": os.path.join(so, "keys.jsonl"), **keys},
        "tree_keys": {"path": os.path.join(so, "tree_keys.jsonl")},
        "counts": counts_block(smap, att, sample, tid_of, so),
        "outcomes": outc, "unparsed_reasons": reasons,
        "per_tree_replay": {"ok": sum(1 for s in stats if s["replay_ok"]), "den": len(stats)},
        "extractor": {"name": X.EXTRACTOR, "recipe": recipe(X.EXTRACTOR), "poppler": X.POPPLER,
                      "pdftotext": pdftotext_info()},
        "host": platform.node(), "python": sys.version,
        "spec": spec, "planted": pl, "self_check": self_check, "self_check_bad": bad,
        "replay": "python -m compiler.frontends.un_pdf.b1 --out <dir> (same commit, harness, ids, corpus)",
        "seconds": round(time.time() - t0, 1), "build_seconds": round(t1 - t0, 1),
        "built": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "note": "self_check is the builder's own computation, not a verdict",
    }
    # top-level fields read by the baseline harness (both cohorts)
    bundle.update(eligible=list(eligible), sample=list(sample), seed=SEED, harness=a.harness,
                  identity=IDENTITY, store=["trees"], source_map="source_map.jsonl",
                  exclusions_file="exclusions.jsonl")
    if a.receipt_baseline:
        bundle.update(exclusions="exclusions.jsonl", excluded=len(excluded), frozen=len(fz["ids"]),
                      rule="held UTC retrieval instant and locator, size limit, nonblank text layer",
                      replay="python -m compiler.frontends.un_pdf.b1 --receipt-baseline --harness "
                             + a.harness + " --out <fresh-dir> (same commit, ids, frozen inventory and corpus)")
    if "unts-i-35236" in sample:
        bundle["note_unts_i_35236"] = ("gen1 150 provisions, gen2 75: duplicate stream fix "
                                       "(the same text stream was read twice)")
    _w(os.path.join(a.out, "bundle.json"), json.dumps(bundle, indent=1, sort_keys=True, default=str) + "\n")
    print(json.dumps({"digest": d1, "outcomes": outc, "reasons": reasons, "keys_equal":
                      [keys["rerun_tree_keys_equal"], keys["rerun_node_keys_equal"]],
                      "digest_equal": d1 == d2, "replay": bundle["per_tree_replay"],
                      "bad": sorted(bad), "seconds": bundle["seconds"]}, sort_keys=True))


if __name__ == "__main__":
    main()
