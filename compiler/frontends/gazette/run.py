"""Build the gen1 store of the gazette family (adapted from glc-f-land-act f28640a run.py): one bundle per shard of up to 2,000 files.

  python -m compiler.frontends.gazette.run --scope <gen1> --shards 0-9 --workers 4

Every file of the frozen FILES.tsv.gz gets exactly one route before parsing:
  emit     parsed by adapter.emit;
  profile  its bytes equal the source of a tax-effort tree (inputs/tax_sha.tsv): not parsed here;
  error    the file is missing or the adapter failed (kept in stats with the reason).
stats.jsonl: one line per file: id, unit, route, tree_id, nodes, provisions, stated (source only), stated_legacy (index count),
sha_ok (bytes re-read after emit hash the same and the saved blob hashes to its name), unparsed,
references, errors. A shard is written to sNN.part and renamed when complete; a shard with a
stats.jsonl is skipped (resumable)."""
from __future__ import annotations

import argparse
import gzip
import json
import os
import pathlib
import shutil
import sys
import time
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
from glcv import checks                # noqa: E402
if os.environ.get("GLC_GAZETTE_KEYS", "core") == "core":   # identity core contract (pinned, untracked copy)
    from . import idkeys as keys       # noqa: E402
else:                                  # reference profile glc-s1-ref-v1
    from glcv import keys              # noqa: E402
from glcv.bundle import Bundle         # noqa: E402

from . import adapter                  # noqa: E402
from . import acq                      # noqa: E402

TAX = os.environ.get("GLC_GAZETTE_TAX", "/data/lint/ast-store/glc-f-gazette/inputs/tax_sha.tsv")
# Staged runs (off the lint server): source files are read from STAGE + their corpus path, while every
# recorded path (acquisition, retrieved_from) stays the corpus path on the lint server.
STAGE = os.environ.get("GLC_GAZETTE_STAGE", "")
# blob maps of held git corpora named in the scope ACQ.json (acqbasis.py)
MAPS = os.environ.get("GLC_GAZETTE_MAPS", "/data/lint/ast-store/glc-f-gazette/inputs/blobmaps")


def here(p):
    return STAGE + p if STAGE else p



def build_info():
    """Host, process and pins of this build (GLC_GAZETTE_PINS: a JSON object of branch -> commit)."""
    import platform
    try:
        pins = json.loads(os.environ.get("GLC_GAZETTE_PINS", "{}"))
    except ValueError:
        pins = {"unreadable": os.environ.get("GLC_GAZETTE_PINS")}
    return dict(host=platform.node(), pid=os.getpid(), nice=os.nice(0), staged=bool(STAGE),
                commit=os.environ.get("GLC_GAZETTE_COMMIT") or None, pins=pins,
                started=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))


def finish(b, k=None):
    """Content and subtree keys; k is the key module that emitted the trees (default: the run module)."""
    k = k or keys
    ix = checks.Index(b)
    for n in ix.nodes:
        n["content_key"] = k.content_key(ix.own_words(n))

    def sk(n):
        parts = [(c["kind"], c["ord"], sk(c)) for c in ix.children.get(n["node_key"], [])]
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        if getattr(k, "CORE", False):
            n["subtree_key"] = k.subtree_key(n["content_key"], unread, parts, n["kind"])
        else:
            n["subtree_key"] = k.subtree_key(n["content_key"], unread, parts)
        return n["subtree_key"]
    for t in b.rows("tree"):
        sk(ix.by_key[t["root_key"]])
    return b


REPLAY = ("C01_replay_source", "C03_replay")


def verify_one(one, run):
    """Per-tree verdicts on the file's own bundle: byte replay (text from source bytes, tree from its
    nodes) and the validator (every other check). Keys are finished here, so the shard needs no pass.
    Every text of this family is method as_received, so both replay checks apply to every tree: a
    replay check that is missing or has a zero denominator is "missing", never a pass; red prevails."""
    b = Bundle(manifest={"key_spec": keys.REF_SPEC, "releasable": False, "run": run},
               tables={k: v for k, v in one.items() if not k.startswith("_")}, blobs=one.get("_blobs", {}))
    finish(b)
    res, _ = checks.run_all(b)
    return verdicts(res, len(b.rows("text")), len(b.rows("tree")))


def verdicts(res, n_text, n_tree):
    by, dup = {}, []
    for r in res:                                 # a check reported twice: any red wins, and it is a failure
        c = r["check"]
        if c in by:
            dup.append(c)
            if not r["ok"] or not by[c]["ok"]:
                by[c] = r if not r["ok"] else by[c]
        else:
            by[c] = r
    need = {"C01_replay_source": n_text, "C03_replay": n_tree}
    den = {c: [by[c]["num"], by[c]["den"]] if c in by else None for c in REPLAY}
    rp = [c for c in REPLAY if c in by and (not by[c]["ok"] or c in dup)]
    short = [c for c in REPLAY if c not in by or by[c]["den"] < max(1, need[c])]
    vf = sorted({c for c, r in by.items() if c not in REPLAY and (not r["ok"] or c in dup)})
    replay = "fail" if rp else ("missing" if short else "pass")
    return dict(replay=replay, validator="fail" if vf else ("pass" if res else "missing"),
                replay_den=den, failed_checks=rp + vf, missing_checks=short)


def merge(out, one):
    """Add one file's rows to the shard; a source or text already held (same hash) is not repeated."""
    seen = out.setdefault("_seen", {"source": set(), "text": set()})
    blobs = out.setdefault("_blobs", {})
    for t, rows in one.items():
        if t.startswith("_"):
            continue
        for r in rows:
            k = {"source": "source_sha256", "text": "text_sha256"}.get(t)
            if k:
                if r[k] in seen[t]:
                    continue
                seen[t].add(r[k])
            out.setdefault(t, []).append(r)
    blobs.update(one.get("_blobs", {}))


def tax_profiles(path=TAX):
    if not os.path.exists(path):
        return {}
    out = {}
    for l in pathlib.Path(path).read_text().splitlines(True):
        p = l.rstrip("\n").split("\t")
        out[p[0]] = p[2]
    # No correspondence can be inferred from the digest of absent bytes.
    out.pop(adapter.sha(b""), None)
    return out


def index_row(unit, act, work, stated, st):
    row = dict(act=unit + "/" + act, instrument_id=work, provisions=stated if isinstance(stated, int) else None)
    if st is None:
        row["explanation"] = "file not parsed here (route %s)" % "profile"
        return row
    prov, pre = st["provisions"], st.get("preamble", 0)
    ann = st.get("annexes", 0)
    if st.get('locator_only') and stated == 1 and prov == 0:
        row['explanation'] = ('The single indexed body is a facsimile locator, held as an editorial note; '
                              'no operative text is transcribed in this file.')
    elif isinstance(stated, int) and prov < stated and prov + pre >= stated:
        row["explanation"] = ("index counts %d units: %d provisions and %d preamble, which the tree holds "
                              "as a preamble node, not as a provision" % (stated, prov, pre))
    elif isinstance(stated, int) and prov < stated and prov + pre + ann >= stated:
        row["explanation"] = ("index counts %d units: %d provisions, %d preamble and %d annexes, which the tree "
                              "holds as preamble and annex nodes, not as provisions" % (stated, prov, pre, ann))
    return row


def match_notes(index, candidates):
    """Explain only an exact held pre + article sequence. Missing staged data stays red."""
    if not candidates:
        return
    from pathlib import Path
    import pyarrow.parquet as pq

    path = Path(index) / "provisions.parquet"
    for parent in reversed(path.parents):
        if parent.is_symlink() or (parent / "SEALED.md").exists():
            return
    if path.is_symlink() or not path.is_file():
        return
    held = {act: [] for act in candidates}
    table = pq.read_table(path, columns=["act_id", "file", "path", "line_start", "line_end"],
                          filters=[("act_id", "in", list(candidates))], use_threads=False)
    for x in table.to_pylist():
        held[x["act_id"]].append((x["file"], x["path"], x["line_start"], x["line_end"]))
    for act, (row, cp, one) in candidates.items():
        spans = []
        for n in one["node"]:
            if n["kind"] in ("instrument", "heading"):
                continue
            if n["kind"] == "note" and n.get("ext", {}).get("role") == "publisher_key_list" and not spans:
                label = ["pre"]
            elif n["kind"] == "provision" and spans:
                label = n["ext"]["path"]
            else:
                break
            (digest, start, end, _), = n["segments"]
            data = one["_blobs"][digest]
            spans.append((cp, label, 1 + data.count(b"\n", 0, start), 1 + data.count(b"\n", 0, end)))
        else:
            if len(spans) == row["provisions"] and len(spans) > 1 and spans == held[act]:
                row["explanation"] = ("Held pre lines %d-%d match publisher_key_list note; all %d "
                                      "provisions match held file, path and line spans in order."
                                      % (spans[0][2], spans[0][3], len(spans) - 1))


def expand(root, cp, act):
    """Index path -> list of (act, corpus path). A directory path is held as one tree per .md file in it."""
    fp = here(os.path.join(root, cp))
    if os.path.isdir(fp):
        names = sorted(n for n in os.listdir(fp) if n.endswith(".md"))
        return [(act + "/" + n[:-3], os.path.join(cp, n)) for n in names]
    return [(act, cp)]


def units_meta(scope):
    doc = json.loads(pathlib.Path(scope, "UNITS.json").read_text())
    out = {e["unit"]: e for e in doc["units"]}
    for e in out.values():          # the line reading the unit's index was built with (index META.json)
        if "line_shim" not in e:
            try:                    # scopes written before the field existed: read the index (lint server)
                e["line_shim"] = json.loads(pathlib.Path(e["index"], "META.json").read_text()).get("line_shim")
            except (OSError, ValueError, KeyError, TypeError):
                e["line_shim"] = None
    return out


def rows_of(scope, shard):
    with gzip.open(os.path.join(scope, "FILES.tsv.gz"), "rt") as f:
        for l in f:
            p = l.rstrip("\n").split("\t")
            if int(p[0]) == shard:
                yield p[1], p[2], p[3], (int(p[4]) if p[4] else None), p[5]
            elif int(p[0]) > shard:
                break


def build_shard(scope, shard, run):
    dest = os.path.join(scope, "s%02d" % shard)
    if os.path.exists(os.path.join(dest, "stats.jsonl")):
        return shard, "skipped"
    meta, tax = units_meta(scope), tax_profiles()
    out, stats, t_all = {}, [], time.time()
    todo = []
    for unit, act0, cp0, stated0, url in rows_of(scope, shard):
        e = meta[unit]
        if not os.path.exists(here(os.path.join(e["root"], cp0))):
            s = dict(id=unit + "/" + act0, unit=unit, stated=stated0, route="gap",
                     errors=["coverage gap: the index lists %s, which is not in the corpus" % cp0])
            stats.append(s)
            out.setdefault("index_act", []).append(dict(
                act=s["id"], instrument_id="w:%s/%s" % (unit, act0), provisions=stated0,
                explanation="coverage gap: the index lists a file that the corpus does not hold"))
            continue
        parts = expand(e["root"], cp0, act0)
        whole = len(parts) == 1 and parts[0][1] == cp0
        if not parts:
            s = dict(id=unit + "/" + act0, unit=unit, stated=stated0, route="error",
                     errors=["index path %s is a directory with no .md file" % cp0])
            stats.append(s)
            out.setdefault("index_act", []).append(dict(act=s["id"], instrument_id="w:%s/%s" % (unit, act0),
                                                        provisions=stated0))
            continue
        if not whole:
            out.setdefault("index_act", []).append(dict(
                act=unit + "/" + act0, instrument_id="w:%s/%s" % (unit, act0), provisions=stated0,
                explanation="index path is a directory of %d files; each is held as its own instrument tree"
                            % len(parts)))
        for act, cp in parts:
            todo.append((unit, act0, act, cp, stated0 if whole else None, url))
    acqs, blobs = acq.load(scope), {}
    for u in {t[0] for t in todo}:
        ua = acqs.get(u) or {}
        if ua.get("verify") == "blob":
            blobs[u] = acq.blob_rows(os.path.join(MAPS, ua["blob_map"]), ua.get("prefix", ""),
                                     {t[3] for t in todo if t[0] == u})
    notes = {}
    for unit, act0, act, cp, stated, url in todo:
        e = meta[unit]
        fp = os.path.join(e["root"], cp)
        work = "w:%s/%s" % (unit, act)
        s = dict(id=unit + "/" + act, unit=unit, stated=stated, eligible_id=unit + "/" + act0, path=fp)
        try:
            with open(here(fp), "rb") as f:
                data = f.read()
        except OSError as x:
            s.update(route="error", errors=["unreadable: " + str(x)[:160]])
            stats.append(s)
            out.setdefault("index_act", []).append(dict(act=s["id"], instrument_id=work, provisions=stated))
            continue
        h = adapter.sha(data)
        if h in tax:
            s.update(route="profile", upstream_file=tax[h], skipped="tax profile (P7)")
            stats.append(s)
            out.setdefault("index_act", []).append(index_row(unit, act, work, stated, None))
            continue
        rec = dict(unit=unit, act=act, path=cp, work=work, expression="current", holding=unit,
                   retrieved_from="file:" + fp, licence=e.get("licence"), official_url=url or None,
                   print_derived=e.get("print_derived"), line_shim=e.get("line_shim"))
        ua = acqs.get(unit) or ({"commit": e["corpus_commit"], "verify": "meta"} if e.get("corpus_commit") else {})
        rec.update(acq.basis(ua, blobs.get(unit, {}).get(cp), data))
        s["acq"] = next((k for k in ("commit", "release", "retrieved_at") if rec.get(k)), "gap")
        t0 = time.time()
        one = {}
        try:
            tid, st = adapter.emit(one, rec, data, keys, run)
            tv = verify_one(one, run)
        except (Exception, RecursionError) as x:   # noqa: BLE001 - every failure is kept in stats
            s.update(route="error", errors=[repr(x)[:200]])
            stats.append(s)
            out.setdefault("index_act", []).append(dict(act=s["id"], instrument_id=work, provisions=stated))
            continue
        with open(here(fp), "rb") as f:
            again = adapter.sha(f.read())
        merge(out, one)
        s.update(route="emit", tree_id=tid, sha_ok=(again == h), source_sha256=h, printed=st.get("printed"),
                 transitional=st.get("transitional"), ms=int(1000 * (time.time() - t0)), errors=[],
                 **tv, **{k: st[k] for k in ("nodes", "provisions", "unparsed", "references", "whole_text", "abstained",
                                             "divisions", "annexes", "preamble", "repealed_marker",
                                             "front_matter")})
        stats.append(s)
        row = index_row(unit, act, work, stated, st)
        out.setdefault("index_act", []).append(row)
        if (unit == "2:fr-jo-r1" and stated == st["provisions"] + 1 and "explanation" not in row
                and not st["whole_text"]):
            notes[act] = (row, cp, one)
    if notes:
        match_notes(here(meta["2:fr-jo-r1"]["index"]), notes)
    blobs = out.pop("_blobs", {})
    out.pop("_seen", None)
    releasable = all(meta[u].get("licence") for u in {s["unit"] for s in stats})
    b = Bundle(manifest={"key_spec": keys.REF_SPEC, "releasable": False, "run": run, "parser": adapter.PARSER,
                         "implementation": adapter.IMPL, "shard": shard, "licences_recorded": releasable,
                         "inventory": [s["source_sha256"] for s in out.get("source", [])],
                         "build": build_info(), "commit": os.environ.get("GLC_GAZETTE_COMMIT") or None},
               tables=out, blobs=blobs)
    res, _ = checks.run_all(b)                    # shard-level validator (cross-tree uniqueness included)
    b.manifest["validator_shard"] = [dict(check=r["check"], ok=r["ok"], num=r["num"], den=r["den"],
                                          examples=[str(e)[:160] for e in r["examples"][:3]]) for r in res]
    em = [x for x in stats if x.get("route") == "emit"]
    b.manifest["verdicts"] = {
        "files": len(stats), "routes": {k: sum(1 for x in stats if x.get("route") == k)
                                        for k in ("emit", "profile", "gap", "error")},
        "validator_tree": {v: sum(1 for x in em if x.get("validator") == v) for v in ("pass", "fail", "missing")},
        "replay_tree": {v: sum(1 for x in em if x.get("replay") == v) for v in ("pass", "fail", "missing")},
        "sha_ok": {str(v).lower(): sum(1 for x in em if x.get("sha_ok") is v) for v in (True, False)},
        "validator_shard_ok": all(r["ok"] for r in res)}
    part = dest + ".part"
    if os.path.exists(part):
        shutil.rmtree(part)
    b.save(part)
    for name in os.listdir(os.path.join(part, "blobs")):
        p = os.path.join(part, "blobs", name)
        if os.path.isfile(p) and len(name) == 64:
            ok = adapter.sha(pathlib.Path(p).read_bytes()) == name
            if not ok:
                for s in stats:
                    s["sha_ok"] = False if s.get("sha_ok") else s.get("sha_ok")
    counted = {str(v).lower(): sum(1 for x in em if x.get("sha_ok") is v) for v in (True, False)}
    if counted != b.manifest["verdicts"]["sha_ok"]:       # a saved blob failed: the manifest says so too
        b.manifest["verdicts"]["sha_ok"] = counted
        with open(os.path.join(part, "manifest.json"), "w") as f:
            json.dump(b.manifest, f, sort_keys=True, indent=1)
    from .b1 import stated_of
    with open(os.path.join(part, "stats.jsonl"), "w") as f:
        for s in stats:
            s["stated_legacy"] = s.get("stated")
            s["stated"] = stated_of(s)
            s["stated_basis"] = "source" if s["stated"] is not None else "legacy_index_incl_preamble_annex"
            f.write(json.dumps(s, sort_keys=True, ensure_ascii=False) + "\n")
    os.replace(part, dest)
    return shard, "%d files %.0fs" % (len(stats), time.time() - t_all)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scope", required=True)
    ap.add_argument("--shards", required=True, help="a-b inclusive")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--run", default="gazette-gen1")
    a = ap.parse_args()
    lo, hi = (int(x) for x in a.shards.split("-"))
    with ProcessPoolExecutor(max_workers=a.workers) as ex:
        for sh, msg in ex.map(build_shard, [a.scope] * (hi - lo + 1), range(lo, hi + 1), [a.run] * (hi - lo + 1)):
            print("s%02d" % sh, msg, flush=True)


if __name__ == "__main__":
    main()
