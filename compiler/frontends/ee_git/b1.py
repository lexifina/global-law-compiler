"""B1 baseline bundle for P2 Estonia (work/glc/B1.md): one pinned commit, a seeded sample of
2,000 eligible inputs, the sample's trees built at that commit, and the builder's own computation
of checks 2 to 6 (a self-test; the verdict is the verifier's).

Eligible inputs: the provision files of the held repository at the PIN (run_bundle.pin_files)
that the default guard routes to "emit". Files it holds (tax acts, ownership partition not
signed off) are listed separately and are not parsed. Sample: random.Random(seed).sample of
the eligible list in written order, the rule of glcv.baseline."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time

from . import run_bundle as RB
from . import ownership, adapter, ids_bind
from . import versions as V

SEED = "glc-p2-ee/B1/1"
N = 2000
ROW = re.compile(r"^\|\s*\[[^\]]*\]\(([^)\s]+\.md)\)\s*\|", re.M)


def rank(seed, path):
    return hashlib.sha256(("%s\0%s" % (seed, path)).encode()).hexdigest()


def draw(paths, n=N, seed=SEED):
    """The harness rule (glcv.baseline): random.Random(seed).sample(paths, n) over the eligible
    list in its written order (all when fewer), listed in path order."""
    import random
    paths = list(paths)
    return sorted(random.Random(seed).sample(paths, n) if len(paths) > n else paths)


def eligible(files, guard=None):
    """(emit paths, held rows) of the pinned provision files."""
    guard = guard or ownership.default_guard
    emit, held = [], []
    for path, data in files:
        route, info = guard(path, data)
        if route == "emit":
            emit.append(path)
        else:
            held.append({"path": path, "sha256": adapter.sha(data), "route": route, "info": info})
    return emit, held


def list_hash(paths):
    return hashlib.sha256("".join(p + "\n" for p in paths).encode()).hexdigest()


def readme_rows(text):
    """Provision files named by the rows of an act's README table, in order."""
    return [m for m in ROW.findall(text) if V.is_provision(m)]


def stated_counts(b, readmes, pin_paths):
    """Check 4 evidence. Per sampled tree: the act README lists the file -> one provision stated
    (stated_count row, read from the README, not from the parse). Per sampled act: the README row
    count against the provision files of that act at the PIN. Returns (rows, report)."""
    path_of = {t["tree_id"]: t["build_spec"]["digests"]["file"] for t in b.rows("tree")}
    rows, unlisted, acts = [], [], {}
    for tid, path in sorted(path_of.items(), key=lambda x: x[1]):
        d, name = path.rsplit("/", 1)
        listed = readmes.get(d)
        if listed is None or name not in listed:
            unlisted.append(path)
            continue
        rows.append({"tree_id": tid, "kind": "provision", "count": 1,
                     "basis": "readme_row:%s/README.md" % d})
        acts.setdefault(d, None)
    for d in sorted({p.rsplit("/", 1)[0] for p in path_of.values()}):
        listed = readmes.get(d) or []
        held = sorted(p.rsplit("/", 1)[1] for p in pin_paths if p.rsplit("/", 1)[0] == d)
        acts[d] = {"readme_rows": len(listed), "files": len(held), "equal": sorted(listed) == held,
                   "only_readme": sorted(set(listed) - set(held))[:5],
                   "only_files": sorted(set(held) - set(listed))[:5]}
    return rows, {"trees": len(path_of), "stated": len(rows), "unlisted": unlisted[:50],
                  "unlisted_n": len(unlisted), "acts": acts}


def read_readmes(dirs, history=RB.HISTORY, pin=V.PIN):
    """{act dir: [provision file names in README table order]} for the dirs whose README.md is
    held at the PIN (one git cat-file --batch; a missing README is simply absent)."""
    dirs = sorted(set(dirs))
    inp = "".join("%s:%s/README.md\n" % (pin, d) for d in dirs).encode()
    raw = subprocess.run(["git", "-C", history, "cat-file", "--batch"], input=inp,
                         capture_output=True, check=True, timeout=600).stdout
    i, out = 0, {}
    for d in dirs:
        nl = raw.index(b"\n", i)
        head = raw[i:nl].split()
        if head[-1] == b"missing":
            i = nl + 1
            continue
        n = int(head[2])
        out[d] = readme_rows(raw[nl + 1:nl + 1 + n].decode("utf-8"))
        i = nl + 1 + n + 1
    return out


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
    """Node and tree keys from compiler.ids (identity contract) with a fresh registry."""
    spec = ids_bind.build_spec(os.path.dirname(ids_bind.__file__), "ast/1")
    out = ids_bind.bind(b.tables, b.blobs.__getitem__, ids, ids.registry.Registry(), "p2-ee-b1", spec)
    return out


def canonical_links(b, out):
    """One row per node: local keys, bound keys, and the bound tree, parent and ord path, so every
    bound occurrence key can be recomputed from parent edges without the local tables."""
    rows = {n["node_key"]: n for n in b.rows("node")}
    res = []
    for nk in sorted(out.node):
        n, steps, cur = rows[nk], [], rows[nk]
        while cur["parent_key"] is not None:
            steps.append(cur["ord"])
            cur = rows[cur["parent_key"]]
        pk = n["parent_key"]
        res.append({"node_key": nk, "tree_id": n["tree_id"], "parent_key": pk, "ord": n["ord"],
                    "kind": n["kind"], **out.node[nk], "t": out.tree[n["tree_id"]]["t"],
                    "parent_n": out.node[pk]["n"] if pk is not None else None,
                    "path": list(reversed(steps))})
    return res


KEY_SPEC = "identity/1@" + "97e42aad3cd9de74dd704ed90738f0651e7b2425"  # KEYS_PIN keys/1


def persist_canonical(b, k, spec):
    """A copy of bundle b whose persisted keys are the identity core keys bound in k
    (ids_bind.bind): node_key n, parent_key the parent node's n, tree_id t, content_key c,
    subtree_key b, provision_key p, expression_key e; tree root_key, rendition m, acquisition q,
    work w, build_spec.expression x and build_spec.core (the four tree-key digests); rendition_id m
    (byte-equal renditions of one expression share m and are kept once); acquisition_id q.
    The adapter's local keys are kept only under ext (local_*). A node or tree the binder could
    not key raises: a canonical bundle never mixes local and core keys."""
    from glcv.bundle import Bundle
    import copy as _c
    out = {name: [_c.deepcopy(r) for r in rows] for name, rows in b.tables.items()}
    for t in b.rows("tree"):
        if t["tree_id"] not in k.tree:
            raise ValueError("tree not bound: " + t["tree_id"])
    for n in b.rows("node"):
        if n["node_key"] not in k.node:
            raise ValueError("node not bound: " + n["node_key"])
    tk = {t: v["t"] for t, v in k.tree.items()}
    nk = {n: v["n"] for n, v in k.node.items()}
    acq = {t["acquisition"]: k.tree[t["tree_id"]]["q"] for t in b.rows("tree")}
    rmap = {}
    for t in b.rows("tree"):
        rmap.setdefault(t["rendition"], k.tree[t["tree_id"]])
    rend, seen = [], set()
    for r in out["rendition"]:
        kv = rmap[r["rendition_id"]]
        if kv["m"] in seen:
            continue
        seen.add(kv["m"])
        r["ext"] = {**(r.get("ext") or {}), "local_rendition_id": r["rendition_id"],
                    "local_work": r["work"], "local_expression": r["expression"]}
        r.update(rendition_id=kv["m"], work=kv["w"], expression=kv["x"])
        rend.append(r)
    out["rendition"] = rend
    for t in out["tree"]:
        kv = k.tree[t["tree_id"]]
        member = t["build_spec"]["digests"]["file"]
        rules = ids_bind._sha((spec["rules"] + "\0ee_git:file\0" + member).encode("utf-8"))
        t["ext"] = {**(t.get("ext") or {}), "local_tree_id": t["tree_id"], "local_rendition": t["rendition"],
                    "local_acquisition": t["acquisition"], "local_root_key": t["root_key"],
                    "local_expression": t["build_spec"]["expression"]}
        t["build_spec"] = {**t["build_spec"], "expression": kv["x"], "core": {**spec, "rules": rules}}
        t.update(tree_id=kv["t"], rendition=kv["m"], acquisition=kv["q"], work=kv["w"],
                 root_key=nk[t["root_key"]])
    for n in out["node"]:
        kv = k.node[n["node_key"]]
        ext = dict(n.get("ext") or {})
        ext.update(local_node_key=n["node_key"], local_tree_id=n["tree_id"])
        if n.get("parent_key") is not None:
            ext["local_parent_key"] = n["parent_key"]
        n.update(node_key=kv["n"], tree_id=tk[n["tree_id"]], content_key=kv["c"], subtree_key=kv["b"],
                 parent_key=nk[n["parent_key"]] if n.get("parent_key") is not None else None)
        if n.get("provision_key") is not None:
            ext["local_provision_key"] = n["provision_key"]
            if "p" in kv:
                n["provision_key"] = kv["p"]
            else:
                del n["provision_key"]
        if "e" in kv:
            n["expression_key"] = kv["e"]
        n["ext"] = ext
    for r in out["acquisition"]:
        r["ext"] = {**(r.get("ext") or {}), "local_acquisition_id": r["acquisition_id"]}
        r["acquisition_id"] = acq[r["acquisition_id"]]
    for r in out.get("text", []):
        r["acquisition"] = acq[r["acquisition"]]
    for r in out.get("stated_count", []):
        r["tree_id"] = tk[r["tree_id"]]
    man = {**b.manifest, "key_spec": KEY_SPEC, "local_keys": "ext.local_* (adapter keys before binding)"}
    return Bundle(man, out, dict(b.blobs))


def git_head(path):
    return subprocess.run(["git", "-C", path, "rev-parse", "HEAD"], capture_output=True,
                          check=True, text=True).stdout.strip()


def _w(path, text):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


HARNESS = "f523c07910aa38355e7dbeb3f8383a3e51081e3f"   # main: last change to compiler/tests/glcv
CORPUS = "/data/lint/corpora/estonia-law"   # readable work tree whose HEAD is the PIN
IDS = {"glc-core-id": "97e42aad3cd9de74dd704ed90738f0651e7b2425", "glc-core-store": "81e3d1f"}
OUT = "/data/lint/ast-store/glc-p2-ee/b1"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--ids", default=os.environ.get("GLC_IDS", "/data/lint/ast-scratch/glc-p2-ee/ids-97e42aa"))
    ap.add_argument("--harness", default=HARNESS)
    a = ap.parse_args()
    t0 = time.time()
    os.makedirs(a.out, exist_ok=True)
    files = RB.pin_files()
    emit, held = eligible(files)
    sample = draw(emit)
    sset = set(sample)
    sfiles = [(p, d) for p, d in files if p in sset]
    b, stats = RB.build(sfiles, "b1-p2-ee")
    readmes = read_readmes({p.rsplit("/", 1)[0] for p in sample})
    rows, sc = stated_counts(b, readmes, [p for p, _ in files])
    b.tables["stated_count"] = rows
    trees = os.path.join(a.out, "trees")
    b2, _ = RB.build(sfiles, "b1-p2-ee")
    b2.tables["stated_count"] = rows
    from glcv.checks import run_all
    from glcv.bundle import Bundle
    from glcv import accept
    ids = _ids(a.ids)
    spec = ids_bind.build_spec(os.path.dirname(ids_bind.__file__), "ast/1")
    k1, k2 = bind_keys(b, ids), bind_keys(b2, ids)
    head = git_head(RB.ROOT)
    C1 = persist_canonical(b, k1, spec)
    C2 = persist_canonical(b2, k2, spec)
    for C in (C1, C2):   # FLAG-70311: explicit full build commit beside the source pin
        C.manifest.update(commit=head, build_commit=head, source_commit=V.PIN)
    C1.save(trees)   # persisted keys are the core keys
    C2.save(os.path.join(a.out, "rerun", "trees"))   # second, separate run (distinct files)
    L = Bundle.load(trees)
    res = run_all(L)
    res = res[0] if isinstance(res, tuple) else res
    self_check = {r["check"]: [r["num"], r["den"], bool(r["ok"])] for r in res}
    bad = {r["check"]: [str(x)[:160] for x in (r["examples"] or [])[:3]] for r in res if not r["ok"]}
    keys = {"trees": len(k1.tree), "nodes": len(k1.node), "errors": k1.errors, "counts": k1.counts,
            "key_spec": KEY_SPEC, "persisted": "core keys in trees/tables; local adapter keys under ext.local_*",
            "rerun_tree_keys_equal": k1.tree == k2.tree, "rerun_node_keys_equal": k1.node == k2.node,
            "rerun_bundle_digest_equal": C2.digest() == L.digest(),
            "rerun_local_digest_equal": b2.digest() == b.digest()}
    kmap = canonical_links(b, k1)
    _w(os.path.join(a.out, "keys.jsonl"), "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in kmap))
    tmap = [{"tree_id": tk, "file": tr["build_spec"]["digests"]["file"], **k1.tree[tk]}
            for tk, tr in sorted(((t["tree_id"], t) for t in b.rows("tree")), key=lambda x: x[0])]
    _w(os.path.join(a.out, "tree_keys.jsonl"), "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in tmap))
    pl = accept.planted_row(L, None, scope="live")
    _w(os.path.join(a.out, "eligible.txt"), "".join(p + "\n" for p in emit))
    _w(os.path.join(a.out, "sample.txt"), "".join(p + "\n" for p in sample))
    _w(os.path.join(a.out, "held.jsonl"), "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in held))
    _w(os.path.join(a.out, "stated_counts.json"), json.dumps(sc, indent=1, ensure_ascii=False))
    ok4 = sc["stated"] / max(1, sc["trees"])
    bundle = {
        "job": "glc-p2-ee", "branch": "glc-p2-ee", "stage": "B1",
        "commit": head, "harness_commit": a.harness, "ids": IDS,
        "pin": V.PIN, "history": RB.HISTORY, "expression": RB.EXPRESSION,
        "eligible": {"path": os.path.join(a.out, "eligible.txt"), "n": len(emit), "sha256": list_hash(emit),
                     "rule": "provision files at the pin (versions.is_provision) routed emit by ownership.default_guard"},
        "held": {"path": os.path.join(a.out, "held.jsonl"), "n": len(held), "total_files": len(files)},
        "sample": {"seed": SEED, "n": len(sample), "path": os.path.join(a.out, "sample.txt"),
                   "sha256": list_hash(sample), "rule": "random.Random(seed).sample(eligible, %d), listed in path order" % N},
        "trees": {"path": trees, "digest": L.digest(), "rows": {t: len(r) for t, r in sorted(L.tables.items())}},
        "keys": {"path": os.path.join(a.out, "keys.jsonl"), **keys},
        "counts": {"stated": sc["stated"], "trees": sc["trees"], "ratio": round(ok4, 5),
                   "unlisted": sc["unlisted"], "basis": "act README table row per provision file",
                   "unlisted_note": "files held at the pin that the act README table does not list (the table skips whole ranges of an act); the source states no count for them, so they are the listed exceptions, not parse faults; per-act README rows vs files in detail",
                   "detail": os.path.join(a.out, "stated_counts.json")},
        "planted": {k: pl.get(k) for k in ("status", "value", "den", "measured_on", "not_rejected", "inapplicable")
                    if k in pl} if isinstance(pl, dict) else str(pl),
        "self_check": self_check, "self_check_bad": bad,
        "replay": "cd <clone at commit> && rm -rf compiler/tests/glcv compiler/tests/fixtures && git archive %s compiler/tests/glcv compiler/tests/fixtures | tar -x "
                  "&& GLC_IDS=<ids checkout> nice -n 10 /data/lint/venv/bin/python -m compiler.frontends.ee_git.b1 "
                  "--out <dir>" % a.harness,
        "seconds": round(time.time() - t0, 1), "built": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "note": "self_check is the builder's own computation, not a verdict",
    }
    native = native_bundle(a.out, C1, files, emit, sample, head, a.harness, bundle)
    _w(os.path.join(a.out, "bundle.json"), json.dumps(native, indent=1, ensure_ascii=False, default=str))
    print(json.dumps({k: bundle[k] for k in ("commit", "eligible", "sample", "keys", "counts", "planted")},
                     default=str)[:3500])


def native_bundle(out, C, files, emit, sample, head, harness, detail, corpus=CORPUS):
    """The B1 harness's bundle (glcv.baseline FIELDS): flat fields, eligible and sampled ids inline
    (eligible in written order), store ["trees"], rerun "rerun", and a source map with one row per
    tree: id = the file path at the PIN, the core tree id, the source hash, the held file (corpus
    work tree at the PIN; its hash is checked here) and the README-stated provision count."""
    sha_of = {p: hashlib.sha256(d).hexdigest() for p, d in files}
    stated = {r["tree_id"]: r["count"] for r in C.rows("stated_count")}
    smap = []
    for t in sorted(C.rows("tree"), key=lambda t: t["build_spec"]["digests"]["file"]):
        p = t["build_spec"]["digests"]["file"]
        held = os.path.join(corpus, p)
        with open(held, "rb") as fh:
            if hashlib.sha256(fh.read()).hexdigest() != sha_of[p]:
                raise ValueError("held work tree differs from the PIN: " + p)
        smap.append({"id": p, "shard": "trees", "tree_id": t["tree_id"], "source_sha256": sha_of[p],
                     "path": held, "stated_provisions": stated.get(t["tree_id"]), "count_kind": "provision"})
    _w(os.path.join(out, "source_map.jsonl"),
       "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in smap))
    return {"branch": "glc-p2-ee", "commit": head, "harness": harness, "identity": IDS["glc-core-id"],
            "eligible": list(emit), "seed": SEED, "sample": list(sample), "store": ["trees"],
            "source_map": "source_map.jsonl", "rerun": "rerun", "source_commit": V.PIN,
            "sample_rule": "random.Random(seed).sample(eligible, %d), listed in path order" % N,
            "detail": detail}


if __name__ == "__main__":
    main()
