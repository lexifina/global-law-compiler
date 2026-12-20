"""Parser-change key retention (decisions S1, S2; compiler/IDENTITY.md "Across a rebuild").
Two builds of the same source texts that differ only in the parser: every old occurrence must be
matched to exactly one new occurrence by expression key (content_key) plus address; matched pairs
keep their provision key and expression key; occurrence keys (node_key, tree_id) may change and
are never what is compared."""
from collections import defaultdict
from .checks import Index, Result

def address(ix, n):
    """(work, expression, path of (kind, printed label or ord)) from the root: no keys in it."""
    path, cur = [], n
    while cur is not None:
        path.append((cur.get("kind"), cur.get("label_raw") or "#%s" % cur.get("ord")))
        pk = cur.get("parent_key")
        cur = ix.by_key.get(pk) if pk else None
    t = ix.trees.get(n.get("tree_id")) or {}
    if not hasattr(ix, "_rend"):
        ix._rend = {r.get("rendition_id"): r for r in ix.b.rows("rendition")}
    rend = ix._rend.get(t.get("rendition")) or {}
    bs = t.get("build_spec") or {}
    return (ix.work_of(t), bs.get("expression") or rend.get("expression"), t.get("rendition"),
            tuple(reversed(path)))

def retention(old, new):
    io, inew = Index(old), Index(new)
    idx = defaultdict(list)
    for n in inew.nodes:
        idx[(n.get("content_key"), address(inew, n))].append(n)
    bad, den, pk_den = [], 0, 0
    for n in io.nodes:
        den += 1
        m = idx.get((n.get("content_key"), address(io, n)), [])
        if len(m) != 1:
            bad.append((n.get("node_key"), "matched %d new occurrences" % len(m))); continue
        m = m[0]
        if n.get("provision_key") is not None:
            pk_den += 1
            if m.get("provision_key") != n.get("provision_key"):
                bad.append((n.get("node_key"), "provision key changed", n.get("provision_key"), m.get("provision_key")))
        if m.get("subtree_key") != n.get("subtree_key"):
            bad.append((n.get("node_key"), "subtree_key changed with unchanged words"))
    if len(inew.nodes) != len(io.nodes):
        bad.append(("count", len(io.nodes), len(inew.nodes)))
    r = Result("S1_key_retention", den - len(bad), den, bad)
    r["provision_keys_compared"] = pk_den
    r["occurrence_keys_changed"] = sum(1 for n in io.nodes if n.get("node_key") not in inew.by_key)
    return r
