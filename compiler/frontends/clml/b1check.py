"""Recompute every key of one built bundle with the pinned identity core (compiler/ids) and
compare it with the stored value. Usage: python -m compiler.frontends.clml.b1check BUNDLE HARNESS_DIR
HARNESS_DIR holds glcv (its bundle reader and index give own words and ord paths independently
of the adapter). Prints one JSON line: checked and mismatched counts per key kind, examples."""
import json, sys
from compiler.ids import keys as K
from . import adapter


def main(bundle, harness):
    sys.path.insert(0, harness)
    from glcv.bundle import Bundle
    from glcv import checks
    from glcv.accept import Corpus
    b = Bundle.load(bundle)
    _, ix = checks.run_all(b, Corpus())
    T = b.tables
    n = {}; bad = {}
    def chk(kind, got, want, ex):
        n[kind] = n.get(kind, 0) + 1
        if got != want:
            bad.setdefault(kind, []).append(ex)
    rend = {r["rendition_id"]: r for r in T["rendition"]}
    for a in T["acquisition"]:
        if a.get("commit"):
            w = K.acquisition_key(a["source_sha256"], a["holding"], a["path"], "commit", a["commit"])
        elif a.get("retrieved_at"):
            w = K.acquisition_key(a["source_sha256"], a["holding"], a["path"], "retrieved_at", a["retrieved_at"])
        else:
            w = None
        chk("acquisition", a["acquisition_id"], w, a["acquisition_id"])
    for r in T["rendition"]:
        chk("rendition", r["rendition_id"],
            K.rendition_key(r["expression"], r["format"], [tuple(c) for c in r["components"]]), r["rendition_id"])
    for t in T["tree"]:
        d = t["build_spec"]["digests"]
        spec = {k: d[k] for k in ("schema", "adapter", "rules", "labels")}
        r = rend[t["rendition"]]
        chk("tree", t["tree_id"], K.tree_key(t["work"], t["build_spec"]["expression"], t["rendition"], spec), t["tree_id"])
        chk("tree_rendition_work", (r["work"], r["expression"]), (t["work"], t["build_spec"]["expression"]), t["tree_id"])
    for x in ix.nodes:
        p = ix.ord_path(x)
        path = list(p[1:])               # the root's own ord is not part of an occurrence path
        chk("node", x["node_key"], K.node_key(x["tree_id"], path), x["node_key"])
        if not x.get("parent_key"):
            chk("root", x["node_key"], ix.trees[x["tree_id"]]["root_key"], x["tree_id"])
        chk("content", x["content_key"], K.content_key(ix.own_words(x)), x["node_key"])
        kids = ix.children.get(x["node_key"], [])
        unread = x.get("quality") in ("unread", "span_only") or x.get("kind") in ("formula", "figure", "unparsed")
        chk("subtree", x["subtree_key"],
            K.subtree_key(x["content_key"], x["kind"], [(c["kind"], c["subtree_key"]) for c in kids], not_read=unread),
            x["node_key"])
    keyset = [x["node_key"] for x in ix.nodes]
    import os
    pinned = os.path.join(os.path.dirname(K.__file__), "PINNED")
    out = {"bundle": bundle, "identity": open(pinned).read().strip() if os.path.exists(pinned) else None,
           "checked": n, "mismatched": {k: len(v) for k, v in bad.items()},
           "examples": {k: v[:3] for k, v in bad.items()},
           "node_keys_distinct": len(set(keyset)) == len(keyset), "nodes": len(keyset)}
    print(json.dumps(out, sort_keys=True))
    return 1 if bad or not out["node_keys_distinct"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
