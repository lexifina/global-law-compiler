"""Scope and gen1 build of the repositories-per-act family: one bundle per shard of up to 2,000 files.

  python -m compiler.frontends.repo_prov.run scope --out <gen1>          # UNITS.json + FILES.tsv.gz
  python -m compiler.frontends.repo_prov.run build --scope <gen1> --shards 0-0 --workers 1

Scope: the frozen unit manifest docs/families/repo-prov-units.tsv (units ordered by provisions,
largest first). Exclusions are decided before a unit's file list is opened (sealed, Austrian
RIS, units claimed by another lane). Every listed file gets exactly one route (ownership.Guard)
before parsing: emit / profile / quarantine / held, or error when unreadable or the adapter fails.
stats.jsonl: one line per file: id, unit, route, tree_id, nodes, provisions, stated (source),
stated_basis, stated_legacy (index), sha_ok, unparsed, references, errors, validator and replay (per-tree verdicts, never
inferred: "unknown" when not computed). The shard manifest records exit state, elapsed, host,
threads, commit, input and build pins, and validator / replay counts with failure reasons.
A shard is written to sNN.part and renamed when complete; a shard with a stats.jsonl is skipped."""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import os
import shutil
import socket
import subprocess
import sys
import time
import unicodedata
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
from glcv import checks                # noqa: E402
from glcv.bundle import Bundle         # noqa: E402

from . import adapter, folder, ownership       # noqa: E402
from . import ids as keys                       # noqa: E402

MANIFEST = os.path.join(ROOT, "docs", "families", "repo-prov-units.tsv")
SHARD = 2000
IXROOT = {"2": ["/data/lint/nat2/index/"], "l": ["/data/lint/local/index/", "/data/lint/index/"],
          "s": ["/data/lint/sub/index/"], "i": ["/data/lint/intl/index/"], "n": ["/data/lint/index/"]}
SEALED_PARTS = ("coe-ecthr",)
_ST = os.environ.get("GLC_STAGE", "")      # staged read-only copies keep the lint server's paths under it
CLAIM_FILES = (_ST + "/data/lint/work/glc/claims-courts.tsv", _ST + "/data/lint/work/glc/claims-gazette.tsv",
               _ST + "/data/lint/work/glc/claims-repo-act.tsv",
               _ST + "/data/lint/work/glc/claims-land-prov.tsv")
MINE = "glc-f-repo-prov"
PILOT_UNITS = {"n:ee": "glc-p2-ee"}   # pilot-owned units, never emitted by this family
PIN = {"glcv": "f523c07", "ids": "c60e59f", "ids_main": "3cc4614", "main": "c60e59f", "store": "2ce28a5", "land-act": "4edcbef", "ee": "24c5e20",
       "p7": "a68b2b0", "engine": "26a1f6d"}


def sha_file(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def frozen_units(path=MANIFEST):
    rows = []
    with open(path, encoding="utf-8") as f:
        head = f.readline().rstrip("\n").split("\t")
        for l in f:
            rows.append(dict(zip(head, l.rstrip("\n").split("\t"))))
    rows.sort(key=lambda r: (-int(r["provisions"]), r["unit"]))
    return rows


def other_claims(files=CLAIM_FILES):
    out = {}
    for p in files:
        if os.path.exists(p):
            for l in open(p, encoding="utf-8"):
                q = l.rstrip("\n").split("\t")
                if len(q) >= 2 and q[1] != MINE:
                    out[q[0]] = q[1]
    return out


def exclusion(u, root, claims):
    if any(p in (root or "") or p in u for p in SEALED_PARTS):
        return "sealed"
    if root and os.path.exists(os.path.join(root, "SEALED.md")):
        return "sealed (SEALED.md)"
    if u in PILOT_UNITS:
        return "pilot unit: " + PILOT_UNITS[u]
    if u in claims:
        return "claimed by " + claims[u]
    if u.split(":", 1)[1].startswith("at-") or "austria" in (root or ""):
        return "Austrian RIS material: collected by the RIS fetcher lane"
    return None


def index_dir(u):
    p, name = u.split(":", 1)
    for r in IXROOT.get(p, []):
        if os.path.exists(r + name + "/acts.parquet"):
            return r + name
    return None


def licence(root):
    for n in ("LICENSE", "LICENSE.md", "LICENCE", "LICENSE.txt"):
        p = os.path.join(root, n)
        if os.path.isfile(p):
            b = open(p, "rb").read()
            first = next((l.strip() for l in b.decode("utf-8", "replace").splitlines() if l.strip()), "")
            return "%s (%s sha256:%s)" % (first[:120], n, hashlib.sha256(b).hexdigest()[:16])
    p = os.path.join(root, "corpus.json")
    if os.path.isfile(p):
        try:
            d = json.load(open(p))
            if d.get("licence") or d.get("license"):
                return str(d.get("licence") or d.get("license"))[:160]
        except (ValueError, OSError):
            pass
    return None


def source_path(root, cp):
    """Resolve a canonically equivalent spelling for a missing indexed path.

    Keep the indexed identifier; record and stage the actual acquisition path. Never
    guess between two candidates. No directory listing on the normal, exact path.
    """
    if os.path.isabs(cp) or ".." in cp.split("/"):
        raise ValueError("non-relative corpus path")
    if os.path.exists(os.path.join(root, cp)):
        return cp
    cur, actual = root, []
    for part in cp.split("/"):
        if not os.path.exists(os.path.join(cur, part)):
            key = unicodedata.normalize("NFC", part)
            try:
                matches = [name for name in os.listdir(cur) if unicodedata.normalize("NFC", name) == key]
            except OSError:
                return cp
            if len(matches) != 1:
                return cp
            part, = matches
        cur = os.path.join(cur, part)
        actual.append(part)
    return "/".join(actual)


def scope(out):
    import pyarrow.parquet as pq
    os.makedirs(out, exist_ok=True)
    claims = other_claims()
    plan, shard, n_in = [], 0, 0
    packed = gzip.GzipFile(os.path.join(out, "FILES.tsv.gz.part"), "wb", mtime=0)
    files = io.TextIOWrapper(packed, encoding="utf-8", newline="\n")
    for r in frozen_units():
        u, root = r["unit"], r["root"]
        ent = dict(unit=u, root=root, manifest_acts=int(r["acts"]), manifest_provisions=int(r["provisions"]),
                   languages=r["languages"])
        why = exclusion(u, root, claims)            # decided before the unit's file list is opened
        ix = index_dir(u) if not why else None
        if not why and not ix:
            why = "index not found"
        if why:
            ent["excluded"] = why
            plan.append(ent)
            continue
        try:
            meta = json.load(open(ix + "/META.json"))
            acts = pq.read_table(ix + "/acts.parquet", columns=["act_id", "corpus_path", "official_url", "title"])
            lv = pq.read_table(ix + "/levels.parquet", columns=["act_id", "provisions"])
        except (OSError, ValueError, KeyError) as e:
            ent["excluded"] = "index unreadable: " + str(e)[:120]
            plan.append(ent)
            continue
        prov = dict(zip(lv.column("act_id").to_pylist(), lv.column("provisions").to_pylist()))
        ent.update(index=ix, index_adapter=(meta.get("adapter") or {}).get("name"), config=meta.get("config") or {},
                   corpus_commit=meta.get("corpus_commit") or None, licence=licence(root), files=acts.num_rows,
                   meta_sha256=sha_file(ix + "/META.json"), first_shard=shard)
        for aid, cp, url, ti in zip(*(acts.column(c).to_pylist() for c in
                                      ("act_id", "corpus_path", "official_url", "title"))):
            if n_in == SHARD:
                shard, n_in = shard + 1, 0
            t = (ti or "").replace("\t", " ").replace("\n", " ")[:300]
            cp = source_path(root, cp)
            files.write("%d\t%s\t%s\t%s\t%s\t%s\t%s\n" % (shard, u, aid, cp, prov.get(aid, ""), url or "", t))
            n_in += 1
        ent["last_shard"] = shard
        plan.append(ent)
    files.close()
    os.replace(os.path.join(out, "FILES.tsv.gz.part"), os.path.join(out, "FILES.tsv.gz"))
    doc = dict(family="repo-prov", manifest=MANIFEST, manifest_sha256=sha_file(MANIFEST), claims=claims,
               shard_size=SHARD, shards=shard + 1, files_sha256=sha_file(os.path.join(out, "FILES.tsv.gz")),
               units=plan)
    tmp = os.path.join(out, "UNITS.json.part")
    json.dump(doc, open(tmp, "w"), indent=1, sort_keys=True)
    os.replace(tmp, os.path.join(out, "UNITS.json"))
    inc = [e for e in plan if "excluded" not in e]
    print("units", len(plan), "included", len(inc), "files", sum(e["files"] for e in inc), "shards", shard + 1)


def finish(b):
    ix = checks.Index(b)
    for n in ix.nodes:
        n["content_key"] = keys.content_key(ix.own_words(n))

    def sk(n):
        parts = [(c["kind"], c["ord"], sk(c)) for c in ix.children.get(n["node_key"], [])]
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        n["subtree_key"] = keys.subtree_key(n["content_key"], unread, parts, n["kind"])
        return n["subtree_key"]
    for t in b.rows("tree"):
        sk(ix.by_key[t["root_key"]])
    return b


def _stats(unit, act, indexed):
    """The catalogue figure is diagnostic only, including for non-emitted rows."""
    return dict(id=unit + '/' + act, unit=unit, stated=None, stated_legacy=indexed,
                stated_basis='legacy_index_incl_preamble_annex', validator='unknown', replay='unknown')


def _stated(stats, one):
    """Conservative automatic subset of source statements, independent of tree counts.

    A publisher article member starts with a sole-article rubric; a Markdown
    heading may repeat immediately in the text. Other members must be just
    front or back matter. Composite instruments and printed tables of contents
    require a scoped count in the independent sample ledger instead.
    """
    members = one.get('_member_map') or []
    if not 1 <= len(members) <= 4:
        return
    frame = {'encabezado.md', 'cierre.md', 'intestazione.md', 'preambolo.md',
             'conclusioni.md', 'preambule.md', 'fin.md', 'preambulo.md'}
    body = [m for m in members if m['file'] not in frame]
    if len(body) != 1 or body[0]['file'] not in ('art-unico.md', 'art-001.md', 'articulo-1.md', 'aunico.md'):
        return
    article = body[0]
    from ..common import boundaries, marker_screen
    import re
    sole = re.compile('(?:' + '|'.join(map(re.escape, marker_screen.SOLE_ARTICLE_PHRASES)) + r')(?=$|[.:—–-]|\s*[-—–])', re.I)
    raw = one['_blobs'][article['source_sha256']]
    first = raw.lstrip().split(b'\n', 1)[0].strip().lstrip(b'# ').strip()
    phrase = sole.match(first.decode('utf8', errors='replace'))
    if not phrase:
        return
    for m in members:
        try:
            text = one['_blobs'][m['source_sha256']].decode('utf8')
        except UnicodeDecodeError:
            return
        for j, row in enumerate(boundaries._rows(text, stats['unit'].split(':')[-1].upper())):
            if row.hit and row.hit[0] in ('provision', 'division', 'annex'):
                return
            if sole.match(row.text):
                if m is not article or row.quoted or (j and not (
                        j == 1 and raw.lstrip().startswith(b'#') and phrase[0].encode() == first)):
                    return
            elif boundaries.absorb._INSERT.search(row.text) or (m is article and not j):
                return
    stats.update(stated=1, stated_basis='source', stated_evidence=dict(
        source_sha256=article['source_sha256'], position=article['position'], offset=raw.index(first),
        phrase=phrase[0]))


def index_row(unit, act, work, stated, st, route=None):
    row = dict(act=unit + "/" + act, instrument_id=work, provisions=stated if isinstance(stated, int) else None)
    if st is None:
        row["explanation"] = "file not parsed here (route %s)" % (route or "error")
        return row
    prov, pre, toc, ann = st["provisions"], st.get("preamble", 0), st.get("toc_entries", 0), st.get("annexes", 0)
    if isinstance(stated, int) and prov < stated and (toc or ann) and prov + pre + toc + ann >= stated:
        row["explanation"] = ("index counts %d units: %d provisions, %d preamble, %d annexes (held as annex "
                              "nodes) and %d contents lists the engine cuts out of a provision (kept inside "
                              "that provision)" % (stated, prov, pre, ann, toc))
    elif isinstance(stated, int) and prov < stated and toc and prov + pre + toc >= stated:
        row["explanation"] = ("index counts %d units: %d provisions, %d preamble and %d contents lists the "
                              "engine cuts out of a provision, which the tree keeps inside that provision"
                              % (stated, prov, pre, toc))
    elif isinstance(stated, int) and prov < stated and prov + pre >= stated:
        row["explanation"] = ("index counts %d units: %d provisions and %d preamble, which the tree holds "
                              "as a preamble node, not as a provision" % (stated, prov, pre))
    elif isinstance(stated, int) and prov < stated and st.get("signature", 0) and \
            prov + pre + toc + ann + st["signature"] >= stated:
        row["explanation"] = ("index counts %d units: %d provisions, %d preamble, %d annexes (held as annex "
                              "nodes), %d contents lists kept inside a provision and %d closing or signature "
                              "blocks, which the tree holds as signature nodes, not as provisions"
                              % (stated, prov, pre, ann, toc, st["signature"]))
    return row


REPLAY = ("C01_replay_source", "C03_replay")
TAX_SHA = os.environ.get("GLC_STAGE", "") + "/data/lint/ast-store/glc-f-land-act/inputs/tax_sha.tsv"   # P7 source-hash map (read only)


def verify_one(one, run):
    """Per-tree verdicts on the file's own bundle: byte replay and validator, kept separately.

    Missing is not N/A and N/A is not pass; red prevails. C01_replay_source applies only when the
    tree has an as_received text row; C03_replay always applies. A required check that is missing is
    a failure; a required check with denominator 0 leaves the verdict "unknown". The validator is
    "unknown" when no non-replay check covered anything (all denominators 0). Each check's
    numerator/denominator is kept per tree."""
    b = Bundle(manifest={"key_spec": keys.REF_SPEC, "releasable": False, "run": run},
               tables={k: v for k, v in one.items() if not k.startswith("_")}, blobs=one.get("_blobs", {}))
    finish(b)
    res, _ = checks.run_all(b)
    by = {r["check"]: r for r in res}
    need = ["C03_replay"]
    if any(t.get("method") == "as_received" for t in one.get("text", [])):
        need.insert(0, "C01_replay_source")
    red = [c for c in REPLAY if c in by and not by[c]["ok"]]
    missing = [c for c in need if c not in by]
    zero = [c for c in need if c in by and by[c]["den"] == 0]
    replay = "fail" if (red or missing) else ("unknown" if zero else "pass")
    other = [r for r in res if r["check"] not in REPLAY]
    vf = [r["check"] for r in other if not r["ok"]]
    covered = [r for r in other if r["den"] > 0]
    validator = "fail" if vf else ("pass" if covered else "unknown")
    return dict(replay=replay, validator=validator, failed_checks=red + vf,
                missing_checks=missing, zero_denominator=zero,
                denominators={r["check"]: [r["num"], r["den"]] for r in res})


def merge(out, one):
    seen = out.setdefault("_seen", {"source": set(), "text": set(), "acquisition": set()})
    blobs = out.setdefault("_blobs", {})
    for t, rows in one.items():
        if t.startswith("_"):
            continue
        for r in rows:
            k = {"source": "source_sha256", "text": "text_sha256", "acquisition": "acquisition_id"}.get(t)
            if k and k in r:
                # a text row is one (text, source) pair: a second raw form keeps its own row
                kv = (r[k], r.get("source_sha256")) if t == "text" else r[k]
                if kv in seen[t]:
                    continue
                seen[t].add(kv)
            out.setdefault(t, []).append(r)
    blobs.update(one.get("_blobs", {}))


def tax_sha(path=TAX_SHA):
    out = {}
    if os.path.exists(path):
        for l in open(path):
            p = l.rstrip("\n").split("\t")
            if len(p) >= 3:
                out[p[0]] = p[2]
    return out


def git_commit():
    try:
        return subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True,
                              timeout=20).stdout.strip() or "unknown"
    except (OSError, subprocess.SubprocessError):
        return "unknown"


def rows_of(scope, shard):
    with gzip.open(os.path.join(scope, "FILES.tsv.gz"), "rt", encoding="utf-8", newline="\n") as f:
        for l in f:
            p = l.rstrip("\n").split("\t")
            if int(p[0]) == shard:
                yield p[1], p[2], p[3], (int(p[4]) if p[4] else None), p[5], p[6]
            elif int(p[0]) > shard:
                break


_FILES, _LAWS = {}, {}


def rroot(e):
    """Where the unit's files are read: the corpus root, or a staged read-only copy of it under
    GLC_STAGE (same relative layout). Provenance (root, retrieved_from) always names the corpus root."""
    return os.environ.get("GLC_STAGE", "") + e["root"]


def act_files(e, cp):
    """The act folder's provision files (corpus-relative), as the engine lists them."""
    k = (e["root"], cp)
    if k not in _FILES:
        _FILES.clear()
        pl = folder.payload(rroot(e), cp, e.get("config") or {})
        _FILES[k] = [os.path.join(cp, sub, f) if sub else os.path.join(cp, f)
                     for sub, fs in sorted(pl.items()) for f in fs]
    return _FILES[k]


def file_sha(e, f):
    return adapter.sha(open(os.path.join(rroot(e), f), "rb").read())


def act_info(e, cp):
    """The engine's act record (only '_ocr' is read by provisions_A)."""
    from pathlib import Path
    from lawlint.adapters.families import act_meta, LawsTable
    if e["root"] not in _LAWS:
        _LAWS.clear()
        _LAWS[e["root"]] = LawsTable(Path(rroot(e)))
    try:
        return act_meta(Path(rroot(e)), Path(cp), e.get("config") or {}, _LAWS[e["root"]])
    except Exception:   # noqa: BLE001 - metadata only steers OCR tolerance
        return {}


def build_shard(scope, shard, run, threads=1):
    dest = os.path.join(scope, "s%02d" % shard)
    if os.path.exists(os.path.join(dest, "stats.jsonl")):
        return shard, "skipped"
    doc = json.load(open(os.path.join(scope, "UNITS.json")))
    meta = {e["unit"]: e for e in doc["units"]}
    guard = ownership.Guard([e["unit"] for e in doc["units"] if "excluded" not in e], claims=other_claims(),
                            tax_sha=tax_sha())
    out, stats, mmap, held_out, t_all = {}, [], [], {}, time.time()
    for unit, act, cp, stated, url, title in rows_of(scope, shard):
        e = meta[unit]
        cp = source_path(rroot(e), cp)
        fp = os.path.join(rroot(e), cp)
        work = "w:%s/%s" % (unit, act)
        s = _stats(unit, act, stated)
        rec = dict(unit=unit, act=act, path=cp, root=e["root"], title=title, work=work, expression="current",
                   holding=unit, retrieved_from="file:" + os.path.join(e["root"], cp), read_root=rroot(e), licence=e.get("licence"), official_url=url or None,
                   commit=e.get("corpus_commit"), print_derived=e.get("print_derived"))
        data, isdir, role = None, os.path.isdir(fp), None
        if isdir:
            try:
                files = act_files(e, cp)
                data = b"".join(adapter.sha(open(os.path.join(rroot(e), f), "rb").read()).encode() for f in files)
            except OSError as x:
                s.update(route="error", errors=["unreadable: " + str(x)[:160]])
                stats.append(s)
                out.setdefault("index_act", []).append(index_row(unit, act, work, stated, None, "error"))
                continue
            role = None
            if not files:                         # only title.md: it may hold the whole text (title, issuer, items)
                tm = os.path.join(fp, "title.md")
                try:
                    tdata = open(tm, "rb").read()
                except OSError:
                    tdata = b""
                if sum(1 for ln in tdata.decode("utf-8", "replace").splitlines() if ln.strip()) > 3:
                    fp, isdir, data, role = tm, False, tdata, "title_file_full_text"
                    rec["path"] = os.path.join(cp, "title.md")
                    rec["retrieved_from"] = "file:" + os.path.join(e["root"], rec["path"])
                else:
                    s.update(route="held", errors=[], reason="no_provision_files")
                    stats.append(s)
                    out.setdefault("index_act", []).append(index_row(unit, act, work, stated, None, "held"))
                    continue
            hit = [f for f in files if file_sha(e, f) in guard.tax_sha]
            if hit:
                s.update(route="profile", errors=[], upstream_file=guard.tax_sha[file_sha(e, hit[0])])
                stats.append(s)
                out.setdefault("index_act", []).append(index_row(unit, act, work, stated, None, "profile"))
                continue
        elif data is None:
            try:
                with open(fp, "rb") as f:
                    data = f.read()
            except OSError as x:
                s.update(route="error", errors=["unreadable: " + str(x)[:160]])
                stats.append(s)
                out.setdefault("index_act", []).append(index_row(unit, act, work, stated, None, "error"))
                continue
        route, why = guard(rec, data, isdir)
        if route != "emit":
            s.update(route=route, errors=[], **why)
            stats.append(s)
            out.setdefault("index_act", []).append(index_row(unit, act, work, stated, None, route))
            continue
        h, t0, one = adapter.sha(data), time.time(), {}
        try:
            if isdir:
                tid, st = folder.emit_act(one, rec, keys, run, e.get("config") or {}, act_info(e, cp))
            else:
                tid, st = adapter.emit(one, rec, data, keys, run)
            tv = verify_one(one, run)
        except (Exception, RecursionError) as x:   # noqa: BLE001 - every failure is kept in stats
            s.update(route="error", errors=[repr(x)[:200]])
            stats.append(s)
            out.setdefault("index_act", []).append(index_row(unit, act, work, stated, None, "error"))
            continue
        held = one.get("_held")
        for m in one.get("_member_map") or []:
            mmap.append(dict(m, id=unit + "/" + act, route="held" if held else "emit"))
        if held:                                  # side bundle held/ beside the shard, never in its tables
            merge(held_out, one)
            s.update(route="held", reason="held_" + held["reason"], held=held, tree_id=tid, errors=[],
                     validator=tv.get("validator"), replay=tv.get("replay"), failed_checks=tv.get("failed_checks", []),
                     denominators=tv.get("denominators"),
                     nodes=st["nodes"], provisions=st["provisions"])
            stats.append(s)
            row = index_row(unit, act, work, stated, None, "held")
            row["explanation"] = "held: " + held["reason"]
            out.setdefault("index_act", []).append(row)
            continue
        if isdir:
            again = adapter.sha(b"".join(adapter.sha(open(os.path.join(rroot(e), f), "rb").read()).encode()
                                         for f in act_files(e, cp)))
        else:
            with open(fp, "rb") as f:
                again = adapter.sha(f.read())
        rx = next(n for n in one["node"] if n["tree_id"] == tid and n["parent_key"] is None)["ext"]
        if role:
            rx["source_role"] = role
            s["source_role"] = role
        if why.get("tax_profile_candidate"):
            rx["tax_profile_candidate"] = True
            s["tax_profile_candidate"] = True
        _stated(s, one)
        merge(out, one)
        s.update(route="emit", tree_id=tid, sha_ok=(again == h), ms=int(1000 * (time.time() - t0)), errors=[],
                 **tv, **{k: st[k] for k in ("nodes", "provisions", "unparsed", "references", "whole_text",
                                             "divisions", "annexes", "preamble", "repealed_marker",
                                             "front_matter")},
                 **{k: st[k] for k in ("files", "twin_files", "empty_files", "heading_files", "carried",
                                       "toc_entries", "path_labels", "blind_labels", "furniture", "signature",
                                       "reserved") if k in st})
        stats.append(s)
        out.setdefault("index_act", []).append(index_row(unit, act, work, stated, st))
    blobs = out.pop("_blobs", {})
    out.pop("_seen", None)
    out.pop("_member_map", None)
    em = [x for x in stats if x.get("route") == "emit"]
    b = Bundle(manifest={"key_spec": keys.REF_SPEC, "releasable": False, "run": run, "parser": adapter.PARSER,
                         "implementation": adapter.IMPL, "shard": shard,
                         "licences_recorded": all(meta[u].get("licence") for u in {x["unit"] for x in em}),
                         "inventory": [x["source_sha256"] for x in out.get("source", [])]},
               tables=out, blobs=blobs)
    res, _ = checks.run_all(b) if em else ([], None)
    count = lambda key, vals: {v: sum(1 for x in em if x.get(key) == v) for v in vals}
    reasons = {}
    for x in em:
        for c in x.get("failed_checks", []):
            reasons[c] = reasons.get(c, 0) + 1
    b.manifest.update(
        validator_shard=[dict(check=r["check"], ok=r["ok"], num=r["num"], den=r["den"],
                              examples=[str(z)[:160] for z in r["examples"][:3]]) for r in res],
        verdicts={"files": len(stats),
                  "routes": {k: sum(1 for x in stats if x.get("route") == k)
                             for k in ("emit", "profile", "quarantine", "held", "error")},
                  "held_reasons": {r: sum(1 for x in stats if x.get("reason") == r)
                                   for r in sorted({x.get("reason") for x in stats if x.get("reason")})},
                  "validator_tree": count("validator", ("pass", "fail", "unknown")),
                  "replay_tree": count("replay", ("pass", "fail", "unknown")),
                  "failure_reasons": reasons,
                  "sha_ok": {str(v).lower(): sum(1 for x in em if x.get("sha_ok") is v) for v in (True, False)},
                  "validator_shard_ok": (all(r["ok"] for r in res) if res else "unknown")},
        exit="unknown_until_process_ends", elapsed_s=round(time.time() - t_all, 1), host=socket.gethostname(),
        threads=threads, commit=git_commit(), pins=PIN, input={"files_sha256": doc.get("files_sha256"),
                                                              "manifest_sha256": doc.get("manifest_sha256")})
    part = dest + ".part"
    if os.path.exists(part):
        shutil.rmtree(part)
    b.save(part)
    bad = [n for n in os.listdir(os.path.join(part, "blobs"))
           if len(n) == 64 and adapter.sha(open(os.path.join(part, "blobs", n), "rb").read()) != n]
    if bad:
        for x in em:
            x["sha_ok"] = False
    with open(os.path.join(part, "stats.jsonl"), "w") as f:
        for x in stats:
            f.write(json.dumps(x, sort_keys=True, ensure_ascii=False) + "\n")
    write_members(part, mmap, held_out, {"run": run, "shard": shard})
    os.replace(part, dest)
    return shard, "%d files %d emitted %.0fs" % (len(stats), len(em), time.time() - t_all)


def write_members(part, mmap, held_out, pins=None):
    """member_map.jsonl (one row per reading position of each built act, emitted or held) and, when
    acts are held, held/ (their tables and blobs, the shard bundle layout) beside the shard."""
    with open(os.path.join(part, "member_map.jsonl"), "w") as f:
        for x in mmap:
            f.write(json.dumps(x, sort_keys=True, ensure_ascii=False) + "\n")
    if held_out.get("tree"):
        blobs = held_out.pop("_blobs", {})
        held_out.pop("_seen", None)
        held_out.pop("_member_map", None)
        Bundle(manifest={"key_spec": keys.REF_SPEC, "releasable": False, "held": True,
                         "parser": adapter.PARSER, "implementation": adapter.IMPL,
                         "commit": git_commit(), "pins": PIN, **(pins or {}),
                         "inventory": [r["source_sha256"] for r in held_out.get("source", [])]},
               tables=held_out, blobs=blobs).save(os.path.join(part, "held"))


def stamp_exit(scope, shard, code):
    """Record the shard's exit state in its manifest once the shard function has returned."""
    p = os.path.join(scope, "s%02d" % shard, "manifest.json")
    if not os.path.exists(p):
        return
    m = json.load(open(p))
    if m.get("exit") == "unknown_until_process_ends":
        m["exit"] = code
        json.dump(m, open(p + ".part", "w"), indent=1, sort_keys=True)
        os.replace(p + ".part", p)


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s1 = sub.add_parser("scope")
    s1.add_argument("--out", required=True)
    s2 = sub.add_parser("build")
    s2.add_argument("--scope", required=True)
    s2.add_argument("--shards", required=True, help="a-b inclusive")
    s2.add_argument("--workers", type=int, default=1)
    s2.add_argument("--run", default="repo_prov-gen1")
    a = ap.parse_args(argv)
    if a.cmd == "scope":
        scope(a.out)
        return 0
    lo, hi = (int(x) for x in a.shards.split("-"))
    t0, rc = time.time(), 0
    log = open(os.path.join(a.scope, "RUNS.jsonl"), "a")
    with ProcessPoolExecutor(max_workers=a.workers) as ex:
        futs = {sh: ex.submit(build_shard, a.scope, sh, a.run, a.workers) for sh in range(lo, hi + 1)}
        for sh, fu in futs.items():
            try:
                _, msg = fu.result()
                stamp_exit(a.scope, sh, 0)
            except Exception as x:                  # noqa: BLE001 - the shard stays unwritten (no stats)
                msg, rc = "failed: " + repr(x)[:200], 1
            print("s%02d" % sh, msg, flush=True)
            log.write(json.dumps(dict(shard=sh, msg=msg, host=socket.gethostname(), workers=a.workers,
                                      t=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))) + "\n")
    log.write(json.dumps(dict(shards="%d-%d" % (lo, hi), exit=rc, elapsed_s=round(time.time() - t0, 1),
                              commit=git_commit())) + "\n")
    log.close()
    return rc


if __name__ == "__main__":
    sys.exit(main())
