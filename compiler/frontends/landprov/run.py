"""Build the gen1 store of the landing-per-provision family (F2A): one bundle per shard of up to 2,000
source files, whole acts only.

  python -m compiler.frontends.landprov.run plan  --scope <gen1> --units <UNITS.json>
  python -m compiler.frontends.landprov.run build --scope <gen1> --shards 0-9 --workers 1

plan writes <scope>/FILES.tsv.gz (shard, unit, act_id, corpus_path, stated, official_url, files, title,
stated_pre = index rows whose path starts with pre, sig or toc, rows from a file read as an annex, toc or
preamble (adapter.file_role, e.g. appendix-a.md), or an unlabelled span:000 ahead of labelled spans: held
outside provision nodes; the build adds the rows of files that hold one structural heading line and
nothing else, heading_files, and split EU recital fragments ending in the adopting formula, recital_files, which are known only from content) from the
index acts.parquet and levels.parquet of each unit and one listing of each act folder.
Every act gets one route: emit (adapter.build_act), profile (a file's bytes equal the source of a
tax-effort tree: not parsed here), gap (folder missing) or error (kept with the reason).
stats.jsonl: one line per act: id, unit, route, tree_id, nodes, provisions, stated (source), stated_basis,
stated_legacy (index count including non-provision rows), stated_pre, sha_ok (every file
re-read after the build hashes the same), unparsed, references, ms, replay, validator, failed_checks,
errors. A shard is written to sNN.part and renamed when complete; a shard with stats.jsonl is skipped."""
from __future__ import annotations

import argparse
import gzip
import json
import os
import re
import shutil
import socket
import sys
import time
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
from glcv import keys, checks          # noqa: E402
from glcv.bundle import Bundle         # noqa: E402

from . import adapter                  # noqa: E402
from . import mint                     # noqa: E402
from . import reconcile                # noqa: E402
from . import units                    # noqa: E402

TAX = os.environ.get("GLC_LANDPROV_TAX", "/data/lint/ast-store/glc-f-land-act/inputs/tax_sha.tsv")
# a staged read-only copy of the sources (off-server parse): <STAGE>/<absolute root without its leading slash>/...
STAGE = os.environ.get("GLC_LANDPROV_STAGE")


def stated_by_source(unit, blobs):
    """Unambiguous whole-instrument statements only. No index or parser counts.

    An enacting article followed by articles of the adopted text is scoped
    to one part only. Keep such checks separate from whole-tree totals.
    """
    if unit not in ('2:eu', 'l:cr', '2:cr-gaceta', 'l:tr'):
        return None
    lines = [l.strip('#* \t\ufeff') for buf in blobs for l in buf.decode('utf-8').splitlines() if l.strip()]
    if unit == 'l:tr':
        if any(re.match(r'Madde 1\b', l) for l in lines):
            counts = {m[1] for l in lines if (m := re.match(
                r'\d{4} Mali Yılı Bütçe Denge Kararnamesi (\d{1,5}) \(\w+\) madde üzerinden\b', l))}
            if len(counts) == 1:
                return int(counts.pop())
    elif unit == '2:eu':
        if lines.count('Sole article') == 1 and not any(re.match(r'Article \d', l) for l in lines):
            return 1
    else:
        if sum(bool(re.match(r'(?:Artículo único|Único)\.[—-]', l)) for l in lines) == 1:
            if not any(re.match(r'Artículo \d', l) for l in lines):
                return 1
            if any(l.startswith('Único.- Se reformen los artículos') for l in lines):
                if any(l.startswith('"Artículo ') for l in lines):
                    return 1
        if 'TABLA DE CONTENIDO' in lines:
            entries = []
            for l in lines[lines.index('TABLA DE CONTENIDO')+1:]:
                m = re.match(r'Artículo (\d{1,5})(?=\.|\s)', l)
                if not m:
                    continue
                if '....' not in l:
                    if m[1] == '1' and len(entries) >= 2:
                        return len(entries)
                    break
                if int(m[1]) != len(entries)+1:
                    break
                entries.append(m[1])
    return None


def staged(p):
    """An absolute input path, under STAGE when the sources are staged (sources, index, manifest)."""
    return os.path.join(STAGE, p.lstrip("/")) if STAGE and p else p
SHARD_FILES = 2000
# index rows held outside provision nodes: the preamble (preamble node), the signature block (signature
# node) and a contents list inside a preamble file (part of the preamble node)
NONBODY = ("pre", "sig", "toc")
HELD_OUT = ("annex", "toc", "preamble")  # rows from a file the adapter holds as annex/preamble nodes
HEAD_SPAN = "span:000"   # an act read by spans: the unlabelled first span is its head (title, adoption note)
REPLAY = ("C01_replay_source", "C03_replay")


def _key_spec():
    from .ident import KEY_SPEC
    return KEY_SPEC


def not_read(n):
    """A node whose words the adapter did not read (unread, span only, formula, figure, unparsed)."""
    return n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")


def finish(b):
    """content_key and subtree_key of every node, from the pinned identity core (compiler.ids)."""
    from .ident import keys as core
    ix = checks.Index(b)
    for n in ix.nodes:
        n["content_key"] = core.content_key(ix.own_words(n))

    def sk(n):
        kids = sorted(ix.children.get(n["node_key"], []), key=lambda c: c["ord"])
        parts = [(c["kind"], sk(c)) for c in kids]
        n["subtree_key"] = core.subtree_key(n["content_key"], n["kind"], parts, not_read=not_read(n))
        return n["subtree_key"]
    for t in b.rows("tree"):
        sk(ix.by_key[t["root_key"]])
    return b


def verdicts(res):
    """Per-tree verdicts from check results.  A check name seen twice is refused (never overwritten);
    replay is pass only when every replay check ran, is green and has a non-zero denominator (a missing
    or all-zero replay is "unknown", never pass); any red check makes its verdict fail (red prevails).
    The applicable denominators of every check are returned for the stats line."""
    seen = {}
    for r in res:
        if r["check"] in seen:
            raise RuntimeError("duplicate verdict key %s" % r["check"])
        seen[r["check"]] = r
    rp = [c for c in REPLAY if c in seen and not seen[c]["ok"]]
    vf = [c for c, r in seen.items() if c not in REPLAY and not r["ok"]]
    if rp:
        replay = "fail"
    elif all(c in seen and seen[c]["den"] > 0 for c in REPLAY):
        replay = "pass"
    else:
        replay = "unknown"
    applicable = [c for c, r in seen.items() if c not in REPLAY and r["den"] > 0]
    validator = "fail" if vf else ("pass" if applicable else "unknown")
    den = {c: [r["num"], r["den"]] for c, r in sorted(seen.items()) if r["den"] > 0}
    return dict(replay=replay, validator=validator, failed_checks=rp + vf,
                missing_replay=[c for c in REPLAY if c not in seen], denominators=den)


def verify_one(one, run):
    """Per-tree verdicts on the act bundle alone: byte replay and the validator (every other check)."""
    b = Bundle(manifest={"key_spec": _key_spec(), "releasable": False, "run": run},
               tables={k: v for k, v in one.items() if not k.startswith("_")}, blobs=one.get("_blobs", {}))
    finish(b)
    res, _ = checks.run_all(b)
    if not any(r["check"] in REPLAY for r in res):
        raise RuntimeError("replay checks missing from the validator")
    return verdicts(res)


def merge(out, one):
    """Add one act's rows to the shard; a source or text already held (same hash) is not repeated."""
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
    out = {}
    empty = adapter.sha(b"")
    if os.path.exists(path):
        for l in open(path):
            p = l.rstrip("\n").split("\t")
            if p[0] != empty:
                out[p[0]] = p[2]
    return out


def read_folder(fp):
    """All regular files of one act folder -> {name: bytes} (one listing, no recursion)."""
    files = {}
    with os.scandir(fp) as it:
        for e in it:
            if e.is_file(follow_symlinks=False):
                with open(e.path, "rb") as f:
                    files[e.name] = f.read()
    return files


def plan(scope, units_path, append=False):
    """FILES.tsv.gz from the index of each unit: acts in index order, shards of up to SHARD_FILES files
    (files per act counted from the index provisions table; an act is never cut across shards).
    append=True keeps the existing FILES.tsv.gz rows byte for byte and plans only units it does not yet
    list, in new shards after its last one (shards already built are never re-planned)."""
    import pyarrow.parquet as pq
    doc = json.load(open(units_path))
    rows, shard, n = [], 0, 0
    old, done = b"", set()
    fp = os.path.join(scope, "FILES.tsv.gz")
    if append and os.path.exists(fp):
        with gzip.open(fp, "rb") as f:
            old = f.read()
        last = -1
        for l in old.decode("utf-8").splitlines():
            p = l.split("\t")
            last, _ = max(last, int(p[0])), done.add(p[1])
        shard = last + 1
        prev = {e["unit"] for e in json.load(open(os.path.join(scope, "UNITS.json")))["units"]}
        if not done <= {e["unit"] for e in doc["units"]} or not prev <= {e["unit"] for e in doc["units"]}:
            raise ValueError("append: the new UNITS.json must keep every unit already planned")
    for u in doc["units"]:
        if u["unit"] in done:
            continue
        ix = u["index"]
        acts = pq.read_table(os.path.join(ix, "acts.parquet"),
                             columns=["act_id", "corpus_path", "official_url", "title"]).to_pylist()
        lv = {r["act_id"]: r["provisions"] for r in
              pq.read_table(os.path.join(ix, "levels.parquet"), columns=["act_id", "provisions"]).to_pylist()}
        held = _held_rows(ix, staged_path=False)
        if held is None:
            raise FileNotFoundError(os.path.join(ix, "provisions.parquet"))
        nf, npre = held
        for a in acts:
            k = max(1, len(nf.get(a["act_id"], ())))
            if n and n + k > SHARD_FILES:
                shard, n = shard + 1, 0
            n += k
            st = lv.get(a["act_id"])
            rows.append("\t".join(str(x) for x in (shard, u["unit"], a["act_id"], a["corpus_path"],
                                                    "" if st is None else int(st), a["official_url"] or "",
                                                    k, (a["title"] or "").replace("\t", " ").replace("\n", " "),
                                                    npre.get(a["act_id"], 0))))
        shard, n = shard + 1, 0                  # a unit never shares a shard with the next one
    tmp = os.path.join(scope, "FILES.tsv.gz.tmp")
    with gzip.GzipFile(tmp, "wb", mtime=0) as f:
        f.write(old + "".join(r + "\n" for r in rows).encode("utf-8"))
    os.replace(tmp, os.path.join(scope, "FILES.tsv.gz"))
    shutil.copyfile(units_path, os.path.join(scope, "UNITS.json.tmp"))
    os.replace(os.path.join(scope, "UNITS.json.tmp"), os.path.join(scope, "UNITS.json"))
    return len(rows), shard


_HELD = {}


def _held_rows(ix, staged_path=True):
    """({act_id: files}, {act_id: index rows held outside provision nodes}) of one unit's index: rows
    whose path is pre, sig or toc, rows of a file the adapter holds as annex, toc or preamble (by its
    file role in THIS commit), and an unlabelled head span before labelled spans. The build recomputes
    it, so a file role changed after the plan is counted with the current role (one unit cached)."""
    key = (ix, staged_path)
    if key not in _HELD:
        _HELD.clear()
        import pyarrow.parquet as pq
        pp = staged(os.path.join(ix, "provisions.parquet")) if staged_path else os.path.join(ix, "provisions.parquet")
        if not os.path.exists(pp):
            return None                       # no index table to count from: the plan's column stands
        cols = [c for c in ("act_id", "file", "path", "label_raw") if c in pq.read_schema(pp).names]
        pf = pq.read_table(pp, columns=cols).to_pylist()
        nf, npre, head, lab_span = {}, {}, {}, set()
        for r in pf:          # npre: index rows that are the preamble (path ['pre']), held as preamble nodes
            nf.setdefault(r["act_id"], set()).add(r["file"])
            p0 = (list(r["path"] or []) or [""])[0]
            if p0 in NONBODY or adapter.file_role(os.path.basename(r["file"] or "")) in HELD_OUT:
                npre[r["act_id"]] = npre.get(r["act_id"], 0) + 1
            elif p0 == HEAD_SPAN and r.get("label_raw") is None:
                head[r["act_id"]] = head.get(r["act_id"], 0) + 1
            elif p0.startswith("span:") and r.get("label_raw") is not None:
                lab_span.add(r["act_id"])
        for k, v in head.items():  # an unlabelled first span before labelled spans: the head (title, note)
            if k in lab_span:
                npre[k] = npre.get(k, 0) + v
        _HELD[key] = (nf, npre)
    return _HELD[key]


def units_meta(scope):
    return {e["unit"]: e for e in json.load(open(os.path.join(scope, "UNITS.json")))["units"]}


def rows_of(scope, shard):
    with gzip.open(os.path.join(scope, "FILES.tsv.gz"), "rt") as f:
        for l in f:
            p = l.rstrip("\n").split("\t")
            s = int(p[0])
            if s == shard:
                yield dict(unit=p[1], act_id=p[2], corpus_path=p[3], stated=int(p[4]) if p[4] else None,
                           official_url=p[5] or None, files=int(p[6]), title=p[7] or None,
                           stated_pre=int(p[8]) if len(p) > 8 and p[8] else 0)
            elif s > shard:
                break


def unit_rec(e):
    """The provenance a source row needs, from the frozen unit manifest (never from the act folder)."""
    up = e.get("upstream_repo_head") or {}
    return dict(unit=e["unit"], holding=e["unit"], licence=e.get("licence"),
                retrieved_from=e.get("retrieved_from"), commit=e.get("corpus_commit") or up.get("commit"),
                release=None if (e.get("corpus_commit") or up.get("commit")) else e.get("release"),
                observed_on=e.get("observed_on") or up.get("committed"), retrieved_at=e.get("retrieved_at"),
                file_times=_file_times(e))


_FT = {}


def _file_times(e):
    """{path: retrieval time} of the unit's manifest rows (UNITS.json file_times), read once per process;
    the manifest must still have the hash recorded in UNITS.json, else the build stops (frozen inputs)."""
    ft = e.get("file_times")
    if not ft:
        return None
    if e["unit"] not in _FT:
        times, h, _ = units.file_times(staged(os.path.dirname(ft["manifest"])))
        if h != ft["sha256"]:
            raise RuntimeError("manifest changed since UNITS.json: %s" % ft["manifest"])
        _FT[e["unit"]] = times
    return _FT[e["unit"]]


STAT_KEYS = ("c08_classes", "c08_explained", "c08_missing_files", "nodes", "provisions", "unparsed", "references", "files", "duplicate_files", "splits",
             "whole", "preamble", "annex", "toc", "repealed", "provisions_main", "articles_main", "supplementary",
             "heading_files", "recital_files")


def _explain_whole(one, row, files, rows):
    """C08 for a whole-text act whose index rows outnumber the tree's provisions: an explanation only when
    reconcile.classify puts every body row in a class that is not a provision of this act and the tree holds
    the file's text whole (see reconcile.py); otherwise the row stays strict."""
    st, ia = one.get("_stats") or {}, (one.get("index_act") or [None])[0]
    if not rows or not ia or not st.get("whole") or not isinstance(ia.get("provisions"), int):
        return
    texts, _ = adapter.reading_order(files)          # metadata files (index.txt, ...) are not text
    if st.get("provisions", 0) >= ia["provisions"] or len(texts) != 1:
        return
    data = files[texts[0]]
    A = adapter.as_text(data)
    th = adapter.sha(A)
    rec = reconcile.reconcile(ia["act"], row.get("stated"), row.get("stated_pre"), st.get("provisions", 0),
                              rows, A.decode("utf-8"), reconcile.uncovered(one.get("node") or [], th, A) == 0)
    st["c08_classes"] = rec["classes"]
    if rec["explained"]:
        ia["explanation"] = rec["explanation"]
        st["c08_explained"] = True


EMPTY_FOLDER = "coverage gap: the corpus folder holds no files"
_IXF = {}


def _index_files(ix):
    """{act_id: {file name: index rows}} of one unit's provisions table (one unit cached per process)."""
    if ix not in _IXF:
        _IXF.clear()
        import pyarrow.parquet as pq
        d = {}
        for r in pq.read_table(staged(os.path.join(ix, "provisions.parquet")), columns=["act_id", "file", "path"]).to_pylist():
            if (list(r["path"] or []) or [""])[0] in NONBODY:
                continue          # preamble, signature and contents rows are not body provisions
            f = d.setdefault(r["act_id"], {})
            nm = os.path.basename(r["file"] or "")
            f[nm] = f.get(nm, 0) + 1
        _IXF[ix] = d
    return _IXF[ix]


def _explain_missing(one, row, files, ix):
    """C08 for a folder act whose index rows name files the corpus folder no longer holds: an explanation
    (coverage gap) only when the rows in those files account for the whole shortfall; otherwise strict."""
    st, ia = one.get("_stats") or {}, (one.get("index_act") or [None])[0]
    if not ia or not isinstance(ia.get("provisions"), int) or ia.get("explanation") or not one.get("tree"):
        return
    have = st.get("provisions", 0)
    if have >= ia["provisions"]:
        return
    per = _index_files(ix).get(row["act_id"]) or {}
    gone = sorted(n for n in per if n and n not in files)
    lost = sum(per[n] for n in gone)
    if gone and have + lost >= ia["provisions"]:
        ia["explanation"] = ("coverage gap: the index lists %d provision rows in %d files the corpus folder "
                             "does not hold (%s)" % (lost, len(gone), ", ".join(gone[:5])
                                                     + (", ..." if len(gone) > 5 else "")))
        st["c08_missing_files"] = len(gone)


def build_shard(scope, shard, run, pins=None):
    dest = os.path.join(scope, "s%02d" % shard)
    if os.path.exists(os.path.join(dest, "stats.jsonl")):
        return shard, "skipped"
    meta, tax = units_meta(scope), tax_profiles()
    whole_rows = reconcile.load(os.path.join(scope, "inputs", "whole_index_rows.jsonl.gz"))
    works = mint.load_works(scope) if os.path.exists(mint.works_path(scope)) else {}
    out, stats, t_all = {}, [], time.time()
    # member map rows of every built act (emitted and held), and the held acts' own rows (a side bundle
    # beside the shard, never merged into its tables), so each member can be replayed directly
    mmap, held_out = [], {}
    for row in rows_of(scope, shard):
        e = meta[row["unit"]]
        uid = row["unit"] + "/" + row["act_id"]
        work = "leg:%s/%s" % (row["unit"], row["act_id"])
        # held-out index rows counted with the file roles of this commit (the plan's column can be older)
        held = _held_rows(e["index"]) if e.get("index") else None
        if held is not None:
            row = dict(row, stated_pre=held[1].get(row["act_id"], 0))
        s = dict(id=uid, unit=row["unit"], stated=None, stated_legacy=row["stated"],
                 stated_basis="legacy_index_incl_preamble_annex", stated_pre=row.get("stated_pre", 0))
        fp = staged(os.path.join(e["root"], row["corpus_path"]))
        single = os.path.isfile(fp)   # an act held as one file: read as the whole text of the act
        if single:
            row = dict(row, single_file=True)
        if not single and not os.path.isdir(fp):
            s.update(route="gap", reason="gap_folder_missing",
                     errors=["coverage gap: the index lists %s, which the corpus does not hold"
                                          % row["corpus_path"]])
            stats.append(s)
            out.setdefault("index_act", []).append(dict(act=uid, instrument_id=work, provisions=row["stated"],
                                                        explanation="coverage gap: folder not in the corpus"))
            continue
        t0 = time.time()
        try:
            files = {os.path.basename(fp): open(fp, "rb").read()} if single else read_folder(fp)
            if not files:
                s.update(route="gap", reason="gap_folder_empty",
                         errors=["coverage gap: the corpus folder %s holds no files"
                                              % row["corpus_path"]])
                stats.append(s)
                out.setdefault("index_act", []).append(dict(act=uid, instrument_id=work, provisions=row["stated"],
                                                            explanation=EMPTY_FOLDER))
                continue
            hs = {n: adapter.sha(b) for n, b in files.items()}
            hit = sorted(n for n, h in hs.items() if h in tax)
            if hit:
                s.update(route="profile", reason="held_tax_profile", upstream_file=tax[hs[hit[0]]],
                         skipped="tax profile (P7)")
                stats.append(s)
                out.setdefault("index_act", []).append(dict(act=uid, instrument_id=work, provisions=row["stated"],
                                                            explanation="held as a tax-effort profile"))
                continue
            one = adapter.build_act(unit_rec(e), row, files, keys, run, works.get((row["unit"], row["act_id"])))
            count = stated_by_source(row["unit"], (one["_blobs"][m["text_sha256"]]
                                                  for m in one.get("_member_map", []) if m["read"]))
            if count is not None:
                s.update(stated=count, stated_basis="source")
            _explain_whole(one, row, files, whole_rows.get((row["unit"], row["act_id"])))
            if not single:
                _explain_missing(one, row, files, e["index"])
            st = one.get("_stats", {})
            tv = verify_one(one, run) if one.get("tree") else dict(replay="n/a", validator="n/a",
                                                                   failed_checks=[])
        except (Exception, RecursionError) as x:   # noqa: BLE001 - every failure is kept in stats
            s.update(route="error", reason="error_" + type(x).__name__, errors=[repr(x)[:200]])
            stats.append(s)
            out.setdefault("index_act", []).append(dict(act=uid, instrument_id=work, provisions=row["stated"]))
            continue
        for m in one.get("_member_map") or []:
            mmap.append(dict(m, id=uid, route="held" if one.get("_held") else "emit"))
        if one.get("_held"):
            merge(held_out, one)
            s.update(route="held", reason=held_reason(one["_held"]), held=one["_held"], errors=[])
            stats.append(s)
            out.setdefault("index_act", []).append(dict(act=uid, instrument_id=work, provisions=row["stated"],
                                                        explanation="held: " + one["_held"]["reason"]))
            continue
        again = {n: adapter.sha(open(fp if single else os.path.join(fp, n), "rb").read()) for n in files}
        merge(out, one)
        s.update(route="emit" if one.get("tree") else "empty", tree_id=st.get("tree_id"), sha_ok=(again == hs),
                 ms=int(1000 * (time.time() - t0)), errors=[], **tv, **{k: st.get(k, 0) for k in STAT_KEYS})
        # index rows of heading-only files and recital fragments are known only from the files' content, so they are added to
        # stated_pre here and not in the plan
        s["stated_pre"] = (s.get("stated_pre") or 0) + st.get("heading_files", 0) + st.get("recital_files", 0)
        s["reason"] = emit_reason(s)
        stats.append(s)
    blobs = out.pop("_blobs", {})
    out.pop("_seen", None)
    units = sorted({x["unit"] for x in stats})
    b = Bundle(manifest={"key_spec": _key_spec(), "releasable": False, "run": run, "parser": adapter.PARSER,
                         "implementation": adapter.IMPL, "shard": shard, "units": units,
                         "licences_recorded": all(meta[u].get("licence") for u in units),
                         "inventory": [r["source_sha256"] for r in out.get("source", [])]},
               tables=out, blobs=blobs)
    res, _ = checks.run_all(b)                    # shard-level validator (cross-tree uniqueness included)
    em = [x for x in stats if x.get("route") == "emit"]
    cnt = lambda k, v: sum(1 for x in em if x.get(k) == v)
    b.manifest.update(
        validator_shard=[dict(check=r["check"], ok=r["ok"], num=r["num"], den=r["den"],
                              examples=[str(x)[:160] for x in r["examples"][:3]]) for r in res],
        verdicts=dict(acts=len(stats), emit=len(em), replay_pass=cnt("replay", "pass"),
                      replay_fail=cnt("replay", "fail"), validator_pass=cnt("validator", "pass"),
                      validator_fail=cnt("validator", "fail"), replay_unknown=cnt("replay", "unknown"),
                      validator_unknown=cnt("validator", "unknown"), sha_ok=cnt("sha_ok", True),
                      routes={r: sum(1 for x in stats if x.get("route") == r)
                              for r in sorted({x.get("route") for x in stats})},
                      failure_reasons=_reasons(stats)),
        pins=pins or {}, branch=(pins or {}).get("branch"), commit=(pins or {}).get("commit"),
        host=socket.gethostname(), threads=1, elapsed_s=round(time.time() - t_all, 1),
        shard_completed=True)
    part = dest + ".part"
    if os.path.exists(part):
        shutil.rmtree(part)
    b.save(part)
    with open(os.path.join(part, "stats.jsonl"), "w") as f:
        f.write("".join(json.dumps(x, sort_keys=True, ensure_ascii=False) + "\n" for x in stats))
    write_members(part, mmap, held_out, b.manifest)
    os.replace(part, dest)
    return shard, "built %d acts, %d emit" % (len(stats), len(em))



def write_members(part, mmap, held_out, shard_manifest=None):
    """member_map.jsonl (one row per reading position of each built act) and, when acts are held,
    held/ (their tables and blobs, the shard's bundle layout) beside the shard."""
    with open(os.path.join(part, "member_map.jsonl"), "w") as f:
        f.write("".join(json.dumps(x, sort_keys=True, ensure_ascii=False) + "\n" for x in mmap))
    if held_out.get("tree"):
        blobs = held_out.pop("_blobs", {})
        held_out.pop("_seen", None)
        sm = shard_manifest or {}
        man = {k: sm[k] for k in ("run", "parser", "implementation", "shard", "pins", "branch", "commit", "host")
               if k in sm}
        man.update(key_spec=_key_spec(), releasable=False, held=True,
                   inventory=[r["source_sha256"] for r in held_out.get("source", [])])
        Bundle(manifest=man,
               tables=held_out, blobs=blobs).save(os.path.join(part, "held"))


def held_reason(held):
    """'held_<slug>' from the held record's reason (e.g. 'held_repeated_bytes')."""
    r = str((held or {}).get("code") or (held or {}).get("reason") or "unknown").lower()
    return "held_" + "_".join("".join(c if c.isalnum() else " " for c in r).split()[:6])


def emit_reason(s):
    """For a built act: None when it passes the basic checks (sha_ok, replay, validator), else the failing ones;
    'empty' when the folder gave no tree."""
    if s.get("route") == "empty":
        return "empty_no_text"
    bad = [k for k, ok in (("sha_ok", s.get("sha_ok") is True), ("replay", s.get("replay") in ("pass", True)),
                           ("validator", s.get("validator") in ("pass", True))) if not ok]
    fc = [str(c) for c in (s.get("failed_checks") or [])]
    return ("failed_" + "+".join(bad) + (":" + ",".join(fc[:5]) if fc else "")) if bad else None

def _reasons(stats):
    c = {}
    for x in stats:
        for r in x.get("failed_checks") or []:
            c[r] = c.get(r, 0) + 1
        for r in x.get("errors") or []:
            k = r.split(":")[0][:60]
            c[k] = c.get(k, 0) + 1
    return dict(sorted(c.items(), key=lambda kv: -kv[1])[:20])


def _range(s):
    out = []
    for part in s.split(","):
        a, _, b = part.partition("-")
        out += list(range(int(a), int(b or a) + 1))
    return out


def _one(args):
    scope, shard, run, pins = args
    return build_shard(scope, shard, run, pins)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("plan", "build", "mint"))
    ap.add_argument("--scope", required=True)
    ap.add_argument("--units")
    ap.add_argument("--append", action="store_true", help="plan only units not yet in FILES.tsv.gz, after its last shard")
    ap.add_argument("--shards", default="0")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--run", default="run-landprov-gen1")
    ap.add_argument("--pins", default="{}", help="JSON object of input and build pins for the manifests")
    a = ap.parse_args(argv)
    if a.cmd == "plan":
        n, last = plan(a.scope, a.units, a.append)
        print("planned %d acts in %d shards" % (n, last))
        return 0
    if a.cmd == "mint":
        print(json.dumps(mint.resolve_all(a.scope, _range(a.shards))["tally"], sort_keys=True))
        return 0
    pins = json.loads(a.pins)
    mint.mint_works(a.scope)
    jobs = [(a.scope, s, a.run, pins) for s in _range(a.shards)]
    if a.workers <= 1:
        for j in jobs:
            print(*_one(j), flush=True)
    else:
        with ProcessPoolExecutor(a.workers) as ex:
            for r in ex.map(_one, jobs):
                print(*r, flush=True)
    print(json.dumps(mint.resolve_all(a.scope, _range(a.shards))["tally"], sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
