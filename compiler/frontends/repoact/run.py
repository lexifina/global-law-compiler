"""Scope and gen1 build of the repositories-per-act family: one bundle per shard of up to 2,000 files.

  python -m compiler.frontends.repoact.run scope --out <gen1>          # UNITS.json + FILES.tsv.gz
  python -m compiler.frontends.repoact.run build --scope <gen1> --shards 0-0 --workers 1

Scope: the frozen unit manifest docs/families/repo-act-units.tsv (units ordered by provisions,
largest first). Exclusions are decided before a unit's file list is opened (sealed, Austrian
RIS, units claimed by another lane). Every listed file gets exactly one route (ownership.Guard)
before parsing: emit / profile / quarantine / held, or error when unreadable or the adapter fails.
stats.jsonl: one line per file: id, unit, route, tree_id, nodes, provisions, stated (publisher
only), stated_basis, stated_legacy (index count including other units such as preambles),
 sha_ok, unparsed, references, errors, validator and replay (per-tree verdicts, never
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
import re
import shutil
import socket
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
from glcv import checks                # noqa: E402
if os.environ.get("GLC_REPOACT_KEYS", "core") == "core":   # identity core contract (pinned)
    from . import idkeys as keys       # noqa: E402
else:                                  # reference profile glc-s1-ref-v1
    from glcv import keys              # noqa: E402
from glcv.bundle import Bundle         # noqa: E402

from . import adapter, ownership       # noqa: E402

MANIFEST = os.path.join(ROOT, "docs", "families", "repo-act-units.tsv")
SHARD = 2000
IXROOT = {"2": ["/data/lint/nat2/index/"], "l": ["/data/lint/local/index/", "/data/lint/index/"],
          "s": ["/data/lint/sub/index/"], "i": ["/data/lint/intl/index/"], "n": ["/data/lint/index/"]}
SEALED_PARTS = ("coe-ecthr",)
CLAIM_FILES = ("/data/lint/work/glc/claims-courts.tsv", "/data/lint/work/glc/claims-gazette.tsv",
               "/data/lint/work/glc/claims-land-prov.tsv")
MINE = "glc-f-repo-act"
PILOT_UNITS = {"n:ee": "glc-p2-ee"}
STAGE = os.environ.get("GLC_REPOACT_STAGE", "")   # read-only local copy of /data/lint paths (another host)


def local(p):
    """Where to read a lint-server path: the same path, or its copy under STAGE. Records keep p itself."""
    return os.path.join(STAGE, p.lstrip("/")) if STAGE and p.startswith("/") else p   # pilot-owned units, never emitted by this family
PIN = {"glcv": "f523c07910aa38355e7dbeb3f8383a3e51081e3f", "ids": "3cc461450a9f9aa1f05f74bb4c2c2304caea2fed",
       "store": "9cbbe02804ca43399b90903fc1541a7e58eb71b1", "land-act": "4edcbef", "ee": "24c5e20",
       "p7": "a68b2b0", "engine": "c93337e"}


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
        if os.path.exists(local(p)):
            for l in open(local(p), encoding="utf-8"):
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


def scope(out):
    import pyarrow.parquet as pq
    os.makedirs(out, exist_ok=True)
    claims = other_claims()
    plan, shard, n_in = [], 0, 0
    stream = gzip.GzipFile(os.path.join(out, "FILES.tsv.gz.part"), "wb", mtime=0)
    files = io.TextIOWrapper(stream, encoding="utf-8", newline="\n")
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
        ent.update(index=ix, index_adapter=(meta.get("adapter") or {}).get("name"),
                   corpus_commit=meta.get("corpus_commit") or None, licence=licence(root), files=acts.num_rows,
                   meta_sha256=sha_file(ix + "/META.json"), first_shard=shard)
        for aid, cp, url, ti in zip(*(acts.column(c).to_pylist() for c in
                                      ("act_id", "corpus_path", "official_url", "title"))):
            if n_in == SHARD:
                shard, n_in = shard + 1, 0
            t = (ti or "").replace("\t", " ").replace("\n", " ")[:300]
            files.write("%d\t%s\t%s\t%s\t%s\t%s\t%s\n" % (shard, u, aid, cp, prov.get(aid, ""), url or "", t))
            n_in += 1
        ent["last_shard"] = shard
        plan.append(ent)
    files.close()
    os.replace(os.path.join(out, "FILES.tsv.gz.part"), os.path.join(out, "FILES.tsv.gz"))
    doc = dict(family="repo-act", manifest=MANIFEST, manifest_sha256=sha_file(MANIFEST), claims=claims,
               shard_size=SHARD, shards=shard + 1, files_sha256=sha_file(os.path.join(out, "FILES.tsv.gz")),
               units=plan)
    tmp = os.path.join(out, "UNITS.json.part")
    json.dump(doc, open(tmp, "w"), indent=1, sort_keys=True)
    os.replace(tmp, os.path.join(out, "UNITS.json"))
    inc = [e for e in plan if "excluded" not in e]
    print("units", len(plan), "included", len(inc), "files", sum(e["files"] for e in inc), "shards", shard + 1)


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


def index_row(unit, act, work, stated, st, route=None, stale=0, legacy=()):
    """One index_act row. stale: index rows of this file whose start line the current splitter does
    not take as a provision start (computed per file by stale_rows); they explain a gap only up to
    their number, so an unexplained loss stays red."""
    row = dict(act=unit + "/" + act, instrument_id=work, provisions=stated if isinstance(stated, int) else None)
    if st is None:
        row["explanation"] = "file not parsed here (route %s)" % (route or "error")
        return row
    prov, pre, ann = st["provisions"], st.get("preamble", 0), st.get("annexes", 0)
    if not (isinstance(stated, int) and prov < stated):
        return row
    if (unit == 'l:nz-wellington' and st.get('bylaw_opening') and stated == len(legacy) == prov+ann+1
            and any(list(r.get('path') or []) == ['pre'] and r.get('line_start') == st['bylaw_opening']
                    for r in legacy)):
        row['explanation'] = 'index also includes the first numbered Part heading and %d schedules' % ann
        return row
    opening = st.get('consultation_opening')
    if (unit == 'l:bg' and opening and stated == len(legacy) == prov+1 and any(
            list(r.get('path') or []) == [opening] and r.get('line_start') == 1 for r in legacy)):
        row['explanation'] = ('index includes the draft opening, held as separate display nodes'
                              if opening == 'pre' else
                              'index counts the entire consultation record, not a legislative provision')
        return row
    parts, have = [], prov
    for n, what in ((pre, "%d preamble, which the tree holds as a preamble node, not as a provision"),
                    (ann, "%d annexes, which the tree holds as annex nodes, not as provisions"),
                    (stale, "%d rows that start at a line the current splitter does not take as a provision "
                            "start (an in-text reference or a designation that does not stand apart; the "
                            "index predates engine 6b1b22d)")):
        if have >= stated:
            break
        if n:
            parts.append(what % n)
            have += n
    if have >= stated:
        row["explanation"] = "index counts %d units: %d provisions and %s" % (stated, prov, "; ".join(parts))
    return row


def stale_rows(lines, ix_rows):
    """Index rows (dicts with line_start, 1-based on the same line split) whose start line the
    current engine splitter would not open a provision at."""
    from lawlint.adapters.core import classify_line, starts_provision
    n = 0
    for r in ix_rows:
        first = (list(r.get("path") or []) or [""])[0]
        if first == "pre" or first.split(":", 1)[0].lower() in adapter.ANNEX:
            continue                               # preamble and annex rows are counted as such
        i = (r.get("line_start") or 0) - 1
        if not 0 <= i < len(lines):
            continue
        ln = lines[i]
        c = classify_line(ln)
        if not c or not starts_provision(ln, c):
            n += 1
    return n


_IXCACHE = {}
_LRCACHE = {}
KO_LABEL = __import__("re").compile(r"^제\s?\d+\s?조")
KO_ADD = __import__("re").compile(r"^부\s*칙")


def line_reading_of(ix):
    """(kind, basis) of the line reading the unit's held index was built with. META.json "line_shim" when
    the index records it; otherwise "ko" when the index holds article rows labelled '제N조' from act files
    (family B): the engine reader cannot label such rows without that reading (its own '제N조' rule reads
    file names only), so the index proves the reading even where its META.json leaves the field empty."""
    if not ix:
        return None, None
    if ix not in _LRCACHE:
        kind, basis = None, None
        try:
            m = json.load(open(local(os.path.join(ix, "META.json"))))
            if m.get("line_shim"):
                kind, basis = m["line_shim"], "meta_line_shim"
            elif "ko" in (m.get("languages") or []):
                import pyarrow.parquet as pq
                lab = pq.read_table(local(os.path.join(ix, "provisions.parquet")),
                                    columns=["label_raw"]).column("label_raw").to_pylist()
                pf = local(os.path.join(ix, "provisions.parquet"))
                have = set(pq.read_schema(pf).names)
                add = False
                if {"path", "heading"} <= have:
                    t = pq.read_table(pf, columns=["path", "heading"])
                    add = any(p and str(p[0]).startswith("sch") and h and KO_ADD.match(h)
                              for p, h in zip(t.column("path").to_pylist(), t.column("heading").to_pylist()))
                if add:
                    kind, basis = "ko_addenda", "index_addenda_rows"
                elif any(x and KO_LABEL.match(x) for x in lab):
                    kind, basis = "ko", "index_labels"
        except (OSError, ValueError):
            pass
        _LRCACHE[ix] = (kind, basis)
    return _LRCACHE[ix]


def index_rows_of(ix, path):
    """Rows (line_start) of the legacy index for one file; one read of the unit's provisions table."""
    if ix not in _IXCACHE:
        import pyarrow.parquet as pq
        by = {}
        try:
            t = pq.read_table(local(os.path.join(ix, "provisions.parquet")),
                              columns=["file", "line_start", "path"])
            for f, l, pa in zip(t.column("file").to_pylist(), t.column("line_start").to_pylist(),
                                t.column("path").to_pylist()):
                by.setdefault(f, []).append(dict(line_start=l, path=pa))
        except Exception:                          # noqa: BLE001 - no rows means no explanation (stays red)
            by = {}
        _IXCACHE.clear()
        _IXCACHE[ix] = by
    return _IXCACHE[ix].get(path, [])


REPLAY = ("C01_replay_source", "C03_replay")
TAX_SHA = "/data/lint/ast-store/glc-f-land-act/inputs/tax_sha.tsv"   # P7 source-hash map (read only)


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
    # One row per check. A duplicate row is a failure of that check (never resolved by overwrite),
    # and among duplicates any red row wins, so red-then-green cannot pass (coach 08, 21:11Z).
    by, dup = {}, []
    for r in res:
        c = r["check"]
        if c in by:
            if c not in dup:
                dup.append(c)
            if not r["ok"]:
                by[c] = r
        else:
            by[c] = r
    need = ["C03_replay"]
    if any(t.get("method") == "as_received" for t in one.get("text", [])):
        need.insert(0, "C01_replay_source")
    red = [c for c in REPLAY if c in by and (not by[c]["ok"] or c in dup)]
    missing = [c for c in need if c not in by]
    zero = [c for c in need if c in by and by[c]["den"] == 0]
    replay = "fail" if (red or missing) else ("unknown" if zero else "pass")
    other = [r for c, r in by.items() if c not in REPLAY]
    vf = [r["check"] for r in other if not r["ok"] or r["check"] in dup]
    covered = [r for r in other if r["den"] > 0 and r["ok"] and r["check"] not in dup]
    validator = "fail" if vf else ("pass" if covered else "unknown")
    return dict(replay=replay, validator=validator, failed_checks=red + vf,
                missing_checks=missing, zero_denominator=zero, duplicate_checks=dup,
                denominators={c: [r["num"], r["den"]] for c, r in by.items()})


def merge(out, one):
    seen = out.setdefault("_seen", {"source": set(), "text": set(), "acquisition": set()})
    blobs = out.setdefault("_blobs", {})
    for t, rows in one.items():
        if t.startswith("_"):
            continue
        for r in rows:
            k = {"source": "source_sha256", "text": "text_sha256", "acquisition": "acquisition_id"}.get(t)
            if k and k in r:
                if r[k] in seen[t]:
                    continue
                seen[t].add(r[k])
            out.setdefault(t, []).append(r)
    blobs.update(one.get("_blobs", {}))


def tax_sha(path=TAX_SHA):
    out = {}
    if os.path.exists(local(path)):
        for l in open(local(path)):
            p = l.rstrip("\n").split("\t")
            if len(p) >= 3:
                out[p[0]] = p[2]
    return out


def tax_acts(path=TAX_SHA):
    rows = []
    if os.path.exists(local(path)):
        for l in open(local(path)):
            p = l.rstrip("\n").split("\t")
            if len(p) >= 3:
                rows.append((p[1], p[2]))
    return ownership.tax_acts_of(rows)


def git_commit():
    try:
        return subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True,
                              timeout=20).stdout.strip() or "unknown"
    except (OSError, subprocess.SubprocessError):
        return "unknown"


def rows_of(scope, shard):
    with gzip.open(os.path.join(scope, "FILES.tsv.gz"), "rt", encoding="utf-8") as f:
        for l in f:
            p = l.rstrip("\n").split("\t")
            if int(p[0]) == shard:
                yield p[1], p[2], p[3], (int(p[4]) if p[4] else None), p[5], p[6]
            elif int(p[0]) > shard:
                break


_SOLE = {
    'n:gr': re.compile(r'Άρθρο [Μμ]όνο'),
    's:it-bz': re.compile(r'Articolo unico'),
    's:be-vlg': re.compile(r'### Enig artikel\.?'),
}
_OTHER_ARTICLE = re.compile(r'^[#* \t]*(?:Άρθρο|Articolo\b|Artikel\b|Art\.|Enig artikel\b)', re.I)


def publisher_stats(row, unit, data):
    """A conservative direct declaration, independent of emitted nodes and index rows.

    Only a standalone sole-article designation, no competing designations. Other
    declarations (including contents lists) need a separate scope comparison.
    """
    sole = _SOLE.get(unit)
    if sole is None:
        return
    found = False
    for line in adapter.as_text(data).decode('utf8').splitlines():
        if not _OTHER_ARTICLE.match(line):
            continue
        if found or not sole.fullmatch(line.strip()):
            return
        found = True
    if found:
        row.update(stated=1, stated_basis='source')


def build_shard(scope, shard, run, threads=1):
    dest = os.path.join(scope, "s%02d" % shard)
    if os.path.exists(os.path.join(dest, "stats.jsonl")):
        return shard, "skipped"
    doc = json.load(open(os.path.join(scope, "UNITS.json")))
    meta = {e["unit"]: e for e in doc["units"]}
    guard = ownership.Guard([e["unit"] for e in doc["units"] if "excluded" not in e], claims=other_claims(),
                            tax_sha=tax_sha(), tax_acts=tax_acts())
    out, stats, t_all = {}, [], time.time()
    for unit, act, cp, stated, url, title in rows_of(scope, shard):
        e = meta[unit]
        fp = os.path.join(e["root"], cp)
        work = "w:%s/%s" % (unit, act)
        s = dict(id=unit + "/" + act, unit=unit, stated=None, stated_legacy=stated,
                 stated_basis="legacy_index_incl_preamble_annex", validator="unknown", replay="unknown")
        lr = line_reading_of(e.get("index"))
        if lr[0]:
            s.update(line_reading=lr[0], line_reading_basis=lr[1])
        rec = dict(unit=unit, act=act, path=cp, root=e["root"], title=title, work=work, expression="current",
                   holding=unit, retrieved_from="file:" + fp, licence=e.get("licence"), official_url=url or None,
                   commit=e.get("corpus_commit"), print_derived=e.get("print_derived"),
                   line_reading=line_reading_of(e.get("index"))[0])
        if not rec["commit"]:                     # no corpus commit: the held copy's modification time (UTC)
            try:
                rec["retrieved_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(os.stat(local(fp)).st_mtime))
            except OSError:
                pass
        data, isdir = None, os.path.isdir(local(fp))
        if not isdir:
            try:
                with open(local(fp), "rb") as f:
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
            tid, st = adapter.emit(one, rec, data, keys, run)
            tv = verify_one(one, run)
            publisher_stats(s, unit, data)
        except (Exception, RecursionError) as x:   # noqa: BLE001 - every failure is kept in stats
            s.update(route="error", errors=[repr(x)[:200]])
            stats.append(s)
            out.setdefault("index_act", []).append(index_row(unit, act, work, stated, None, "error"))
            continue
        with open(local(fp), "rb") as f:
            again = adapter.sha(f.read())
        merge(out, one)
        s.update(route="emit", tree_id=tid, sha_ok=(again == h), ms=int(1000 * (time.time() - t0)), errors=[],
                 **tv, **{k: st[k] for k in ("nodes", "provisions", "unparsed", "references", "whole_text",
                                             "divisions", "annexes", "preamble", "repealed_marker",
                                             "front_matter")})
        if "count_exception" in st:
            s["count_exception"] = st["count_exception"]
        if st.get("line_reading_detected"):
            s["line_reading_detected"] = st["line_reading_detected"]
        stats.append(s)
        stale, legacy = 0, ()
        if (st.get('consultation_opening') or st.get('bylaw_opening')) and e.get('index'):
            legacy = index_rows_of(e['index'], cp)
        if isinstance(stated, int) and st["provisions"] + st.get("preamble", 0) + st.get("annexes", 0) < stated \
                and e.get("index"):
            stale = stale_rows(adapter.layout(data.decode("utf-8"), rec.get("line_reading"))[0], index_rows_of(e["index"], cp))
            s["index_stale_rows"] = stale
        out.setdefault("index_act", []).append(index_row(unit, act, work, stated, st, stale=stale, legacy=legacy))
    blobs = out.pop("_blobs", {})
    out.pop("_seen", None)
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
        threads=threads, staged=bool(STAGE), engine_core_sha256=engine_core(), commit=git_commit(), pins=PIN, input={"files_sha256": doc.get("files_sha256"),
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
        b.manifest["verdicts"]["sha_ok"] = {str(v).lower(): sum(1 for x in em if x.get("sha_ok") is v)
                                            for v in (True, False)}
        with open(os.path.join(part, "manifest.json"), "w") as f:
            json.dump(b.manifest, f, sort_keys=True, indent=1)
    with open(os.path.join(part, "stats.jsonl"), "w") as f:
        for x in stats:
            f.write(json.dumps(x, sort_keys=True, ensure_ascii=False) + "\n")
    mp = os.path.join(part, "manifest.json")
    m = json.load(open(mp))
    m["content_digest"], m["content_digest_basis"] = shard_digest(part), CONTENT_DIGEST_BASIS
    json.dump(m, open(mp + ".part", "w"), indent=1, sort_keys=True)
    os.replace(mp + ".part", mp)
    os.replace(part, dest)
    return shard, "%d files %d emitted %.0fs" % (len(stats), len(em), time.time() - t_all)


CONTENT_DIGEST_BASIS = "sha256 of sorted lines '<path relative to shard>\\t<sha256 of file>\\n', every file but manifest.json"


def shard_digest(d):
    lines = []
    for top, _, files in os.walk(d):
        for n in files:
            p = os.path.join(top, n)
            r = os.path.relpath(p, d)
            if r != "manifest.json" and not r.endswith(".part"):
                lines.append("%s\t%s\n" % (r, adapter.sha(open(p, "rb").read())))
    return adapter.sha("".join(sorted(lines)).encode())


def engine_core():
    """SHA-256 of the lint engine's splitter module actually imported (same on every host or not comparable)."""
    try:
        return adapter.sha(open(adapter.split_text.__code__.co_filename, "rb").read())
    except (OSError, AttributeError):
        return "unknown"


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
    s2.add_argument("--run", default="repoact-gen1")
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
