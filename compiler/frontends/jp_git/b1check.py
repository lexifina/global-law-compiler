"""Recompute every persisted key of one built B1c bundle with the pinned identity core
(compiler/ids) and compare it with the stored value. Usage:
python -m compiler.frontends.jp_git.b1check BUNDLE_TREES HARNESS_DIR [REGISTRY_JSONL]
HARNESS_DIR holds glcv: its bundle reader and index give own words and ord paths independently
of the adapter. Prints one JSON line: checked and mismatched counts per key kind, examples."""
import json
import os
import sys

from compiler.ids import canon as C
from compiler.ids import keys as K


def main(bundle, harness, registry=None, crosswalk=None):
    sys.path.insert(0, harness)
    from glcv.bundle import Bundle
    from glcv import checks
    b = Bundle.load(bundle)
    ix = checks.Index(b)
    T = b.tables
    n, bad = {}, {}

    def chk(kind, got, want, ex):
        n[kind] = n.get(kind, 0) + 1
        if got != want:
            bad.setdefault(kind, []).append(ex)
    rend = {r["rendition_id"]: r for r in T["rendition"]}
    for a in T["acquisition"]:
        chk("acquisition", a["acquisition_id"],
            K.acquisition_key(a["source_sha256"], a["holding"], a["path"], "commit", a["commit"]), a["path"])
    for r in T["rendition"]:
        chk("rendition", r["rendition_id"],
            K.rendition_key(r["expression"], r["format"], [tuple(c) for c in r["components"]]), r["rendition_id"])
    for t in T["tree"]:
        d = t["build_spec"]["digests"]
        spec = {k: d[k] for k in ("schema", "adapter", "rules", "labels")}
        r = rend[t["rendition"]]
        chk("tree", t["tree_id"], K.tree_key(t["work"], t["build_spec"]["expression"], t["rendition"], spec), d["file"])
        chk("tree_rendition_work", (r["work"], r["expression"]), (t["work"], t["build_spec"]["expression"]), d["file"])
        chk("minted_wx", (C.is_minted(t["work"], "work"), C.is_minted(t["build_spec"]["expression"], "expression")),
            (True, True), d["file"])
    for x in ix.nodes:
        path = list(ix.ord_path(x)[1:])      # the root's own ord is not part of an occurrence path
        chk("node", x["node_key"], K.node_key(x["tree_id"], path), x["node_key"])
        if not x.get("parent_key"):
            chk("root", x["node_key"], ix.trees[x["tree_id"]]["root_key"], x["tree_id"])
        chk("content", x["content_key"], K.content_key(ix.own_words(x)), x["node_key"])
        kids = ix.children.get(x["node_key"], [])
        unread = x.get("quality") in ("unread", "span_only") or x.get("kind") in ("formula", "figure", "unparsed")
        chk("subtree", x["subtree_key"],
            K.subtree_key(x["content_key"], x["kind"], [(c["kind"], c["subtree_key"]) for c in kids], not_read=unread),
            x["node_key"])
        if x.get("parent_key"):
            p = ix.by_key[x["parent_key"]]
            chk("link_parent_same_tree", p["tree_id"], x["tree_id"], x["node_key"])
    R = None
    if registry:                         # strict read: canonical rows replaying as one chain
        from compiler.ids import registry as RG
        with open(registry, "rb") as f:
            R = RG.from_blob(f.read())
    kind_of = (lambda k: R.kind_of(k)) if R is not None else (lambda k: None)
    provs = [x for x in ix.nodes if x["kind"] == "provision"]
    for x in provs:
        chk("pexpr_shape", C.is_key(x.get("expression_key"), "pexpr"), True, x["node_key"])
        pk = x.get("provision_key")
        chk("provision_minted", bool(pk and C.is_minted(pk, "provision")), True, x["node_key"])
        if pk and R is not None:
            chk("provision_in_registry", kind_of(pk), "provision", pk)
    if R is not None:
        for t in T["tree"]:
            chk("wx_in_registry", (kind_of(t["work"]), kind_of(t["build_spec"]["expression"])),
                ("work", "expression"), t["tree_id"])
    W = None
    if crosswalk and R is not None:      # every provision row has its crosswalk row (same node, key, words)
        from compiler.ids import crosswalk as CW
        with open(crosswalk, "rb") as f:
            W = CW.Crosswalk.from_blobs(R, b"", f.read())
        occ = {r["new_occurrence"]: r for r in W.occurrences if r["new_occurrence"]}
        for x in provs:
            r = occ.get(x["node_key"], {})
            chk("crosswalk_row", (r.get("provision_key"), r.get("pexpr"), r.get("address")),
                (x.get("provision_key"), x.get("expression_key"), x["ext"].get("provision_candidate")), x["node_key"])
    pks = [x["provision_key"] for x in provs if x.get("provision_key")]
    keyset = [x["node_key"] for x in ix.nodes]
    pinned = os.path.join(os.path.dirname(K.__file__), "PINNED")
    out = {"bundle": bundle, "identity": open(pinned).read().strip() if os.path.exists(pinned) else None,
           "checked": n, "mismatched": {k: len(v) for k, v in bad.items()},
           "examples": {k: v[:3] for k, v in bad.items()},
           "node_keys_distinct": len(set(keyset)) == len(keyset), "nodes": len(keyset),
           "trees_distinct": len({t["tree_id"] for t in T["tree"]}) == len(T["tree"]),
           "provision_keys_distinct": len(set(pks)) == len(pks), "provisions": len(provs), "minted_p": len(pks),
           "registry_rows": None if R is None else len(R.rows),
           "crosswalk_rows": None if W is None else len(W.occurrences),
           "registry_head": None if R is None else R.head()}
    print(json.dumps(out, sort_keys=True, ensure_ascii=False))
    ok = not bad and out["node_keys_distinct"] and out["trees_distinct"] and out["provision_keys_distinct"]
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:5]))
