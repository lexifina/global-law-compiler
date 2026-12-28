"""B1 baseline bundles for P9 (work/glc/B1.md): Belgium and Switzerland, one pinned commit
each (corpus.JUR[jur]["pin"]), a seeded sample of N eligible provision files per jurisdiction,
the sample's trees built at that commit, and the builder's own computation of the checks
(a self-test; the verdict is the verifier's).

Eligible inputs: the provision files at the pin (run_bundle.pin_listing, corpus.is_provision)
that corpus.default_guard routes to "emit" (all of them in this pilot; tax acts are not routed
to the tax profile, see the manifest). Sample: random.Random(SEED).sample(eligible, n),
the rule of glcv.baseline, one draw per jurisdiction over its own eligible list (path order)."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import subprocess
import time

from . import run_bundle as RB
from . import corpus as C
from . import ch_labels as CL
from . import be_art as BA
from . import ids_bind

SEED = 20261216
# readable work trees whose HEAD is the pin (the source_map paths of glcv.baseline)
HOLDING_TREE = {"BE": "corpora/belgium-law", "CH": "corpora/switzerland-law"}
N = 2000
GENERATION = "p9-b1"


def draw(paths, n=N, seed=SEED):
    """The harness rule (glcv.baseline): random.Random(seed).sample(eligible, n) over the
    eligible list in the order written in bundle.json (path order), or all when fewer."""
    el = list(paths)
    return random.Random(seed).sample(el, n) if len(el) > n else el


def eligible(jur, files, guard=None):
    """(emit paths, held rows) of the pinned provision files [(blob sha, path)]. The default
    guard decides on the path alone, so no file is read here."""
    guard = guard or C.default_guard
    emit, held = [], []
    for s, path in files:
        route, info = guard(path, None)
        if route == "emit":
            emit.append(path)
        else:
            held.append({"path": path, "sha256": s, "route": route, "info": info})
    return emit, held


def list_hash(paths):
    return hashlib.sha256("".join(p + "\n" for p in paths).encode()).hexdigest()


def read_readmes(jur, acts, readmes, hist):
    """{act: {file relative to the act folder: row}} from the act README table (CH: plus the
    fr/it/rm language folder tables, prefixed by the folder). One cat-file --batch."""
    dirs = []
    for a in sorted(set(acts)):
        dirs.append(a)
        if jur == "CH":
            dirs += [a + "/" + lg for lg in sorted(C.CH_LANG_DIRS)]
    dirs = [d for d in dirs if d in readmes]
    txt = dict(zip(dirs, (b.decode("utf-8") if b is not None else ""
                          for b in RB.cat(hist, [readmes[d] for d in dirs]))))
    out = {}
    for a in sorted(set(acts)):
        if jur == "CH":
            out[a] = CL.readme_rows(RB._ch_readme(a, txt)) if a in txt or any(
                (a + "/" + lg) in txt for lg in C.CH_LANG_DIRS) else None
        else:
            out[a] = BA.readme_rows(txt[a]) if a in txt else None
    return out


def stated_counts(jur, b, rows_of, pin_paths, act_of):
    """Check 3 evidence. Per sampled article tree: the act README table lists the file -> one
    provision stated (stated_count row, read from the README, not from the parse). BE whole-act
    texts (text.md) have no table row per article: they are listed as exceptions with no stated
    count. Per sampled act: README rows against the article files of the act at the pin."""
    roots = {t["tree_id"]: t["root_key"] for t in b.rows("tree")}
    file_of = {n["node_key"]: (n.get("ext") or {}).get("file") for n in b.rows("node") if n.get("parent_key") is None}
    path_of = {tid: file_of[rk] for tid, rk in roots.items()}  # root ext.file (core build_spec has no path)
    rows, unlisted, texts, acts = [], [], [], {}
    for tid, path in sorted(path_of.items(), key=lambda x: x[1]):
        if C.kind(jur, path) == "text":
            texts.append(path)
            continue
        a = act_of[path]
        listed = rows_of.get(a)
        rel = path[len(a) + 1:]
        if not listed or rel not in listed:
            unlisted.append(path)
            continue
        rows.append({"tree_id": tid, "kind": "provision", "count": 1,
                     "basis": "readme_row:%s/README.md" % a})
        acts.setdefault(a, None)
    held_of = {a: set() for a in acts}
    for p in pin_paths:
        a = act_of.get(p)
        if a in held_of and C.kind(jur, p) == "art":
            held_of[a].add(p[len(a) + 1:])
    for a in sorted(acts):
        listed = set(rows_of.get(a) or {})
        held = held_of[a]
        acts[a] = {"readme_rows": len(listed), "files": len(held), "equal": listed == held,
                   "only_readme": sorted(listed - held)[:5], "only_files": sorted(held - listed)[:5]}
    return rows, {"trees": len(path_of), "stated": len(rows), "unlisted": unlisted[:50],
                  "unlisted_n": len(unlisted), "text_trees": texts[:50], "text_trees_n": len(texts),
                  "acts": acts}


def _ids(root):
    import importlib
    import compiler
    extra = os.path.join(root, "compiler")
    if extra not in list(compiler.__path__):
        compiler.__path__.append(extra)
    ids = importlib.import_module("compiler.ids")
    for m in ("keys", "canon", "registry"):
        importlib.import_module("compiler.ids." + m)
    return ids


def bind_keys(b, ids):
    """Keys from compiler.ids (identity contract) with a fresh registry."""
    spec = ids_bind.build_spec(os.path.dirname(ids_bind.__file__), "ast/1")
    return ids_bind.bind(b.tables, b.blobs.__getitem__, ids, ids.registry.Registry(), GENERATION, spec)


def git_head(path):
    return subprocess.run(["git", "-C", path, "rev-parse", "HEAD"], capture_output=True,
                          check=True, text=True).stdout.strip()


def _w(path, text):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


def _jl(path, rows):
    _w(path, "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in rows))


HARNESS = "f9daa95a3c6023a430139e9e8b9f4fab9e4c11fa"
IDS = {"compiler/ids": "3cc461450a9f9aa1f05f74bb4c2c2304caea2fed (tree d2b36355b8f044d1517d0498a131d47c3332d096)",
       "keys_pin": "KEYS_PIN.md keys/1",
       "compiler/store": "9cbbe02804ca43399b90903fc1541a7e58eb71b1 (tree 16c559d766aa22ffa12c538373661084580251f5)"}
OUT = "/data/lint/ast-store/glc-p9-lang/b1"


def source_hash(jur, path):
    """Keep canonical verifier paths when building from a holding mirror.

    A remote build must also be verified against the canonical holdings on delivery.
    """
    directory = HOLDING_TREE[jur]
    path = RB.C.real_path(jur, path)  # run_bundle.pin_listing binds it; repository path at the pin (CH layout of 17 Dec 2026), as in the acquisition record
    canonical = os.path.join(RB.DATA, directory, path)
    mirror = os.environ.get("GLC_B1_CORPORA")
    local = os.path.join(mirror, os.path.basename(directory), path) if mirror else canonical
    with open(local, "rb") as f:
        return canonical, hashlib.sha256(f.read()).hexdigest()


def one(jur, out, ids, harness, n=N, absorption=None):
    """Writes <out>/<jur>/ in the harness B1 layout (glcv.baseline): bundle.json with branch,
    commit, harness, identity, eligible, seed, sample, store ["trees"], source_map
    "sources.jsonl"; the rerun (a second, separate build at the same commit) in
    <out>/<jur>/rerun/trees."""
    t0 = time.time()
    hist = RB.history(jur)
    pin = C.JUR[jur]["pin"]
    listing = RB.pin_listing(jur, hist, pin)
    files, readmes = listing
    emit, held = eligible(jur, files)
    sample = draw(emit, n)
    run = "b1-p9-" + jur.lower()
    b, stats = RB.build(jur, sample, run, hist=hist, pin=pin, listing=listing)
    rdirs = frozenset(readmes)
    act_of = {p: C.act_of(jur, p, rdirs) for _, p in files}
    rows_of = read_readmes(jur, {act_of[p] for p in sample if C.kind(jur, p) == "art"}, readmes, hist)
    rows, sc = stated_counts(jur, b, rows_of, [p for _, p in files], act_of)
    b.tables["stated_count"] = rows
    d = os.path.join(out, jur.lower())
    os.makedirs(d, exist_ok=True)
    trees = os.path.join(d, "trees")
    b.save(trees)
    b2, _ = RB.build(jur, sample, run, hist=hist, pin=pin, listing=listing)
    b2.tables["stated_count"] = rows
    b2.save(os.path.join(d, "rerun", "trees"))
    from glcv.checks import run_all
    from glcv.bundle import Bundle
    L = Bundle.load(trees)
    res = run_all(L)
    res = res[0] if isinstance(res, tuple) else res
    self_check = {r["check"]: [r["num"], r["den"], bool(r["ok"])] for r in res}
    bad = {r["check"]: [str(x)[:160] for x in (r["examples"] or [])[:3]] for r in res if not r["ok"]}
    L2 = Bundle.load(os.path.join(d, "rerun", "trees"))
    k1, k2 = bind_keys(L, ids), bind_keys(L2, ids)
    keys = {"trees": len(k1.tree), "nodes": len(k1.node), "errors": k1.errors, "counts": k1.counts,
            "pending_groups": len(k1.pending),
            "rerun_tree_keys_equal": k1.tree == k2.tree, "rerun_node_keys_equal": k1.node == k2.node,
            "rerun_bundle_digest_equal": L2.digest() == L.digest()}
    stated_of = {r["tree_id"]: r["count"] for r in rows}
    holding = os.path.join(RB.DATA, HOLDING_TREE[jur])
    smap = []
    for s in sorted(stats, key=lambda s: s["path"]):
        p, h = source_hash(jur, s["path"])
        smap.append({"id": s["path"], "shard": "trees", "tree_id": s["tree_id"], "path": p,
                     "source_sha256": h, "stated_provisions": stated_of.get(s["tree_id"]),
                     "count_kind": "provision", "built_provisions": s["provisions"],
                     "holding_commit": pin, "lang": s["lang"], "state": s["state"]})
    _jl(os.path.join(d, "sources.jsonl"), smap)
    _jl(os.path.join(d, "keys.jsonl"), [{"node_key": nk, **v} for nk, v in sorted(k1.node.items())])
    _jl(os.path.join(d, "stats.jsonl"), sorted(stats, key=lambda s: s["tree_id"]))
    _jl(os.path.join(d, "held.jsonl"), held)
    _w(os.path.join(d, "stated_counts.json"), json.dumps(sc, indent=1, ensure_ascii=False))
    lang = {}
    for s in stats:
        lang[s["lang"]] = lang.get(s["lang"], 0) + 1
    prov = sum(s["provisions"] for s in stats)
    commit = git_head(RB.ROOT)
    rep = {
        "branch": "glc-p9-lang", "commit": commit, "harness": harness,
        "identity": git_last(RB.ROOT, "compiler/ids"), "seed": SEED,
        "eligible": emit, "sample": sample, "store": ["trees"], "source_map": "sources.jsonl",
        "rerun": "rerun",
        "job": "glc-p9-lang", "stage": "B1", "jurisdiction": jur,
        "pin": pin, "history": hist, "holding": holding, "origin": C.JUR[jur]["origin"],
        "observed_on": C.JUR[jur]["observed_on"], "licence": C.JUR[jur]["licence"],
        "eligible_rule": "provision files at the pin (corpus.is_provision) routed emit by corpus.default_guard, in path order",
        "eligible_sha256": list_hash(emit), "sample_sha256": list_hash(sorted(sample)),
        "sample_rule": "random.Random(seed).sample(eligible, %d) (glcv.baseline)" % n,
        "held": {"path": "held.jsonl", "n": len(held), "total_files": len(files)},
        "trees": {"digest": L.digest(), "rows": {t: len(r) for t, r in sorted(L.tables.items())}},
        "keys": {"path": "keys.jsonl", **keys},
        "parse": {"provisions": prov, "counted": sum(s["counted"] for s in stats),
                  "suffixes": sum(s["suffixes"] for s in stats), "lang": lang,
                  "suffix_rate": round(sum(s["suffixes"] for s in stats) / max(1, prov), 6)},
        "counts": {"stated": sc["stated"], "trees": sc["trees"], "ratio": round(sc["stated"] / max(1, sc["trees"]), 5),
                   "unlisted_n": sc["unlisted_n"], "text_trees_n": sc["text_trees_n"],
                   "basis": "act README table row per article file",
                   "note": "BE whole-act texts (text.md, texte.md) have no README row per article; the source states no count for them (stated_provisions null)",
                   "detail": "stated_counts.json"},
        "self_check": self_check, "self_check_bad": bad,
        "replay": "cd <clone at commit> && GLC_IDS=<checkout> nice -n 10 python3 -m "
                  "compiler.frontends.multilang.b1 --jur %s --out <dir>; python -m glcv.baseline --bundle "
                  "<dir>/%s/bundle.json --rerun <dir>/%s/rerun --out <file>" % (jur, jur.lower(), jur.lower()),
        "seconds": round(time.time() - t0, 1), "built": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "note": "self_check is the builder's own computation, not a verdict",
    }
    if absorption is not None:
        from . import preflight
        preflight.check(rep, absorption[jur])
        rep["absorption"] = absorption[jur]
    _w(os.path.join(d, "bundle.json"), json.dumps(rep, indent=1, ensure_ascii=False, default=str))
    return rep


def git_last(root, path):
    return subprocess.run(["git", "-C", root, "log", "-1", "--format=%H", "--", path],
                          capture_output=True, check=True, text=True).stdout.strip()


def index(out, reps):
    """Top-level bundle.json: the two jurisdiction bundles with their digests."""
    kids = []
    for r in reps:
        p = os.path.join(out, r["jurisdiction"].lower(), "bundle.json")
        with open(p, "rb") as f:
            kids.append({"jurisdiction": r["jurisdiction"], "bundle": os.path.relpath(p, out),
                         "sha256": hashlib.sha256(f.read()).hexdigest(), "rerun": os.path.join(r["jurisdiction"].lower(), "rerun"),
                         "eligible": len(r["eligible"]), "sample": len(r["sample"])})
    top = {"branch": "glc-p9-lang", "stage": "B1", "commit": reps[0]["commit"], "harness": reps[0]["harness"],
           "identity": reps[0]["identity"], "seed": SEED, "bundles": kids,
           "note": "one harness-format bundle per jurisdiction; the seeded draw is per jurisdiction"}
    if any("absorption" in r for r in reps):
        top["absorption"] = {r["jurisdiction"]: r["absorption"] for r in reps}
    _w(os.path.join(out, "bundle.json"), json.dumps(top, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--jur", action="append", choices=sorted(C.JUR))
    ap.add_argument("--n", type=int, default=N)
    ap.add_argument("--ids", default=os.environ.get("GLC_IDS", RB.ROOT))  # compiler/ids of this checkout (main)
    ap.add_argument("--harness", default=HARNESS)
    ap.add_argument("--absorption", help="full preflight report.json (required for v2 review)")
    a = ap.parse_args()
    absorption = None
    if a.absorption:
        with open(a.absorption, encoding="utf-8") as f:
            absorption = json.load(f)
    ids = _ids(a.ids)
    reps = []
    for jur in a.jur or sorted(C.JUR):
        r = one(jur, a.out, ids, a.harness, a.n, absorption)
        reps.append(r)
        print(json.dumps({k: r[k] for k in ("jurisdiction", "commit", "keys", "parse", "counts")},
                         default=str)[:1800])
        print(json.dumps({k: v for k, v in r["self_check"].items() if not v[2]}))
    index(a.out, reps)


if __name__ == "__main__":
    main()
