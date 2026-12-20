"""Build the Estonian bundle at the PIN: one tree per provision file.

Reads the provision files of the held repository at the PIN (git cat-file --batch over
/data/lint/ast-inputs/estonia-law.git), emits rows with adapter.emit, adds the content and
subtree keys, saves the bundle to the build store's scratch area and runs the harness as a
self-test (a self-test, not the acceptance verdict)."""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
sys.path.insert(0, os.path.join(ROOT, "compiler", "frontends"))
from glcv import keys                      # reference key functions until compiler/ids lands
from glcv.bundle import Bundle
from glcv.checks import Index
from ee_git import adapter
from ee_git import versions as V
from ee_git import ownership

HISTORY = os.environ.get("GLC_EE_HISTORY", "/data/lint/ast-inputs/estonia-law.git")
OUT = "/data/lint/ast-store/_scratch/p2-ee"
EXPRESSION = "x:ee:pin:" + V.PIN[:12]


def finish(b):
    ix = Index(b)
    for n in ix.nodes:
        n["content_key"] = keys.content_key(ix.own_words(n))

    def sk(n):
        ch = ix.children.get(n["node_key"], [])
        parts = [(c["kind"], c["ord"], sk(c)) for c in ch]
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        n["subtree_key"] = keys.subtree_key(n["content_key"], unread, parts)
        return n["subtree_key"]
    for t in b.rows("tree"):
        sk(ix.by_key[t["root_key"]])
    return b


def pin_files(history=HISTORY, pin=V.PIN):
    """(path, bytes) of every provision file at the PIN, in path order."""
    ls = subprocess.run(["git", "-C", history, "ls-tree", "-r", pin, "--", "seadused", "ps"],
                        capture_output=True, check=True, timeout=600).stdout.decode("utf-8")
    rows = []
    for line in ls.splitlines():
        meta, path = line.split("\t", 1)
        if meta.split()[1] == "blob" and V.is_provision(path):
            rows.append((meta.split()[2], path))
    rows.sort(key=lambda r: r[1])
    inp = "".join(s + "\n" for s, _ in rows).encode()
    raw = subprocess.run(["git", "-C", history, "cat-file", "--batch"], input=inp,
                         capture_output=True, check=True, timeout=1800).stdout
    i, out = 0, []
    for s, path in rows:
        nl = raw.index(b"\n", i)
        hs, typ, n = raw[i:nl].split()
        assert hs.decode() == s and typ == b"blob"
        n = int(n)
        out.append((path, raw[nl + 1:nl + 1 + n]))
        i = nl + 1 + n + 1
    return out


def build(files, run, commit=V.PIN, expression=EXPRESSION, guard=None, parser=None):
    """guard(path, bytes) -> (route, info) runs before parsing (ownership.default_guard when
    None); only route "emit" reaches adapter.emit. The other files are listed in the manifest
    (routing: path, sha256, route, info) as evidence and are not parsed."""
    guard = guard or ownership.default_guard
    parser = parser or adapter.PARSER
    out, stats, routed = {}, [], []
    for path, data in files:
        route, info = guard(path, data)
        if route != "emit":
            assert route in ("profile", "quarantine", "held"), route
            routed.append({"path": path, "sha256": adapter.sha(data), "route": route, "info": info})
            continue
        tid, st = adapter.emit(out, path, data, keys, run, expression, commit=commit, parser=parser)
        st["tree_id"] = tid
        if info:
            st["ownership"] = info
        stats.append(st)
    out.pop("_seen", None)
    blobs = out.pop("_blobs", {})
    man = {"key_spec": keys.REF_SPEC, "releasable": False, "run": run, "parser": parser,
           "implementation": adapter.IMPL, "pin": commit, "expression": expression,
           "inventory": [s["source_sha256"] for s in out.get("source", [])],
           "routing": sorted(routed, key=lambda r: r["path"]),
           "ownership": getattr(guard, "map_sha256", None) and {"map_sha256": guard.map_sha256,
                                                                "signed_off_by": guard.signed_off_by},
           "index_act": "not emitted: /data/lint/index/ee is the legacy layout (9,260 act ids), "
                        "not the held repository's act folders"}
    return finish(Bundle(manifest=man, tables=out, blobs=blobs)), stats


def stats_rows(b, stats):
    """One row per emitted tree, joined on tree_id (FLAG-70173): the adapter's per-file facts
    plus node and provision counts and the source and replay checks read back from the tables."""
    nodes, provs = {}, {}
    for n in b.rows("node"):
        nodes[n["tree_id"]] = nodes.get(n["tree_id"], 0) + 1
        if n["kind"] == "provision":
            provs[n["tree_id"]] = provs.get(n["tree_id"], 0) + 1
    rend = {r["rendition_id"]: r for r in b.rows("rendition")}
    text = {r["text_sha256"]: r for r in b.rows("text")}
    tree = {r["tree_id"]: r for r in b.rows("tree")}
    src = {r["source_sha256"] for r in b.rows("source")}
    rows = []
    for s in stats:
        t = s["tree_id"]
        r = {"id": s["path"], "tree_id": t, "act": s["act"], "state": s["state"],
             "label_key": s["label_key"], "label_from": s["label_from"],
             "nodes": nodes.get(t, 0), "provisions": provs.get(t, 0)}
        if "ownership" in s:
            r["ownership"] = s["ownership"]
        tx = text.get((rend.get((tree.get(t) or {}).get("rendition")) or {}).get("text"))
        r["source_sha256"] = tx and tx["source_sha256"]
        r["sha_ok"] = bool(tx) and tx["source_sha256"] in src and tx["source_sha256"] in b.blobs
        rows.append(r)
    return sorted(rows, key=lambda r: r["tree_id"])


def write_stats(path, rows):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n")
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--run", default="run-p2-ee-dev")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--ownership-map", help="verified partition (jsonl); without it tax folders are held")
    ap.add_argument("--ownership-sha256")
    ap.add_argument("--parser", help="parser revision label (default adapter.PARSER); a changed label "
                                     "gives the parser-change rebuild for the key retention check")
    ap.add_argument("--signed-off", help="reference of the partition's sign-off")
    ap.add_argument("--upstream-sha", help="json {upstream_file: source sha256} copied from the tax trees "
                                           "(ownership.upstream_sha); enables the byte rule for excerpts")
    a = ap.parse_args()
    t0 = time.time()
    files = pin_files()
    guard = None
    if a.ownership_map:
        guard = ownership.Partition.load(a.ownership_map, a.ownership_sha256,
                                         ownership.pin_versions(HISTORY, V.PIN, V.TAX), a.signed_off,
                                         json.load(open(a.upstream_sha)) if a.upstream_sha else None)
    b, stats = build(files, a.run, guard=guard, parser=a.parser)
    b.save(a.out)
    write_stats(os.path.join(a.out, "stats.jsonl"), stats_rows(b, stats))
    rep = {"files": len(files), "rows": {t: len(r) for t, r in sorted(b.tables.items())},
           "blobs": len(b.blobs), "digest": b.digest(), "seconds": round(time.time() - t0, 1)}
    st = {}
    for s in stats:
        st[s["state"]] = st.get(s["state"], 0) + 1
    rep["text_state"] = st
    rt = {"emit": len(stats)}
    for r in b.manifest["routing"]:
        rt[r["route"]] = rt.get(r["route"], 0) + 1
    rep["routes"] = rt
    rep["routes_disjoint_total"] = sum(rt.values()) == len(files)
    if a.check:
        from glcv.checks import run_all
        res = run_all(Bundle.load(a.out))
        res = res[0] if isinstance(res, tuple) else res
        rep["self_test"] = {r["check"]: [r["num"], r["den"], bool(r["ok"])] for r in res}
        rep["self_test_bad"] = {r["check"]: [str(x)[:160] for x in (r["examples"] or [])[:3]] for r in res if not r["ok"]}
        rep["reload_digest_equal"] = Bundle.load(a.out).digest() == rep["digest"]
    print(json.dumps(rep, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
