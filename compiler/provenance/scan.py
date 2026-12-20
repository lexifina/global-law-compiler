"""Trace check: every Lean / Z3 artefact resolves through its glc-prov/1 records.

Two inputs: a root to walk, or the hourly compile check's inventory (status.jsonl: path, kind, status,
sha), so the trace check sees exactly the artefacts whose proofs are checked and reports both
together: an artefact is VERIFIED only when it compiles (pass) and its places resolve.
One JSON line per artefact in `out`; the summary counts artefacts and places by status.
A Python file counts as a Z3 artefact only if it imports z3. Lake build folders are skipped."""
import json
import os
import re

from .gate import check_artefact, index_registry, records_for
from .model import COPIES, ORDER
from .store import iter_registry_records

DEFAULT = ("**/*.lean", "**/*.smt2", "**/*.py")
SKIP = ("/.lake/", "/lake-packages/", "/__pycache__/", "/.git/", "/node_modules/")
_Z3 = re.compile(r"^\s*(?:import z3|from z3 import)", re.M)


class NoStore:
    """Used when no key-store release exists yet: nothing resolves, but presence of records is still checked."""
    release = None

    def occurrences(self, pk):
        return []

    def addresses(self, pk):
        return []

    def text(self, level, unit, prov_id):
        return None

    def snapshot_info(self, s):
        return None

    def current_snapshot(self, level, unit):
        return None

    def aliases(self, scheme, value):
        return []

    def quote_places(self, k):
        return []


def artefacts(root, patterns=None):
    import glob
    seen = set()
    for pat in patterns or DEFAULT:
        for f in glob.iglob(os.path.join(root, pat), recursive=True):
            if f in seen or any(s in f for s in SKIP) or not os.path.isfile(f):
                continue
            seen.add(f)
            if f.endswith(".py"):
                try:
                    if not _Z3.search(open(f, encoding="utf-8", errors="replace").read(200000)):
                        continue
                except OSError:
                    continue
            yield f, None


def from_inventory(status_jsonl):
    """(path, compile row) for every artefact of the compile check's inventory, one per path."""
    seen = set()
    with open(status_jsonl, encoding="utf-8") as fh:
        for line in fh:
            try:
                r = json.loads(line)
            except ValueError:
                continue
            p = r.get("path")
            if p and p not in seen:
                seen.add(p)
                yield p, r


def scan(root, src, patterns=None, out=None, registries=None, inventory=None):
    from .store import FileIndex, registry_globs
    regs = [FileIndex(registries if registries is not None else registry_globs())]
    counts, places, both, kinds, files, failed, with_rec = {}, {}, 0, {}, 0, 0, 0
    fh = open(out + ".tmp", "w", encoding="utf-8") if out else None
    items = list(from_inventory(inventory) if inventory else artefacts(root, patterns))
    if hasattr(src, "prefetch"):            # one store query for every key, then one index read per unit
        keys, nodes = set(), set()
        for f, _ in items:
            if os.path.isfile(f):
                for r in records_for(f, regs)[0]:
                    for pl in (r.get("places") or []) if isinstance(r, dict) else []:
                        if isinstance(pl, dict) and isinstance(pl.get("provision_key"), str):
                            keys.add(pl["provision_key"])
                            nodes.add((pl.get("level"), pl.get("unit")))
        src.prefetch(sorted(keys))
        if hasattr(src, "prefetch_texts"):
            src.prefetch_texts([(lv, o["unit"], o["prov_id"]) for k in keys for o in src.occurrences(k)
                                for lv in {o["level"]} | {l for l, u in nodes if u == o["unit"] and l in COPIES}])
    try:
        for f, comp in items:
            files += 1
            if not os.path.isfile(f):
                v = dict(ok=False, status="GONE", reasons=["file not present"], records=[])
            else:
                v = check_artefact(f, src, registries=regs, allow_method=True)
            counts[v["status"]] = counts.get(v["status"], 0) + 1
            failed += 0 if v["ok"] else 1
            with_rec += 1 if v["records"] or v["status"] == "METHOD_ONLY" else 0
            for rv in v["records"]:
                for p in (rv.get("resolution") or {}).get("places", []):
                    places[p["status"]] = places.get(p["status"], 0) + 1
            cst = (comp or {}).get("status")
            verified = v["ok"] and v["status"] != "METHOD_ONLY" and cst == "pass"
            both += 1 if verified else 0
            k = (comp or {}).get("kind") or os.path.splitext(f)[1]
            d = kinds.setdefault(k, {"artefacts": 0, "with_record": 0, "resolved": 0, "verified": 0})
            d["artefacts"] += 1
            d["with_record"] += 1 if v["records"] or v["status"] == "METHOD_ONLY" else 0
            d["resolved"] += 1 if v["ok"] else 0
            d["verified"] += 1 if verified else 0
            if fh:
                fh.write(json.dumps({"file": f, "ok": v["ok"], "status": v["status"], "compile": cst,
                                     "verified": verified, "reasons": v["reasons"][:6]}, ensure_ascii=False) + "\n")
    finally:
        if fh:
            fh.close()
            os.replace(out + ".tmp", out)
    return {"root": root, "inventory": inventory, "release": getattr(src, "release", None), "artefacts": files,
            "with_record": with_rec, "resolved_or_method": files - failed, "failed": failed,
            "verified_compiled_and_resolved": both, "by_status": counts, "places": places, "by_kind": kinds}


def _registry_rows(registries=None, shard=None):
    """(source file, record) for every registered record; with shard=(i, n) only every n-th line is parsed."""
    from .store import _parquet_records, registry_globs
    import glob as _g
    k = -1
    mine = (lambda k: k % shard[1] == shard[0]) if shard else (lambda k: True)
    for g in (registries if registries is not None else registry_globs()):
        for f in sorted(_g.glob(g, recursive=True)):
            if f.endswith(".parquet"):
                for r in _parquet_records(f):
                    k += 1
                    if mine(k):
                        yield f, r
                continue
            with open(f, encoding="utf-8") as fh:
                for line in fh:
                    k += 1
                    if not mine(k):
                        continue
                    try:
                        r = json.loads(line)
                    except ValueError:
                        continue
                    if isinstance(r, dict) and r.get("schema") == "glc-prov/1":
                        yield f, r


def confirm(src, registries=None, level=None, unit=None, out=None, records=None, shard=None, defer_refs=False):
    """Resolve every registered glc-prov/1 record (registries.txt), optionally only those with a place at level/unit
    (run before and after a re-index of that unit: a rebuild must never make a place STALE or MISSING silently).
    shard=(i, n) takes every n-th record (parallel runs; merge the summaries). Records that use places_by_reference
    are resolved after the others, through their target's result. Summary: records and places by status, per
    artefact kind and per registry file; `share_resolved` = RESOLVED records / all records."""
    from .gate import check_record
    from .model import reference_of
    if records is not None:
        rows = [("given", r) for k, r in enumerate(records) if not shard or k % shard[1] == shard[0]]
    else:
        rows = list(_registry_rows(registries, shard))
    if level or unit:
        rows = [(f, r) for f, r in rows if any(isinstance(p, dict) and (not level or p.get("level") == level)
                                               and (not unit or p.get("unit") == unit) for p in r.get("places") or [])]
    if hasattr(src, "prefetch"):
        keys = sorted({p["provision_key"] for _, r in rows for p in r.get("places") or []
                       if isinstance(p, dict) and isinstance(p.get("provision_key"), str)})
        src.prefetch(keys)
        if hasattr(src, "prefetch_texts"):
            want = set()
            for _, r in rows:
                for p in r.get("places") or []:
                    if isinstance(p, dict) and isinstance(p.get("provision_key"), str):
                        for o in src.occurrences(p["provision_key"]):
                            want.add((p.get("level"), o["unit"], o["prov_id"]))
            src.prefetch_texts(sorted(want, key=str))
    direct = [(f, r) for f, r in rows if reference_of(r) is None]
    refs = [(f, r) for f, r in rows if reference_of(r) is not None]
    deferred = []
    if defer_refs:            # sharded runs: a reference takes its target's status at the merge (resolve_references)
        deferred = [[(r.get("artefact") or {}).get("id"), reference_of(r), os.path.basename(f),
                     (r.get("artefact") or {}).get("kind")] for f, r in refs]
        refs = []
    memo = {}
    try:
        src._ref_memo = memo
    except AttributeError:
        pass
    by_kind, by_status, places, by_source, done = {}, {}, {}, {}, {}
    fh = open(out + ".tmp", "w", encoding="utf-8") if out else None
    try:
        for f, r in direct + refs:
            v = check_record(r, src)
            aid = (r.get("artefact") or {}).get("id") if isinstance(r, dict) else None
            if reference_of(r) is None and aid is not None:      # what a reference to this id will see
                old = done.get(aid)
                done[aid] = v["status"] if old is None else min((old, v["status"]), key=ORDER.index)
                memo[aid] = (done[aid], ["%s" % done[aid]])
            kind = (r.get("artefact") or {}).get("kind") if isinstance(r, dict) else None
            for d, k in ((by_kind, kind or "?"), (by_source, os.path.basename(f))):
                e = d.setdefault(k, {})
                e[v["status"]] = e.get(v["status"], 0) + 1
            by_status[v["status"]] = by_status.get(v["status"], 0) + 1
            for p in (v.get("resolution") or {}).get("places", []):
                places[p["status"]] = places.get(p["status"], 0) + 1
            if fh:
                fh.write(json.dumps({"artefact": aid, "kind": kind, "source": os.path.basename(f), "ok": v["ok"],
                                     "status": v["status"], "reasons": v["reasons"][:4]}, ensure_ascii=False) + "\n")
    finally:
        if fh:
            fh.close()
            os.replace(out + ".tmp", out)
    n = len(rows) - len(deferred)
    return {"release": getattr(src, "release", None), "records": n, "deferred": deferred, "by_status": by_status, "by_kind": by_kind,
            "by_source": by_source, "places": places, "references": len(refs),
            "share_resolved": round(by_status.get("RESOLVED", 0) / n, 6) if n else None, "level": level, "unit": unit,
            "shard": list(shard) if shard else None}


def resolve_references(status_by_id, deferred, max_depth=8):
    """Statuses of deferred places_by_reference records from the statuses of every record of their targets (worst
    of them); a missing target is MISSING, a cycle or a chain over max_depth is INVALID. -> [(id, ref, status)]."""
    refs = {aid: ref for aid, ref, *_ in deferred}
    out = []
    for aid, ref, *_ in deferred:
        chain, cur, st = [aid], ref, None
        while st is None:
            if cur in chain or len(chain) > max_depth:
                st = "INVALID"
            elif cur in status_by_id:
                st = status_by_id[cur]
            elif cur in refs:
                chain.append(cur)
                cur = refs[cur]
            else:
                st = "MISSING"
        out.append((aid, ref, st))
    return out
