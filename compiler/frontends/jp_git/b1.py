"""B1 baseline bundle for P5 Japan (work/glc/B1.md): one pinned commit of the held repository,
a seeded sample of 2,000 eligible inputs, the sample's trees built at the branch commit, and the
builder's own computation of checks 2 to 6 (a self-test; the verdict is the verifier's).

Eligible inputs: the files of the held repository at the PIN (git ls-tree of the staged mirror)
that run_bundle.route_of sends to "emit" (law folder with a README listing, not a tax act; tax
acts are a profile of the tax effort's trees and are listed as held). Sample: the n paths with
the lowest sha256(seed "\\0" path), listed in path order. Every input is read from the mirror by
its git blob id and checked against it (sha1 of "blob <n>\\0" + bytes)."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import subprocess
import time

from . import run_bundle as RB
from . import adapter, ids_bind
from . import versions as V

SEED = "glc-p5-jp/B1/1"
N = 2000
HISTORY = "/data/lint/ast-inputs/japan-law.git"
OUT = "/data/lint/ast-store/glc-p5-jp/b1"
HARNESS = "c51594e"
IDS = {"glc-core-id": "97e42aad3cd9de74dd704ed90738f0651e7b2425", "glc-core-store": "81e3d1f"}
IDS_REPO = None   # None: the repository this file is checked out from
OBSERVED = None   # resolver observed_at: no tombstones are written on a first build
RUN = "b1-p5-jp"


def rank(seed, path):
    return hashlib.sha256(("%s\0%s" % (seed, path)).encode()).hexdigest()


def draw(paths, n=N, seed=SEED):
    """The min(n, len) paths with the lowest rank, in path order (order-free, reproducible)."""
    return sorted(sorted(set(paths), key=lambda p: rank(seed, p))[:n])


def list_hash(paths):
    return hashlib.sha256("".join(p + "\n" for p in paths).encode()).hexdigest()


def blob_id(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def ls_tree(history=HISTORY, pin=V.PIN):
    """[(path, git blob id)] of the files at the pin, in path order."""
    raw = subprocess.run(["git", "-C", history, "-c", "gc.auto=0", "ls-tree", "-r", "-z", pin],
                         capture_output=True, check=True, timeout=600,
                         env={**os.environ, "GIT_NO_LAZY_FETCH": "1"}).stdout
    out = []
    for e in raw.split(b"\0"):
        if not e:
            continue
        head, path = e.split(b"\t", 1)
        mode, typ, oid = head.split()
        if typ == b"blob":
            out.append((path.decode("utf-8"), oid.decode()))
    return sorted(out)


def cat_blobs(oids, history=HISTORY):
    """{blob id: bytes} (one git cat-file --batch); each blob checked against its id."""
    oids = sorted(set(oids))
    raw = subprocess.run(["git", "-C", history, "-c", "gc.auto=0", "cat-file", "--batch"],
                         input="".join(o + "\n" for o in oids).encode(), capture_output=True,
                         check=True, timeout=1200, env={**os.environ, "GIT_NO_LAZY_FETCH": "1"}).stdout
    i, out = 0, {}
    for o in oids:
        nl = raw.index(b"\n", i)
        head = raw[i:nl].split()
        if head[-1] == b"missing":
            raise ValueError("blob missing at pin: " + o)
        n = int(head[2])
        data = raw[nl + 1:nl + 1 + n]
        if blob_id(data) != o:
            raise ValueError("blob id mismatch: " + o)
        out[o] = data
        i = nl + 1 + n + 1
    return out


def listings(tree, blobs):
    """(laws {folder: law id}, golds {folder: {file: README label}}) from the README.md files."""
    laws, golds = {}, {}
    for path, oid in tree:
        if path.endswith("/README.md"):
            lid, g = RB.readme_text(blobs[oid].decode("utf-8"))
            folder = path[:-len("/README.md")]
            if lid:
                laws[folder] = lid
            golds[folder] = g
    return laws, golds


def eligible(tree, laws):
    """(emit paths, held rows) by run_bundle.route_of (path and listing only, no parse)."""
    emit, held = [], []
    for path, oid in tree:
        route, why, law = RB.route_of(path, laws)
        if route == "emit":
            emit.append(path)
        else:
            held.append({"path": path, "blob": oid, "route": route, "reason": why,
                         "law_id": laws.get(law) if law else None})
    return emit, held


def stated_counts(b, golds):
    """Check 4 evidence, read from the act README tables, never from the parse. Per sampled tree of
    an article file (art-*.md) that its act README lists: one provision stated (basis readme_row;
    a listed range file art-N-to-M.md, the publisher's one row for a run of deleted articles:
    readme_row_range). Other roles (supplementary provisions, annexes, title, contents, enacting
    words, main text, preamble) state no provision count in the source: listed by role, no row."""
    path_of = {t["tree_id"]: t["build_spec"]["digests"]["file"] for t in b.rows("tree")}
    rows, unlisted, by_role = [], [], {}
    for tid, path in sorted(path_of.items(), key=lambda x: x[1]):
        role = adapter.file_role(path)
        law = adapter.law_of(path)
        rest = path[len(law) + 1:]
        label = golds.get(law, {}).get(rest)
        if role == "art" and label is not None:
            basis = "readme_row_range" if "-to-" in rest else "readme_row"
            rows.append({"tree_id": tid, "kind": "provision", "count": 1,
                         "basis": "%s:%s/README.md" % (basis, law)})
            continue
        key = role + (":listed" if label is not None else ":not_listed")
        by_role[key] = by_role.get(key, 0) + 1
        unlisted.append({"path": path, "role": role, "readme_label": label})
    return rows, {"trees": len(path_of), "stated": len(rows), "no_stated_count_by_role": by_role,
                  "no_stated_count": unlisted}


KEY_SPEC = "identity/1@" + IDS["glc-core-id"]
GENERATION = "p5-jp-b1c2"


def build(files, golds, laws, run=RUN, ids=None, registry=None):
    """Trees of [(path, bytes)] at this commit: per-file adapter.emit, merged as build_shard does,
    one provision-key table per build (address collisions within an act expression).
    With ids (compiler.ids) and a registry the persisted keys are the identity contract's:
    w: and x: minted first (sorted work addresses, then sorted (work, expression)), then every
    tree, node, content and subtree key computed, then p: minted in sorted candidate order for
    the provisions not pending identity, each with its expression key e:."""
    out, stats, pk = {}, [], {}
    K, wx, spec4 = None, {}, None
    if ids is not None:
        K = ids.keys
        spec4 = ids_bind.build_spec(os.path.dirname(ids_bind.__file__), "ast/1")
        addrs = sorted({V.act_address(laws[adapter.law_of(p)]) for p, _ in files})
        wk = {a: registry.mint("work", "first_seen", GENERATION) for a in addrs}
        wx = {a: (wk[a], registry.mint("expression", "first_seen", GENERATION)) for a in addrs}
    rs = set()
    for p, data in sorted(files) if K is not None else files:
        law = adapter.law_of(p)
        one = {"_seen": {"source": set(), "text": set(), "pk": pk, "rendition": rs}}
        tid, info = adapter.emit(one, p, data, RB.keys, run, RB.EXPRESSION, laws[law], ids_keys=K,
                                 wx=wx.get(V.act_address(laws[law])), spec4=spec4)
        one.pop("_seen")
        st = RB.stats_of(one.get("node", []))
        RB.merge(out, one)
        stats.append(dict(id=p, tree_id=tid, law_id=laws[law], role=info.get("role"),
                          readme_label=golds.get(law, {}).get(p[len(law) + 1:]),
                          stated=RB.stated_of(p, golds.get(law, {}).get(p[len(law) + 1:])),
                          stated_basis=RB.stated_basis_of(p, golds.get(law, {}).get(p[len(law) + 1:])),
                          sha_ok=True, blob=blob_id(data), **st))
    blobs = out.pop("_blobs", {})
    out.pop("_seen", None)
    b = RB.Bundle(manifest={"key_spec": RB.keys.REF_SPEC if K is None else KEY_SPEC, "releasable": False,
                            "run": run, "parser": adapter.PARSER, "implementation": adapter.IMPL,
                            "expression": RB.EXPRESSION, "corpus_pin": V.PIN},
                  tables=out, blobs=blobs)
    RB.finish(b, K)
    if K is not None:
        b.mint_counts, b.crosswalk = mint_provisions(b, K, registry, ids)
        stats.sort(key=lambda r: r["id"])
    return b, stats


def mint_provisions(b, K, registry, ids):
    """e: per provision row: the enacted words (ids_bind._enacted_spans) over the hull of the
    provision and all its descendants in the same text (ids_bind._hull). Then p: by the identity
    core's resolver, one call per expression (work, expression) in sorted order, with the
    occurrences of every file tree of that expression and the rendition left empty. The resolver
    treats one call as the whole of a version, and a JP version is spread over many files (one
    tree, one rendition each): a call per file would read every later file of the version as a
    rebuild and report the earlier files' provisions missing. Byte-identical members are in the
    same call, so each gets its own key. All files of an expression must be in one build.
    Returns (tally counts, crosswalk)."""
    kids = {}
    for n in b.rows("node"):
        kids.setdefault(n["parent_key"], []).append(n)
    tally = ids_bind.Bound()
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    for n in provs:
        seg = ids_bind._hull(n, kids)
        data = b.blobs[seg[0]]
        sp = ids_bind._enacted_spans(data, seg[0], seg, n.get("label_raw") if n.get("label_source") == "text"
                                     else None, tally)
        n["expression_key"] = K.pexpr_key(K.enacted_text({seg[0]: data}, sp))
    tr = {t["tree_id"]: (t["work"], t["build_spec"]["expression"]) for t in b.rows("tree")}
    groups = {}
    for n in provs:
        groups.setdefault(tr[n["tree_id"]], []).append(n)
    cw, lin, tomb = ids.crosswalk.Crosswalk(registry), ids.lineage.Lineage(), ids.tombstone.Tombstones()
    by_node = {}
    for (w, x) in sorted(groups):
        occs = [ids.resolver.occurrence(n["node_key"], n["ext"]["provision_candidate"], n["expression_key"],
                                        n.get("label_raw") if n.get("label_source") == "text" and n.get("label_raw")
                                        else None) for n in groups[(w, x)]]
        for r in ids.resolver.resolve(registry, cw, lin, tomb, GENERATION, w, x, None, occs, observed_at=OBSERVED):
            if r["new_occurrence"] is not None:
                by_node[r["new_occurrence"]] = r
    for n in provs:
        r = by_node[n["node_key"]]
        tally.inc("resolver_" + r["outcome"])
        if r["provision_key"] is not None:
            n["provision_key"] = r["provision_key"]
    return tally.counts, cw


def bind_keys(b, ids):
    """Node and tree keys from compiler.ids (identity contract) with a fresh registry."""
    spec = ids_bind.build_spec(os.path.dirname(ids_bind.__file__), "ast/1")
    return ids_bind.bind(b.tables, b.blobs.__getitem__, ids, ids.registry.Registry(), "p5-jp-b1", spec)


def canonical_links(b, out):
    """One row per node: local keys, bound keys, bound tree key, parent link and ord path (root
    empty), so every bound occurrence key can be recomputed from parent edges alone."""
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


def recompute(ids, links):
    """Builder's own recomputation: n == node_key(t, path) and unique t and n."""
    K = ids.keys
    ok = sum(1 for r in links if K.node_key(r["t"], r["path"]) == r["n"])
    return {"n_recomputed": ok, "rows": len(links), "unique_n": len({r["n"] for r in links}),
            "unique_t": len({r["t"] for r in links if r["parent_key"] is None}),
            "roots": sum(1 for r in links if r["parent_key"] is None)}


def git_head(path):
    return subprocess.run(["git", "-C", path, "rev-parse", "HEAD"], capture_output=True,
                          check=True, text=True).stdout.strip()


def _w(path, text):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


def _jl(rows):
    return "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in rows)


def _ids(pin=None, repo=IDS_REPO):
    """The identity core. With pin: exactly as committed at pin (git archive of compiler/ids,
    loaded under the name glc_ids_<pin12>), never a working tree; without: the in-tree copy."""
    subs = ("canon", "keys", "registry", "crosswalk", "lineage", "tombstone", "resolver")
    if pin is None:
        import importlib
        ids = importlib.import_module("compiler.ids")
        for m in subs:
            importlib.import_module("compiler.ids." + m)
        ids.SOURCE = {"ids_source": "in-tree compiler/ids"}
        return ids
    import importlib, importlib.util, io, sys, tarfile, tempfile, atexit, shutil
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    G = ["git", "--git-dir", repo] if repo else ["git", "-C", root]
    tree = subprocess.run(G + ["rev-parse", pin + ":compiler/ids"], check=True,
                          capture_output=True, text=True).stdout.strip()
    tmp = tempfile.mkdtemp(prefix="glc-ids-")
    atexit.register(shutil.rmtree, tmp, True)
    data = subprocess.run(G + ["archive", pin, "compiler/ids"], check=True,
                          capture_output=True).stdout
    tarfile.open(fileobj=io.BytesIO(data)).extractall(tmp, filter="data")
    name, d = "glc_ids_" + pin[:12], os.path.join(tmp, "compiler", "ids")
    spec = importlib.util.spec_from_file_location(name, os.path.join(d, "__init__.py"),
                                                  submodule_search_locations=[d])
    ids = importlib.util.module_from_spec(spec)
    sys.modules[name] = ids
    spec.loader.exec_module(ids)
    for m in subs:
        importlib.import_module(name + "." + m)
    ids.SOURCE = {"ids_source": "git archive %s compiler/ids" % pin, "ids_tree": tree}
    return ids


OUT_C = "/data/lint/ast-store/glc-p5-jp/b1c2"
OUT_D = "/data/lint/ast-store/glc-p5-jp/b1d"
HARNESS_D = "8056a4af4e7707168aa5c2b249959d2743453568"


def draw_native(paths, n=N, seed=SEED):
    """The B1 harness draw (glcv.baseline): random.Random(seed).sample(eligible, n) over the eligible
    list in its written order (path order), all when fewer; listed in path order."""
    paths = list(paths)
    return sorted(random.Random(seed).sample(paths, n) if len(paths) > n else paths)


def persisted_recompute(ids, b):
    """Direct recompute over the persisted rows: n by a parent walk (root path empty) from the
    stored t, then t, m, q, c and b from their stored inputs. Counts per kind; no remap."""
    K, T = ids.keys, b.tables
    rows = {n["node_key"]: n for n in T["node"]}
    kids = {}
    for n in T["node"]:
        kids.setdefault(n["parent_key"], []).append(n)
    ok, den = {}, {}

    def c(kind, good):
        den[kind] = den.get(kind, 0) + 1
        ok[kind] = ok.get(kind, 0) + bool(good)
    for n in T["node"]:
        steps, cur = [], n
        while cur["parent_key"] is not None:
            steps.append(cur["ord"])
            cur = rows[cur["parent_key"]]
        c("n", K.node_key(n["tree_id"], list(reversed(steps))) == n["node_key"])
        ch = sorted(kids.get(n["node_key"], []), key=lambda r: r["ord"])
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        c("b", K.subtree_key(n["content_key"], n["kind"], [(x["kind"], x["subtree_key"]) for x in ch],
                             not_read=unread) == n["subtree_key"])
    for t in T["tree"]:
        d = t["build_spec"]["digests"]
        c("t", K.tree_key(t["work"], t["build_spec"]["expression"], t["rendition"],
                          {k: d[k] for k in ("schema", "adapter", "rules", "labels")}) == t["tree_id"])
    for r in T["rendition"]:
        c("m", K.rendition_key(r["expression"], r["format"], [tuple(x) for x in r["components"]]) == r["rendition_id"])
    for a in T["acquisition"]:
        c("q", K.acquisition_key(a["source_sha256"], a["holding"], a["path"], "commit", a["commit"]) == a["acquisition_id"])
    from glcv import checks
    ix = checks.Index(b)
    for n in ix.nodes:
        c("c", K.content_key(ix.own_words(n)) == n["content_key"])
    return {k: [ok[k], den[k]] for k in sorted(den)}


def main_canonical(a, files, golds, laws, emit, held, sample, t0, rec):
    """B1c: the identity contract's keys persisted in the rows, twice built (fresh registries,
    reversed file order), the registry persisted, and a direct recompute of the persisted keys."""
    ids = _ids(a.ids_pin)
    reg = ids.registry.Registry()
    b, stats = build(files, golds, laws, ids=ids, registry=reg)
    rows, sc = stated_counts(b, golds)
    b.tables["stated_count"] = rows
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    head = git_head(root)
    if a.native:
        b.manifest.update(commit=head, branch="glc-p5-jp")
    trees = os.path.join(a.out, "trees")
    b.save(trees)
    reg2 = ids.registry.Registry()
    b2, _ = build(list(reversed(files)), golds, laws, ids=ids, registry=reg2)
    b2.tables["stated_count"] = rows
    if a.native:
        b2.manifest.update(commit=head, branch="glc-p5-jp")
        b2.save(os.path.join(a.out, "rerun", "trees"))
    blob, cwb = reg.snapshot(), b.crosswalk.snapshot()
    for name, data in (("registry.jsonl", blob), ("crosswalk.jsonl", cwb)):
        with open(os.path.join(a.out, name + ".tmp"), "wb") as f:
            f.write(data)
        os.replace(os.path.join(a.out, name + ".tmp"), os.path.join(a.out, name))
    from glcv.checks import run_all
    L = RB.Bundle.load(trees)
    res = run_all(L)
    res = res[0] if isinstance(res, tuple) else res
    self_check = {r["check"]: [r["num"], r["den"], bool(r["ok"])] for r in res}
    bad = {r["check"]: [str(x)[:160] for x in (r["examples"] or [])[:3]] for r in res if not r["ok"]}
    pr = persisted_recompute(ids, L)
    provs = [n for n in L.rows("node") if n["kind"] == "provision"]
    keys = {"key_spec": KEY_SPEC, "generation": GENERATION,
            "trees": len(L.rows("tree")), "nodes": len(L.rows("node")),
            "provisions": len(provs), "minted_p": sum(1 for n in provs if n.get("provision_key")),
            "address_collision_rows": sum(1 for n in provs if n["ext"].get("identity_pending")),
            "resolver_version": ids.resolver.RESOLVER_VERSION, "resolver": b.mint_counts,
            "minted_w": len({t["work"] for t in L.rows("tree")}),
            "minted_x": len({t["build_spec"]["expression"] for t in L.rows("tree")}),
            "rerun_bundle_digest_equal": b2.digest() == L.digest(),
            "rerun_registry_equal": reg2.snapshot() == blob,
            "rerun_crosswalk_equal": b2.crosswalk.snapshot() == cwb,
            "registry": {"path": rec("registry.jsonl"), "rows": len(reg.rows),
                         "sha256": hashlib.sha256(blob).hexdigest()},
            "crosswalk": {"path": rec("crosswalk.jsonl"), "rows": len(cwb.splitlines()),
                          "sha256": hashlib.sha256(cwb).hexdigest()},
            "persisted_recompute": pr,
            "note": "keys are persisted in the rows (no sidecar, no remap); recompute is over the stored rows"}
    _w(os.path.join(a.out, "eligible.txt"), "".join(p + "\n" for p in emit))
    _w(os.path.join(a.out, "sample.txt"), "".join(p + "\n" for p in sample))
    _w(os.path.join(a.out, "held.jsonl"), _jl(held))
    _w(os.path.join(a.out, "stated_counts.json"), json.dumps(sc, indent=1, ensure_ascii=False))
    _w(os.path.join(a.out, "stats.jsonl"), _jl(stats))
    bundle = {
        "job": "glc-p5-jp", "branch": "glc-p5-jp", "stage": "B1d" if a.native else "B1c2", "commit": head,
        "harness_commit": a.harness, "ids": IDS, **ids.SOURCE, "pin": V.PIN, "history": a.record_history or a.history,
        "eligible": {"path": rec("eligible.txt"), "n": len(emit), "sha256": list_hash(emit)},
        "held": {"path": rec("held.jsonl"), "n": len(held)},
        "sample": {"seed": SEED, "n": len(sample), "path": rec("sample.txt"), "sha256": list_hash(sample),
                   "rule": "lowest sha256(seed NUL path), listed in path order (same draw as B1)"},
        "trees": {"path": rec("trees"), "digest": L.digest(), "rows": {t: len(r) for t, r in sorted(L.tables.items())}},
        "keys": keys,
        "counts": {"stated": sc["stated"], "trees": sc["trees"], "detail": rec("stated_counts.json"),
                   "no_stated_count_by_role": sc["no_stated_count_by_role"]},
        "self_check": self_check, "self_check_bad": bad,
        "replay": "cd <clone at commit> && git archive %s compiler/tests/glcv | tar -x && nice -n 10 "
                  "/data/lint/venv/bin/python -m compiler.frontends.jp_git.b1 --canonical --out <dir>; "
                  "check: python -m compiler.frontends.jp_git.b1check <dir>/trees compiler/tests <dir>/registry.jsonl <dir>/crosswalk.jsonl" % a.harness,
        "seconds": round(time.time() - t0, 1), "built": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "note": "self_check and persisted_recompute are the builder's own computation, not a verdict",
    }
    if a.native:
        bundle = native_bundle(a, bundle, files, L, rows, emit, sample, head, rec)
    _w(os.path.join(a.out, "bundle.json"), json.dumps(bundle, indent=1, ensure_ascii=False, default=str))
    print(json.dumps({k: bundle.get(k, bundle.get("detail", {}).get(k)) for k in ("commit", "keys", "self_check_bad")},
                     default=str)[:3500])
    return 0


def native_bundle(a, detail, files, L, stated_rows, emit, sample, head, rec):
    """The B1 harness's bundle (glcv.baseline FIELDS): flat fields, the eligible and sampled ids
    inline, the store folder "trees", and a source map with one row per tree: the source id (path
    in the corpus), the tree, the source hash, the held copy of the source bytes (src/<path>,
    absolute), and the stated provision count (README row of an article file, else none)."""
    sha_of = {p: hashlib.sha256(d).hexdigest() for p, d in files}
    for p, d in files:
        dst = os.path.join(a.out, "src", p)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst + ".tmp", "wb") as f:
            f.write(d)
        os.replace(dst + ".tmp", dst)
    stated = {r["tree_id"]: r["count"] for r in stated_rows}
    smap = []
    for t in sorted(L.rows("tree"), key=lambda t: t["build_spec"]["digests"]["file"]):
        p = t["build_spec"]["digests"]["file"]
        smap.append({"id": p, "tree_id": t["tree_id"], "source_sha256": sha_of[p],
                     "path": os.path.abspath(rec("src", p)), "shard": "trees",
                     "stated_provisions": stated.get(t["tree_id"]), "count_kind": "provision"})
    _w(os.path.join(a.out, "source_map.jsonl"), _jl(smap))
    return {"branch": "glc-p5-jp", "commit": head, "harness": a.harness, "identity": IDS["glc-core-id"],
            "eligible": list(emit), "seed": SEED, "sample": list(sample), "store": ["trees"],
            "source_map": "source_map.jsonl", "rerun": "rerun",
            "sample_rule": "random.Random(seed).sample(eligible, %d), listed in path order" % N,
            "detail": detail}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--history", default=HISTORY)
    ap.add_argument("--harness", default=HARNESS)
    ap.add_argument("--record-out", default=None, help="the published folder named in bundle.json "
                    "when the bundle is built elsewhere and copied there (default: --out)")
    ap.add_argument("--record-history", default=None)
    ap.add_argument("--ids-pin", default=IDS["glc-core-id"], help="load compiler/ids as committed at "
                    "this commit of IDS_REPO (git archive); 'tree' for the working copy")
    ap.add_argument("--canonical", action="store_true", help="B1c: identity-contract keys persisted in the rows")
    ap.add_argument("--native", action="store_true", help="B1d: --canonical written as the B1 harness's "
                    "bundle (glcv.baseline): seeded random draw, source map, held sources, rerun store")
    a = ap.parse_args(argv)
    a.ids_pin = None if a.ids_pin == "tree" else a.ids_pin
    if a.native:
        a.canonical = True
        if a.out == OUT:
            a.out = OUT_D
        if a.harness == HARNESS:
            a.harness = HARNESS_D
    if a.canonical and a.out == OUT:
        a.out = OUT_C
    a.out = os.path.abspath(a.out)
    rec = lambda *p: os.path.join(a.record_out or a.out, *p)
    t0 = time.time()
    os.makedirs(a.out, exist_ok=True)
    tree = ls_tree(a.history)
    rb = cat_blobs([o for p, o in tree if p.endswith("/README.md")], a.history)
    laws, golds = listings(tree, rb)
    emit, held = eligible(tree, laws)
    sample = draw_native(emit) if a.native else draw(emit)
    oid = dict(tree)
    data = cat_blobs([oid[p] for p in sample], a.history)
    files = [(p, data[oid[p]]) for p in sample]
    if a.canonical:
        return main_canonical(a, files, golds, laws, emit, held, sample, t0, rec)
    b, stats = build(files, golds, laws)
    rows, sc = stated_counts(b, golds)
    b.tables["stated_count"] = rows
    trees = os.path.join(a.out, "trees")
    b.save(trees)
    b2, _ = build(files, golds, laws)
    b2.tables["stated_count"] = rows
    from glcv.checks import run_all
    from glcv import accept
    L = RB.Bundle.load(trees)
    res = run_all(L)
    res = res[0] if isinstance(res, tuple) else res
    self_check = {r["check"]: [r["num"], r["den"], bool(r["ok"])] for r in res}
    bad = {r["check"]: [str(x)[:160] for x in (r["examples"] or [])[:3]] for r in res if not r["ok"]}
    ids = _ids()
    k1, k2 = bind_keys(L, ids), bind_keys(b2, ids)
    keys = {"trees": len(k1.tree), "nodes": len(k1.node), "errors": k1.errors, "counts": k1.counts,
            "rerun_tree_keys_equal": k1.tree == k2.tree, "rerun_node_keys_equal": k1.node == k2.node,
            "rerun_bundle_digest_equal": b2.digest() == L.digest()}
    links = canonical_links(L, k1)
    rc = recompute(ids, links)
    keys["recomputed"] = rc
    path_of = {t["tree_id"]: t["build_spec"]["digests"]["file"] for t in L.rows("tree")}
    tk = [{"tree_id": tid, "file": path_of.get(tid), **v} for tid, v in sorted(k1.tree.items())]
    _w(os.path.join(a.out, "keys.jsonl"), _jl(links))
    _w(os.path.join(a.out, "tree_keys.jsonl"), _jl(tk))
    pl = accept.planted_row(L, None, scope="live")
    _w(os.path.join(a.out, "eligible.txt"), "".join(p + "\n" for p in emit))
    _w(os.path.join(a.out, "sample.txt"), "".join(p + "\n" for p in sample))
    _w(os.path.join(a.out, "held.jsonl"), _jl(held))
    _w(os.path.join(a.out, "stated_counts.json"), json.dumps(sc, indent=1, ensure_ascii=False))
    _w(os.path.join(a.out, "stats.jsonl"), _jl(stats))
    bundle = {
        "job": "glc-p5-jp", "branch": "glc-p5-jp", "stage": "B1",
        "commit": git_head(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))),
        "harness_commit": a.harness, "ids": IDS, "pin": V.PIN, "history": a.record_history or a.history,
        "expression": RB.EXPRESSION,
        "eligible": {"path": rec("eligible.txt"), "n": len(emit), "sha256": list_hash(emit),
                     "rule": "files at the pin (git ls-tree) that run_bundle.route_of routes emit: in a law folder whose README.md names a law id, not README.md or order.txt, not a tax act"},
        "held": {"path": rec("held.jsonl"), "n": len(held), "total_files": len(tree)},
        "sample": {"seed": SEED, "n": len(sample), "path": rec("sample.txt"),
                   "sha256": list_hash(sample), "rule": "lowest sha256(seed NUL path), listed in path order"},
        "trees": {"path": rec("trees"), "digest": L.digest(), "rows": {t: len(r) for t, r in sorted(L.tables.items())}},
        "keys": {"path": rec("keys.jsonl"), "tree_keys": rec("tree_keys.jsonl"), **keys},
        "counts": {"stated": sc["stated"], "trees": sc["trees"], "ratio": round(sc["stated"] / max(1, sc["trees"]), 5),
                   "basis": "act README table: one row per article file (art-*.md) = one provision stated; a range file art-N-to-M.md is the publisher's one row for a run of deleted articles",
                   "no_stated_count_by_role": sc["no_stated_count_by_role"],
                   "note": "supplementary provisions, annexes, title, contents, enacting words, main text and preamble files state no provision count in the source; they are the listed exceptions, not parse faults",
                   "detail": rec("stated_counts.json")},
        "planted": {k: pl.get(k) for k in ("status", "value", "den", "measured_on", "not_rejected", "inapplicable")
                    if k in pl} if isinstance(pl, dict) else str(pl),
        "self_check": self_check, "self_check_bad": bad,
        "replay": "cd <clone at commit> && git archive %s compiler/tests/glcv | tar -x && nice -n 10 "
                  "/data/lint/venv/bin/python -m compiler.frontends.jp_git.b1 --out <dir>" % a.harness,
        "seconds": round(time.time() - t0, 1), "built": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "note": "self_check is the builder's own computation, not a verdict",
    }
    _w(os.path.join(a.out, "bundle.json"), json.dumps(bundle, indent=1, ensure_ascii=False, default=str))
    print(json.dumps({k: bundle[k] for k in ("commit", "eligible", "sample", "keys", "counts", "planted", "self_check")},
                     default=str)[:3500])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
