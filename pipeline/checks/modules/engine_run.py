# detector-id: wording,figures,numbering,outdated,names,refs,notes,eu engine: 6d35a6181f9246b2e363139efb373cac4e68733c
# From our linting engine, run.py. It needs the rest of the engine to run.
"""Run every detector on index/<cc>: pass 1 builds each act's unit structure, pass 2 parses and resolves citations and
runs the detectors. Writes index/<cc>/citations.parquet, results/<cc>/faults.parquet + faults.jsonl + summary.json."""
from __future__ import annotations

import gc
import io
import json
import mmap
import os
import pickle
import time
import zlib
from collections import Counter, OrderedDict
from itertools import islice
from multiprocessing import get_context
import threading

import pyarrow as pa
import pyarrow.parquet as pq

from lawlint.detectors import common as C
from lawlint.detectors.citations import CIT_SCHEMA, ActLookup, cit_row, resolve
from lawlint.detectors.numbering import numbering_faults
from lawlint.detectors.refs import ref_faults
from lawlint.detectors import figures, outdated, punctuation, refdata
from lawlint.detectors.wording import wording_faults
from lawlint import scope as LSC
from lawlint.grammars import loader

G = {}


def _blob(obj) -> bytes:
    """obj pickled (protocol 2, so blobs can be spliced into one stream by _save_structs)."""
    bio = io.BytesIO()
    pickle.Pickler(bio, protocol=2).dump(obj)
    return bio.getvalue()


class _Structs:
    """act_id -> pass-1 structure, held as zlib-compressed pickled bytes in a file mapped into memory and unpickled on
    demand (the last few hundred kept per process): the bytes live in the page cache, shared by every worker, and are
    never copied into a worker's own memory."""

    def __init__(self, path, keep: int | None = None):
        self.path, self.fh, self.index, self.mm, self.off = path, open(path, "wb"), {}, None, 0
        self.keep, self.cache = keep or int(os.environ.get("LAWLINT_STRUCT_CACHE", "512")), OrderedDict()

    def add(self, k, b):
        self.fh.write(b)
        self.index[k] = (self.off, len(b))
        self.off += len(b)

    def seal(self):
        self.fh.close()
        with open(self.path, "rb") as fh:
            self.mm = mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ) if self.off else b""

    def raw(self, k):
        o = self.index.get(k)
        return None if o is None else self.mm[o[0]:o[0] + o[1]]

    def raw_items(self):
        for k in self.index:
            yield k, self.raw(k)

    def close(self):
        if isinstance(self.mm, mmap.mmap):
            self.mm.close()
        self.mm = None
        try:
            os.unlink(self.path)
        except FileNotFoundError:
            pass

    def get(self, k, default=None):
        st = self.cache.get(k)
        if st is not None:
            self.cache.move_to_end(k)
            return st
        b = self.raw(k)
        if b is None:
            return default
        st = self.cache[k] = pickle.loads(zlib.decompress(b))
        if len(self.cache) > self.keep:
            self.cache.popitem(last=False)
        return st

    def __getitem__(self, k):
        st = self.get(k)
        if st is None:
            raise KeyError(k)
        return st

    def __contains__(self, k):
        return k in self.index

    def __len__(self):
        return len(self.index)


def _bounded(it, sem):
    """it, holding one count of sem per item handed out (released when its result is taken): the pool's feeder thread
    otherwise reads ahead into the task queue without limit when the workers are slower than the reader."""
    for x in it:
        sem.acquire()
        yield x


def _recycle():
    """tasks per worker before it is replaced (LAWLINT_TASKS_PER_WORKER, 0 = never): over a large country a worker's
    memory grows with every act."""
    n = int(os.environ.get("LAWLINT_TASKS_PER_WORKER", "5000"))
    return n or None


def _child_init():
    gc.freeze()   # the objects a worker inherits stay out of its collections, so their pages stay shared with the parent


DET_KINDS = {"refs": {"danglingRef", "refToInactive", "wrongReference"},
             "numbering": {"duplicateDesignation", "designationGap"}, "punctuation": {"punctuation", "extraWord"},
             "wording": {"failedAmendment"}, "figures": {"figureSlip"},
             "outdated": {"staleName", "expired", "heldUnconstitutional", "lateExtension"}}
# lateExtension is now a sub-tag of expired (field 'subkind'); the old kind name stays listed above
# only so that a --merge rerun clears any row still carrying it.


def _pack(act):
    if G.get("lang"):
        return loader.load(G["lang"])
    langs = [(act or {}).get("language")] + list(G["meta"].get("languages") or [])
    key = tuple(x for x in langs if x)
    p = G["packs"].get(key)
    if p is None:
        p = G["packs"][key] = loader.pack_for(key)
    return p


def _pass1(item):
    act_id, rows = item
    act = G["acts"].get(act_id)
    return act_id, C.act_struct(act_id, rows, _pack(act), G["as_of"])


def _pass1_blob(item):
    act_id, st = _pass1(item)
    return act_id, zlib.compress(_blob(st), 1)   # held compressed: a pass-1 structure pickles to ~30 KB per act in India


def _quality_aligned(cc):
    """True when index/<cc>/quality.parquet holds the provisions' prov_ids in the same row order (then it is read beside
    provisions.parquet batch by batch, not held whole as a dict)."""
    qp, pp = C.INDEX / cc / "quality.parquet", C.INDEX / cc / "provisions.parquet"
    if not qp.exists():
        return False
    qf, pf = pq.ParquetFile(qp), pq.ParquetFile(pp)
    if qf.metadata.num_rows != pf.metadata.num_rows:
        return False
    import polars as pl
    if pl.scan_parquet(pp).select(pl.col("prov_id").n_unique()).collect().item() != pf.metadata.num_rows:
        return False                          # a repeated prov_id: the dict keeps its last quality row, so use the dict
    seen, last = set(), None                  # grouped by act, as C.iter_act_bundles reads it unsorted
    for b in pf.iter_batches(batch_size=200_000, columns=["act_id"]):
        for a in b.column(0).to_pylist():
            if a != last:
                if a in seen:
                    return False
                seen.add(a)
                last = a
    del seen
    qi = qf.iter_batches(batch_size=500_000, columns=["prov_id"])
    for b in pf.iter_batches(batch_size=500_000, columns=["prov_id"]):
        n, parts = len(b), []
        while sum(len(x) for x in parts) < n:
            parts.append(next(qi))
        qa = pa.concat_arrays([x.column(0) for x in parts])
        if len(qa) != n or not qa.equals(b.column(0)):
            return False
    return True


def _row_groups(path, columns, pylist=True):
    """The rows of a parquet file in order, read one row group at a time (iter_batches keeps its read buffers
    alive across the whole file, which on the largest index grows the reading process by tens of GB)."""
    pf = pq.ParquetFile(path)
    for i in range(pf.metadata.num_row_groups):
        t = pf.read_row_group(i, columns=columns)
        if pylist:
            yield from t.to_pylist()
        else:
            yield t
        del t


def _bundles(cc: str, batch_rows: int = 50_000):
    """C.iter_act_bundles, with the quality overrides streamed beside the provisions when the two files are aligned."""
    path = C.INDEX / cc / "provisions.parquet"
    pf = pq.ParquetFile(path)
    if not _quality_aligned(cc):
        yield from C.iter_act_bundles(cc, batch_rows)
        return
    cols = [c for c in C.PROV_COLS if c in pf.schema_arrow.names]
    qrows = _row_groups(C.INDEX / cc / "quality.parquet", ["prov_id", "quality", "quality_score"])
    cur, rows = None, []
    for b in _row_groups(path, cols, pylist=False):
        for r in b.to_pylist():
            q = next(qrows)
            r["quality"], r["quality_score"] = q["quality"], q["quality_score"]
            if r["act_id"] != cur:
                if rows:
                    yield cur, sorted(rows, key=lambda x: (x.get("seq") is None, x.get("seq")))
                cur, rows = r["act_id"], []
            rows.append(r)
    if rows:
        yield cur, sorted(rows, key=lambda x: (x.get("seq") is None, x.get("seq")))


def _live_act(act):
    return (act or {}).get("status") in (None, "in-force", "unknown", "not-yet") and not (
        (act or {}).get("in_force_to") and str(act["in_force_to"])[:10] <= G["as_of"])


def _pass2(item):
    act_id, rows = item
    act = G["acts"].get(act_id) or {}
    pack = _pack(act)
    st = G["structs"].get(act_id) or {"tops": {}, "codes": set(), "max": 0, "n": 0, "ok": 0}
    ctx = dict(structs=G["structs"], acts=G["acts"], meta=G["meta"], cc=G["cc"], as_of=G["as_of"])
    faults, cits = [], []
    live = _live_act(act)
    dets = G["detectors"]
    try:
        if live and "numbering" in dets:
            faults += numbering_faults(act_id, rows, act, st, pack, ctx)
    except Exception as e:  # one act never stops a country
        faults.append({"_error": f"numbering {act_id}: {e!r}"})
    # the unit each row belongs to
    unit_of = {}
    for (ser, lab), units in st["tops"].items():
        for u in units:
            unit_of[u.prov_id] = u
    cur = None
    for r in rows:
        p = list(r.get("path") or [])
        tp = C.top_pos(p)
        if r["prov_id"] in unit_of:
            cur = unit_of[r["prov_id"]]
        elif tp is None:
            cur = None
        text = r.get("text") or ""
        q = r.get("quality") or "ok"
        if not text.strip() or q == "unread":
            continue
        row_live = live and q == "ok" and not (r.get("in_force_to") and str(r["in_force_to"])[:10] <= G["as_of"])
        if cur is not None and cur.inactive:
            row_live = False
        amending = bool(pack.amend_rx and pack.amend_rx.search(text))
        ctx["src_top"], ctx["amending"] = cur, amending
        ctx["main_body"] = tp is not None and not C.series_key(p, tp)
        try:
            for c in pack.citations(text):
                res = resolve(c, act_id, cur, G["structs"], G["lookup"], None, pack.unprinted)
                cits.append(cit_row(r, c, res, pack))
                if row_live and "refs" in dets:
                    faults += ref_faults(r, act, c, res, pack, ctx)
            if row_live and "punctuation" in dets:
                faults += punctuation.faults(r, act, pack, ctx)
            if row_live and "wording" in dets:
                faults += wording_faults(r, act, pack, ctx)
            if row_live and "figures" in dets:
                faults += figures.faults(r, act, pack, ctx)
            if row_live and "outdated" in dets:
                faults += outdated.faults(r, act, pack, ctx)
            if row_live and "refs" in dets and ctx["main_body"]:
                faults += refdata.eu_faults(r, act, pack, ctx)
        except Exception as e:
            faults.append({"_error": f"{r['prov_id']}: {e!r}"})
    # an act whose own references mostly fail to resolve: its numbering, or the pack's reading of it, is not reliable
    own = [c for c in cits if c["target_act_id"] == act_id and c["resolution"] in ("self", "not_found_in_act")]
    nf = sum(1 for c in own if c["resolution"] == "not_found_in_act")
    if len(own) >= 10 and nf / len(own) > 0.3:
        keep = [f for f in faults if not (f.get("kind") == "danglingRef" and f.get("act_id") == act_id
                                          and json.loads(f.get("evidence") or "{}").get("target_act") in (act_id, None))]
        faults = keep + [{"_withheld": len(faults) - len(keep)}]
    return faults, cits


def run(cc: str, workers: int | None = None, detectors=("refs", "numbering", "punctuation", "wording", "figures", "outdated"), out=None,
        write_citations=True, log=print, lang=None, merge=False, levels=None):
    """levels: which document levels are analysed: None or "coverage" (constitution, acts, secondary, subnational,
    local), "all", or a comma list. A document of any other level (and one the level file does not list) is held only:
    its structure is still read in pass 1, so that references to it from analysed documents resolve as before, but it
    is never handed to pass 2, so no check and no citation extraction runs on it (summary: skipped_documents,
    skipped_provisions, skipped_by_level). As a safety net, any fault of a held document that is still present (kept
    from an earlier run by a merge) goes to faults_out_of_scope.jsonl. When the level file cannot be used nothing is
    skipped or split and the summary says so."""
    t0 = time.time()
    wanted = LSC.parse_levels(levels)
    scope, sidecar = _scope(cc, wanted, log)
    skipped = {}
    meta = C.read_meta(cc)
    acts = C.read_acts(cc)
    G.clear()
    G.update(cc=cc, meta=meta, acts=acts, packs={}, as_of=C.AS_OF, detectors=set(detectors), lang=lang)
    workers = workers or int(os.environ.get("LAWLINT_WORKERS", "16"))
    mp = get_context("fork")
    od = out or C.RESULTS / cc
    od.mkdir(parents=True, exist_ok=True)
    structs = _Structs(od / f".structs.blobs.{os.getpid()}")
    sem = threading.Semaphore(workers * 16)
    with mp.Pool(workers, maxtasksperchild=_recycle(), initializer=_child_init) as pool:
        for act_id, b in pool.imap_unordered(_pass1_blob, _bounded(_bundles(cc), sem), chunksize=4):
            sem.release()
            structs.add(act_id, b)
    structs.seal()
    log(f"{cc}: pass 1 {len(structs)} acts {time.time() - t0:.0f}s")
    _save_structs(cc, structs, out)
    G.update(structs=structs, lookup=ActLookup(acts))
    # faults go to a spill file while pass 2 runs and are read back once the structures are freed
    spill_p = od / f".faults.spill.{os.getpid()}.jsonl"
    spill = open(spill_p, "w", encoding="utf-8")
    n_err, err_sample, n_cit, withheld = 0, [], 0, 0
    res_count = Counter()
    cit_path = C.INDEX / cc / "citations.parquet"
    if merge and "refs" not in detectors:
        write_citations = False               # a partial re-run keeps the citations of the full run
    writer = pq.ParquetWriter(str(cit_path) + ".tmp", CIT_SCHEMA) if write_citations else None
    buf = []
    gc.collect()
    gc.freeze()                               # forked workers do not copy the parent's objects by collecting them
    sem = threading.Semaphore(workers * 16)
    with mp.Pool(workers, maxtasksperchild=_recycle(), initializer=_child_init) as pool:
        for fs, cits in pool.imap_unordered(_pass2, _bounded(_analysed(_bundles(cc), scope, wanted, skipped), sem), chunksize=2):
            sem.release()
            for f in fs:
                if "_withheld" in f:
                    withheld += f["_withheld"]
                    continue
                if "_error" in f:
                    n_err += 1
                    if len(err_sample) < 5:
                        err_sample.append(f["_error"])
                else:
                    spill.write(json.dumps(f, ensure_ascii=False) + "\n")
            n_cit += len(cits)
            res_count.update(c["resolution"] for c in cits)
            if writer:
                buf += cits
                if len(buf) > 200_000:
                    writer.write_table(pa.Table.from_pylist(buf, schema=CIT_SCHEMA))
                    buf = []
    gc.unfreeze()
    spill.close()
    G.pop("structs", None)
    G.pop("lookup", None)
    structs.close()
    del structs
    gc.collect()
    with open(spill_p, encoding="utf-8") as fh:
        faults = [json.loads(x) for x in fh]
    os.unlink(spill_p)
    if writer:
        if buf:
            writer.write_table(pa.Table.from_pylist(buf, schema=CIT_SCHEMA))
        writer.close()
        os.replace(str(cit_path) + ".tmp", cit_path)
    # a country whose references to the same act fail often: dangling references need reading against the official text
    own_ok, own_nf = res_count.get("self", 0), sum(1 for f in faults if f["kind"] == "danglingRef")
    low = own_ok and own_nf / (own_ok + own_nf) > 0.05
    if low:
        for f in faults:
            if f["kind"] == "danglingRef":
                f["basis"] = "reading"
    if merge:
        # keep every kind the re-run detectors do not produce; replace the rest
        replace = set().union(*(DET_KINDS.get(d, set()) for d in detectors)) | {f["kind"] for f in faults}
        old = C.RESULTS / cc / "faults.jsonl"
        if old.exists():
            with open(old, encoding="utf-8") as fh:
                # kept: every kind this run did not produce, and whatever an earlier run left on a document this run
                # did not analyse (so that _apply_levels moves it to the side file instead of it being lost)
                kept = [x for x in map(json.loads, fh)
                        if x["kind"] not in replace or (scope is not None and not scope.inside(x.get("act_id"), wanted))]
            faults = kept + faults
    faults, side, lv_info = _apply_levels(cc, od, faults, wanted, merge, replace if merge else None, log, scope=(scope, sidecar))
    lv_info.update(skipped_documents=sum(v[0] for v in skipped.values()), skipped_provisions=sum(v[1] for v in skipped.values()),
                   skipped_by_level={k: {"documents": v[0], "provisions": v[1]} for k, v in sorted(skipped.items())})
    if scope is not None:
        log(f"{cc}: held levels not analysed: {lv_info['skipped_documents']} documents, {lv_info['skipped_provisions']} provisions "
            f"{ {k: v[0] for k, v in sorted(skipped.items())} }")
    n = C.write_faults(cc, faults, out)
    by_kind = Counter(f["kind"] for f in {f["id"]: f for f in faults}.values() if f["kind"] not in C.OFF_KINDS)
    if merge and (C.RESULTS / cc / "summary.json").exists():
        prev = json.loads((C.RESULTS / cc / "summary.json").read_text(encoding="utf-8"))
        n_cit, res_count = prev.get("citations", n_cit), Counter(prev.get("resolution") or {})
    summary = {"cc": cc, "as_of": C.AS_OF, "built_at": C.now_utc(), "corpus_commit": meta.get("corpus_commit"),
               "acts": len(acts), "faults": n, "by_kind": dict(by_kind.most_common()), "citations": n_cit,
               "resolution": dict(res_count.most_common()), "errors": n_err, "error_sample": err_sample,
               "seconds": round(time.time() - t0), "detector_version": C.VERSION,
               "dangling_withheld_unreliable_acts": withheld, "merged_detectors": sorted(detectors) if merge else None, "dangling_basis": "reading" if low else "mechanical",
               "packs": sorted({p.lang + "@" + p.version for p in G["packs"].values()}) or None}
    summary.update(lv_info)
    (od / "summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding="utf-8")
    log(f"{cc}: {n} faults {dict(by_kind)} citations {n_cit} {dict(res_count)} errors {n_err} {time.time() - t0:.0f}s")
    return summary


OUT_OF_SCOPE = "faults_out_of_scope.jsonl"


def _scope(cc, wanted, log):
    """(the level file of index/<cc> when it can be used and levels are filtered, else None; its state for the summary)"""
    if LSC.is_all(wanted):
        return None, None
    try:
        sc = LSC.load(C.INDEX / cc, refresh_stale=True)
        state = sc.state
    except Exception as e:                                       # never lose a lint run to the level file
        sc, state = None, "error: " + str(e)[:200]
    if sc is None or not sc.ok:
        log(f"{cc}: levels not applied, sidecar {state}")
        sc = None
    return sc, state


def _analysed(bundles, scope, wanted, skipped):
    """the documents pass 2 may read: those whose level is wanted. The rest are counted in `skipped` (level ->
    [documents, provisions]; a document without a level counts as unsorted) and never reach a check."""
    for act_id, rows in bundles:
        if scope is not None and not scope.inside(act_id, wanted):
            o = skipped.setdefault(scope.level(act_id) or "unsorted", [0, 0])
            o[0] += 1
            o[1] += len(rows)
            continue
        yield act_id, rows


def _apply_levels(cc, od, faults, wanted, merge, replace, log, scope=None):
    """split the faults by document level (index/<cc>/levels.parquet). Returns (faults for faults.jsonl, rows written
    to the side file, summary keys). The run itself hands no held document to a check, so this only finds what an
    earlier run left: with merge, the kept kinds are split too. scope: (Scope or None, state) already loaded by run().
    When the sidecar cannot be read or is out of date and cannot be written again, nothing is filtered and the summary
    says so."""
    info = {"levels": LSC.label(wanted), "levels_applied": "all", "out_of_scope": 0, "out_of_scope_by_level": {}, "sidecar": None}
    side_p = od / OUT_OF_SCOPE
    sc, info["sidecar"] = scope if scope is not None else _scope(cc, wanted, log)
    if sc is None and not LSC.is_all(wanted):
        info["levels_applied"] = "all (sidecar %s)" % info["sidecar"]
    old_side = []
    if side_p.exists():
        with open(side_p, encoding="utf-8") as fh:
            # rows of an earlier run: a document that is still held was not analysed by this run, so its rows are
            # the only record and stay; the rest stay only when a merge did not run their kind again
            old_side = [x for x in map(json.loads, fh)
                        if (merge and x["kind"] not in replace) or (sc is not None and not sc.inside(x.get("act_id"), wanted))]
    outside = []
    if sc is not None:
        info["levels_applied"] = info["levels"]
        faults, outside, why = sc.split(faults, wanted)          # with merge: the kept kinds as well as the new ones
        for f in outside:
            f["level"] = sc.level(f.get("act_id"))
        info["out_of_scope_by_level"] = dict(why.most_common())
    seen, side = set(), []
    for f in old_side + outside:
        if f["id"] not in seen and f["kind"] not in C.OFF_KINDS:
            seen.add(f["id"])
            side.append(f)
    info["out_of_scope"] = len(side)
    if side or side_p.exists():
        tmp = od / (OUT_OF_SCOPE + ".tmp.%d" % os.getpid())
        with open(tmp, "w", encoding="utf-8") as fh:
            for f in side:
                fh.write(json.dumps(f, ensure_ascii=False) + "\n")
        os.replace(tmp, side_p)
    return faults, side, info


# ------------------------------------------------------------------------------------------------ one provision, one text
def _save_structs(cc, structs, out=None):
    od = out or C.RESULTS / cc
    od.mkdir(parents=True, exist_ok=True)
    tmp = od / f".structs.pkl.{os.getpid()}.tmp"
    with open(tmp, "wb") as fh:
        if isinstance(structs, _Structs):
            # one pickled dict, written from the held bytes without unpickling them (protocol 2 opcodes spliced)
            fh.write(b"\x80\x02}")
            items = structs.raw_items()
            while True:
                chunk = list(islice(items, 1000))
                if not chunk:
                    break
                fh.write(b"(")
                for k, b in chunk:
                    fh.write(_blob(k)[2:-1])
                    fh.write(memoryview(zlib.decompress(b))[2:-1])
                fh.write(b"u")
            fh.write(b".")
        else:
            pickle.dump(structs, fh, protocol=pickle.HIGHEST_PROTOCOL)
    os.replace(tmp, od / ".structs.pkl")


def _load_structs(cc):
    p = C.RESULTS / cc / ".structs.pkl"
    if p.exists() and p.stat().st_mtime >= (C.INDEX / cc / "provisions.parquet").stat().st_mtime:
        with open(p, "rb") as fh:
            return pickle.load(fh)
    structs = {}
    for act_id, rows in C.iter_act_bundles(cc):
        structs[act_id] = _pass1((act_id, rows))[1]
    _save_structs(cc, structs)
    return structs


def run_provision(cc: str, prov_id: str, text: str | None = None,
                  detectors=("refs", "numbering", "punctuation", "wording", "figures", "outdated"), levels=None):
    """the faults of one provision of index/<cc>, as a full run would report them; with text, its words are replaced
    first (a seeded fault). Returns (faults, citations). levels as in run(): a provision of a document whose level is
    not wanted is not analysed and gives ([], [])."""
    import pyarrow.dataset as ds
    wanted = LSC.parse_levels(levels)
    scope, _ = _scope(cc, wanted, lambda *a: None)
    meta, acts = C.read_meta(cc), C.read_acts(cc)
    G.clear()
    G.update(cc=cc, meta=meta, acts=acts, packs={}, as_of=C.AS_OF, detectors=set(detectors))
    d = ds.dataset(C.INDEX / cc / "provisions.parquet")
    hit = d.to_table(filter=ds.field("prov_id") == prov_id, columns=["act_id"]).column(0).to_pylist()
    if not hit:
        raise KeyError(f"{cc}: no provision {prov_id}")
    act_id = hit[0]
    if scope is not None and not scope.inside(act_id, wanted):
        return [], []
    cols = [c for c in C.PROV_COLS if c in d.schema.names]
    rows = sorted(d.to_table(filter=ds.field("act_id") == act_id, columns=cols).to_pylist(),
                  key=lambda r: (r.get("seq") is None, r.get("seq")))
    qual = C.read_quality(cc)
    for r in rows:
        if r["prov_id"] in qual:
            r["quality"], r["quality_score"] = qual[r["prov_id"]]
        if text is not None and r["prov_id"] == prov_id:
            r["text"] = text
    structs = _load_structs(cc)
    structs[act_id] = _pass1((act_id, rows))[1]
    G.update(structs=structs, lookup=ActLookup(acts))
    fs, cits = _pass2((act_id, rows))
    return [f for f in fs if f.get("prov_id") == prov_id or "_error" in f], [c for c in cits if c["src_prov_id"] == prov_id]


def run_text(lang: str, text: str, cc: str = "xx", detectors=("refs", "numbering", "punctuation", "wording", "figures", "outdated"),
             as_of: str | None = None, act: dict | None = None):
    """the faults the engine reports on one text taken as one unit of a one-act index (references resolve inside it)."""
    from lawlint.grammars import loader
    pack = loader.load(lang)
    top = pack.top_levels[0]
    act_id = "text"
    a = dict(act_id=act_id, cc=cc, kind="statute", title="text", language=lang, status="in-force", history="current")
    a.update(act or {})
    rows = [dict(prov_id=f"{act_id}#{top}:1", act_id=act_id, seq=1, path=[f"{top}:1"], label_raw=None, heading=None,
                 text=text, in_force_from=None, in_force_to=None, file="text", line_start=1, line_end=text.count("\n") + 1,
                 quality="ok", quality_score=1.0)]
    G.clear()
    G.update(cc=cc, meta={"languages": [lang]}, acts={act_id: a}, packs={}, as_of=as_of or C.AS_OF, detectors=set(detectors))
    G.update(structs={act_id: _pass1((act_id, rows))[1]}, lookup=ActLookup({act_id: a}))
    return _pass2((act_id, rows))
