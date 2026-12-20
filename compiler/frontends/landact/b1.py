"""B1 bundle for the Landing per act family in the baseline harness format (compiler/tests/glcv/baseline.py).

  select (lint server, reads the scope and the held copies):  python -m compiler.frontends.landact.b1 select --out DIR
  build  (lint server; GLC_LANDACT_STAGE may point at staged copies): python -m compiler.frontends.landact.b1 build --out DIR

Eligible: every row of the gen1 scope (FILES.tsv.gz, scope v3), a directory row expanded to one id per .md file in it
(id = unit/act), whose held file exists and is not a tax act held as a profile (P7); ids whose file the corpus does
not hold are listed in gaps.txt and are not eligible. The sample is random.Random(SEED).sample(eligible, 2000) over the
sorted eligible ids. The build is run twice: the first run is the store (trees/), the second the rerun (rerun/trees/).
sources.jsonl binds each sampled id to its tree, its held file and the number of provisions the source itself states
(a sole-article phrase printed as a marker line, or a printed contents list); null where the source states none.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import random
import re
import shutil
import sys
import time
import unicodedata

SEED = 20261216
N = 2000
HARNESS = "20f33b948a13beff46975f588c0d5d67dcf5e1f4"     # compiler/tests/glcv on main (last change 20f33b94, H1 repeated members)
SCOPE = "/data/lint/ast-store/glc-f-land-act/gen1"
OUT = "/data/lint/ast-store/glc-f-land-act/b1"
ELIG = "/data/lint/ast-scratch/glc-f-land-act/b1v3/elig_hash.tsv.gz"   # id, route (parse|gap), sha256, held path
STORE = "trees"


def list_hash(items):
    return hashlib.sha256("".join(i + "\n" for i in items).encode("utf-8")).hexdigest()


def _w(path, text):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


def eligible(scope=SCOPE):
    """-> sorted list of (id, unit, act, corpus path, stated or '', url): directory rows expanded."""
    roots = {e["unit"]: e["root"] for e in json.load(open(os.path.join(scope, "UNITS.json")))["units"]}
    out = []
    with gzip.open(os.path.join(scope, "FILES.tsv.gz"), "rt") as f:
        for l in f:
            sh, unit, act, cp, stated, url = l.rstrip("\n").split("\t")
            if "coe-ecthr" in cp.lower() or "coe-ecthr" in roots[unit].lower():
                continue                                     # sealed: never opened
            fp = os.path.join(roots[unit], cp)
            if not cp.endswith(".md") and os.path.isdir(fp):
                for n in sorted(x for x in os.listdir(fp) if x.endswith(".md")):
                    out.append((unit + "/" + act + "/" + n[:-3], unit, act + "/" + n[:-3], cp + "/" + n, "", url))
            else:
                out.append((unit + "/" + act, unit, act, cp, stated, url))
    out.sort()
    return out, roots


def held_routes(path=ELIG):
    """id -> (route, sha256, held path) from the existence pass over the scope (one read of every held file)."""
    out = {}
    with gzip.open(path, "rt", encoding="utf-8") as f:
        for l in f:
            iid, route, h, p = l.rstrip("\n").split("\t")
            out[iid] = (route, h, p)
    return out


def select(a):
    """Lint server: eligible list (held files only), the seeded draw, the files to stage and the unit records."""
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
    from compiler.frontends.landact import run as R, adapter, paths
    os.makedirs(a.out, exist_ok=True)
    el, roots = eligible(a.scope)
    hr = held_routes(a.elig)
    tax = R.tax_profiles(a.tax)
    assert len(el) == len(hr), "existence pass does not cover the scope: %d vs %d" % (len(el), len(hr))
    gaps = [e[0] for e in el if hr[e[0]][0] != "parse"]
    prof = [e[0] for e in el if hr[e[0]][0] == "parse" and hr[e[0]][1] in tax]
    ok = [e for e in el if hr[e[0]][0] == "parse" and hr[e[0]][1] not in tax]
    ids = [e[0] for e in ok]
    assert len(ids) == len(set(ids)) and ids == sorted(ids), "eligible ids must be distinct and sorted"
    _w(os.path.join(a.out, "eligible.txt"), "".join(i + "\n" for i in ids))
    _w(os.path.join(a.out, "gaps.txt"), "".join(i + "\n" for i in gaps))
    drawn = set(random.Random(SEED).sample(ids, N))
    pick = []
    for e in ok:
        if e[0] not in drawn:
            continue
        iid, unit, act, cp, stated, url = e
        fp = os.path.join(roots[unit], paths.held_path(roots[unit], cp)[0])
        with open(fp, "rb") as f:
            h = adapter.sha(f.read())
        assert h == hr[iid][1] and fp == hr[iid][2], "held file changed since the existence pass: " + iid
        pick.append(e + (h, fp))
    meta = R.units_meta(a.scope)                     # retrieval records read here, on the lint server
    units = sorted({p[1] for p in pick})
    doc = json.load(open(os.path.join(a.scope, "UNITS.json")))
    _w(os.path.join(a.out, "UNITS.json"), json.dumps(dict(
        family=doc.get("family"), b1_of=a.scope, scope_files_sha256=doc.get("files_sha256"),
        units=[meta[u] for u in units]), indent=1, ensure_ascii=False, sort_keys=True))
    _w(os.path.join(a.out, "sample.tsv"), "".join("\t".join(p) + "\n" for p in pick))
    _w(os.path.join(a.out, "sample.txt"), "".join(p[0] + "\n" for p in pick))
    _w(os.path.join(a.out, "stage.list"), "".join(p[7].lstrip("/") + "\n" for p in pick))
    sel = dict(eligible=dict(n=len(ids), sha256=list_hash(ids), scope=a.scope, existence_pass=a.elig,
                             files_tsv_sha256=hashlib.sha256(open(os.path.join(a.scope, "FILES.tsv.gz"), "rb").read()).hexdigest(),
                             rule="every row of the gen1 scope, a directory row expanded to its .md files, sealed "
                                  "collections excluded, whose held file exists and is not a tax act held as a profile"),
               excluded=dict(gap=len(gaps), gap_list=os.path.join(a.out, "gaps.txt"), tax_profile=len(prof),
                             rule="an id whose held file the corpus does not hold is a coverage gap, not eligible"),
               sample=dict(n=len(pick), sha256=list_hash([p[0] for p in pick]), seed=SEED,
                           rule="random.Random(seed).sample(sorted eligible ids, %d)" % N),
               units=len(units), selected=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    _w(os.path.join(a.out, "select.json"), json.dumps(sel, indent=1, sort_keys=True))
    print(json.dumps(sel))

def _build_once(a, R, run):
    meta = {e["unit"]: e for e in json.load(open(os.path.join(a.out, "UNITS.json")))["units"]}
    todo = []
    for l in open(os.path.join(a.out, "sample.tsv"), encoding="utf-8"):
        iid, unit, act, cp, stated, url, h, fp = l.rstrip("\n").split("\t")
        todo.append((unit, act, cp, int(stated) if stated else None, url))
    out, stats = {}, []
    R.emit_files(meta, {}, todo, run, out, stats)
    blobs = out.pop("_blobs", {})
    out.pop("_seen", None)
    from glcv.bundle import Bundle
    b = Bundle(manifest={"key_spec": R.keys.REF_SPEC, "releasable": False, "run": run, "parser": R.adapter.PARSER,
                         "implementation": R.adapter.IMPL, "stage": "B1", "seed": SEED, "branch": "glc-f-land-act",
                         "commit": os.environ.get("GLC_LANDACT_COMMIT") or git_head(R.ROOT)[0],
                         "licences_recorded": all(meta[u].get("licence") for u in meta),
                         "inventory": [s["source_sha256"] for s in out.get("source", [])]},
               tables=out, blobs=blobs)
    R.finish(b, R.keys)
    return b, stats


def source_lines(data):
    """The held bytes as the parser reads them: UTF-8, NFC, LF line ends."""
    t = data.decode("utf-8", "replace").replace("\r\n", "\n").replace("\r", "\n")
    return unicodedata.normalize("NFC", t).split("\n")


def stated_by_source(data, A, MS):
    """(count, basis, evidence) where the source itself states how many provisions it has, else (None, basis, None).
    (a) a line that begins with a sole-article phrase ('Artigo único', 'Article unique', ...): 1;
    (b) a printed contents list (a contents heading, entries, then the body restarting at the first entry):
        the number of distinct provision labels listed, when every entry is a provision label and the list stands
        before the act's first provision line.
    A sole-article phrase followed by further article lines (an annexed regulation) states no count."""
    lines = source_lines(data)
    cl = A.shims.indent_fast(A.classify_line)

    def articles():
        # Most inputs have neither a sole-article assertion nor a contents list.
        return [i for i, ln in enumerate(lines) if (cl(ln) or ("",))[0] in ("art", "par", "sec")]

    for i, ln in enumerate(lines):
        s = MS._PREFIX.sub("", ln)
        spanish = re.match(r'Artículo único\b', s, re.I)
        if spanish or s.startswith(MS.SOLE_ARTICLE_PHRASES):
            later = [k for k in articles() if k > i]
            if later:            # an annexed text with its own articles follows: the phrase speaks of the enacting act
                return None, "sole article phrase, then an annexed text with its own articles", dict(
                    line=i + 1, text=ln.strip()[:80], next_article_line=later[0] + 1)
            if spanish:
                # “Único” counts articles only. Separately headed dispositions are
                # provisions too. Count from the printed lines, not from the tree.
                title = re.compile(r'Disposición (?:adicional|transitoria|derogatoria|final)'
                                   r'(?: única)?\.(?:$| [A-ZÁÉÍÓÚÑ])')
                extra = [k + 1 for k in range(i + 1, len(lines))
                         if not lines[k-1].strip() and title.match(MS._PREFIX.sub('', lines[k]))]
                if extra:
                    return (1 + len(extra), "sole article and separately headed dispositions",
                            dict(line=i + 1, text=ln.strip()[:80], disposition_lines=extra))
            return 1, "sole article phrase printed in the source", dict(line=i + 1, text=ln.strip()[:80])
    for key, kw in ((A.md_key, dict(window=12)), (A.nb_key, dict(window=12, enacting_re=A.NB_ENACT))):
        run = A.find_contents(lines, key, start=0, **kw)
        if run is None:
            continue
        ks = (A.nb_contents(lines, run) if key is A.nb_key else
              [k for k in (key(lines[i]) for i in range(run.first, run.body_start)) if k is not None])
        seen = list(dict.fromkeys(ks))
        arts = articles()
        if arts and run.head > arts[0]:
            continue             # a contents list after the act's first provision belongs to an annexed text
        if len(seen) >= 2 and all(PROV_LABEL.match(k) for k in seen):
            return len(seen), "printed contents list entries", dict(line=run.head + 1, entries=seen[:3] + seen[-1:])
    return None, "no count stated in the source", None


PROV_LABEL = re.compile(r"^(?:§+\s*\d+[a-z]?\.?|art(?:icle|ículo|igo|\.)?\s*\d+[a-z]?\.?|\d+[a-z]*\.?)$", re.I)   # '1.1', '2.3': section numbers of a document, not provisions


def _core_keys(b, ids):
    """Recompute every tree and node key with compiler.ids itself (not the adapter's wrapper)."""
    trees, nodes, bad = {}, [], []
    by = {n["node_key"]: n for n in b.rows("node")}
    for t in b.rows("tree"):
        sp = t["build_spec"]
        tk = ids.tree_key(sp["work"], sp["expression"], t["rendition"], sp["digests"])
        trees[t["tree_id"]] = tk
        if tk != t["tree_id"]:
            bad.append(("tree", t["tree_id"]))
    for n in b.rows("node"):
        p, m = [], n
        while m["parent_key"] is not None:
            p.insert(0, m["ord"])
            m = by[m["parent_key"]]
        nk = ids.node_key(n["tree_id"], p)
        if nk != n["node_key"]:
            bad.append(("node", n["node_key"]))
        nodes.append(dict(node_key=n["node_key"], tree_id=n["tree_id"], path=p, kind=n["kind"],
                          label=n.get("label"), content_key=n.get("content_key"), subtree_key=n.get("subtree_key")))
    nodes.sort(key=lambda r: r["node_key"])
    return trees, nodes, bad


def legacy_counts(stats):
    """Diagnostic only (not in the source map): the legacy index's count per file against tree provisions."""
    em = [s for s in stats if s.get("route") == "emit"]
    st = [s for s in em if isinstance(s.get("stated_legacy"), int)]
    eq = [s for s in st if s["provisions"] == s["stated_legacy"]]
    return dict(trees=len(em), indexed=len(st), equal=len(eq), ratio=round(len(eq) / max(1, len(st)), 5),
                basis="legacy index count per file (FILES.tsv.gz) against tree provisions; the index counts "
                      "include preamble and annex rows, so it is not a count stated by the source")


def git_head(root):
    import subprocess
    r = subprocess.run(["git", "-C", root, "rev-parse", "HEAD"], capture_output=True, text=True)
    d = subprocess.run(["git", "-C", root, "status", "--porcelain", "--untracked-files=no"], capture_output=True, text=True)
    return r.stdout.strip() or None, bool(d.stdout.strip())

def build(a):
    """Build the sample twice: the first run is the store (trees/), the second the rerun (rerun/trees/), each saved
    to its own files; then sources.jsonl and bundle.json (written last)."""
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    sys.path.insert(0, root)
    from compiler.frontends.landact import run as R, adapter as A
    from compiler.frontends.common import marker_screen as MS
    from compiler.ids import keys as ids
    sys.path.insert(0, os.path.join(root, "compiler", "tests"))
    from glcv.bundle import Bundle
    t0 = time.time()
    run = "b1-landact"
    b, stats = _build_once(a, R, run)
    b2, _ = _build_once(a, R, run)
    for bb, d in ((b, os.path.join(a.out, STORE)), (b2, os.path.join(a.out, "rerun", STORE))):
        part = d + ".part"
        if os.path.exists(part):
            shutil.rmtree(part)
        bb.save(part)                       # separate files: nothing is linked between the two runs
        if os.path.exists(d):
            shutil.rmtree(d)
        os.replace(part, d)
    L = Bundle.load(os.path.join(a.out, STORE))
    trees, nodes, kbad = _core_keys(L, ids)
    by_id = {s["id"]: s for s in stats}
    srcmap, ex = [], []
    for l in open(os.path.join(a.out, "sample.tsv"), encoding="utf-8"):
        iid, unit, act, cp, stated, url, h, fp = l.rstrip("\n").split("\t")
        s = by_id[iid]
        with open(R.here(fp), "rb") as f:
            data = f.read()
        assert A.sha(data) == h, "held file changed: " + iid
        n, basis, ev = stated_by_source(data, A, MS)
        if s.get("route") == "emit" and n != s["stated"]:
            raise ValueError("inconsistent source count: " + iid)
        srcmap.append(dict(id=iid, tree_id=s.get("tree_id"), shard=STORE, path=fp, source_sha256=h,
                           stated_provisions=n, count_kind="provision", count_basis=basis, count_evidence=ev))
        if n is not None and n != s.get("provisions"):
            ex.append(dict(id=iid, stated=n, provisions=s.get("provisions"), basis=basis, evidence=ev))
    _w(os.path.join(a.out, "sources.jsonl"), "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in srcmap))
    _w(os.path.join(a.out, "keys.jsonl"), "".join(json.dumps(n, sort_keys=True, ensure_ascii=False) + "\n" for n in nodes))
    _w(os.path.join(a.out, "stats.jsonl"), "".join(json.dumps(s, sort_keys=True, ensure_ascii=False) + "\n"
                                                   for s in sorted(stats, key=lambda s: s["id"])))
    st = [r for r in srcmap if r["stated_provisions"] is not None]
    cn = dict(stated=len(st), equal=len(st) - len(ex), ratio=round((len(st) - len(ex)) / max(1, len(st)), 5),
              by_basis={k: sum(1 for r in st if r["count_basis"] == k) for k in sorted({r["count_basis"] for r in st})},
              exceptions=ex, legacy_index=legacy_counts(stats))
    _w(os.path.join(a.out, "stated_counts.json"), json.dumps(cn, indent=1, sort_keys=True, ensure_ascii=False))
    sel = json.load(open(os.path.join(a.out, "select.json")))
    commit, dirty = git_head(root)
    el = [l.rstrip("\n") for l in open(os.path.join(a.out, "eligible.txt"), encoding="utf-8")]
    sa = [l.rstrip("\n") for l in open(os.path.join(a.out, "sample.txt"), encoding="utf-8")]
    em = [s for s in stats if s.get("route") == "emit"]
    doc = dict(job="glc-f-land-act", branch="glc-f-land-act", stage="B1",
               commit=os.environ.get("GLC_LANDACT_COMMIT") or commit, dirty=dirty,
               harness=HARNESS, identity=ids_pin(root), seed=SEED, eligible=el, sample=sa, store=[STORE],
               source_map="sources.jsonl",
               eligible_info=sel["eligible"], excluded=sel["excluded"], sample_info=sel["sample"],
               rerun=dict(path="rerun", store=["rerun/" + STORE], note="second run at the same commit, own files"),
               trees=dict(digest=L.digest(), rerun_digest_equal=L.digest() == b2.digest(),
                          rows={t: len(L.rows(t)) for t in sorted(L.tables)}),
               keys=dict(path="keys.jsonl", trees=len(trees), nodes=len(nodes),
                         errors={"tree": sum(1 for k in kbad if k[0] == "tree"), "node": sum(1 for k in kbad if k[0] == "node")},
                         basis="tree and node keys recomputed with compiler.ids.keys itself"),
               counts={k: v for k, v in cn.items() if k not in ("exceptions", "legacy_index")}
               | dict(path="stated_counts.json", exceptions=len(ex)),
               routes={k: sum(1 for s in stats if s.get("route") == k) for k in ("emit", "profile", "gap", "error")},
               tree_verdicts=dict(validator={v: sum(1 for s in em if s.get("validator") == v) for v in ("pass", "fail", "missing")},
                                  replay={v: sum(1 for s in em if s.get("replay") == v) for v in ("pass", "fail", "missing")},
                                  sha_ok=sum(1 for s in em if s.get("sha_ok") is True)),
               replay=("cd <clone at commit> && nice -n 10 /data/lint/venv/bin/python -m compiler.frontends.landact.b1 "
                       "build --out <copy of this folder without trees and rerun>; then python -m glcv.baseline "
                       "--bundle bundle.json --rerun rerun (from compiler/tests)"),
               seconds=round(time.time() - t0, 1), built=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               host=os.uname().nodename, staged=bool(os.environ.get("GLC_LANDACT_STAGE")))
    _w(os.path.join(a.out, "bundle.json"), json.dumps(doc, indent=1, sort_keys=True, ensure_ascii=False))
    print(json.dumps(dict(trees=len(trees), nodes=len(nodes), digest=doc["trees"]["digest"],
                          rerun_equal=doc["trees"]["rerun_digest_equal"], keys=doc["keys"]["errors"],
                          counts=doc["counts"], seconds=doc["seconds"])))


def ids_pin(root):
    try:
        from compiler.frontends.landact.idkeys import IDS_PIN
        return IDS_PIN
    except Exception:            # noqa: BLE001
        return None


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("select", "build"))
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--scope", default=SCOPE)
    ap.add_argument("--elig", default=ELIG)
    ap.add_argument("--tax", default=None)
    a = ap.parse_args(argv)
    if a.cmd == "select":
        a.tax = a.tax or __import__("compiler.frontends.landact.run", fromlist=["TAX"]).TAX
        select(a)
    else:
        build(a)


if __name__ == "__main__":
    main()
