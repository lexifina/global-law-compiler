"""Recompute every node row of a shard from the core (FLAG-70212).

n = keys.node_key(t, root-relative ord path; root path []), b = keys.subtree_key(c, kind, read state,
ordered (kind, b) of the children), and every parent/child link in both directions. Prints one JSON line
per shard; exit 1 if any row does not recompute."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path[:0] = [ROOT]
from compiler.ids import keys as K  # noqa: E402


def check(sd):
    nodes = [json.loads(l) for l in open(os.path.join(sd, "tables", "node.jsonl"))]
    by = {n["node_key"]: n for n in nodes}
    kids = {}
    for n in nodes:
        kids.setdefault(n["parent_key"], []).append(n)
    bad = dict(n=0, b=0, root=0, orphan=0, link=0)
    ex = []
    path = {}
    for r in kids.get(None, []):
        path[r["node_key"]] = ()
        if r["node_key"] != K.node_key(r["tree_id"], []):
            bad["root"] += 1; ex.append(r["node_key"])
    todo = list(kids.get(None, []))
    while todo:
        p = todo.pop()
        for c in kids.get(p["node_key"], []):
            if c["tree_id"] != p["tree_id"]:
                bad["link"] += 1; ex.append(c["node_key"]); continue
            path[c["node_key"]] = path[p["node_key"]] + (c["ord"],)
            todo.append(c)
    for n in nodes:
        if n["node_key"] not in path:
            bad["orphan"] += 1; ex.append(n["node_key"]); continue
        if K.node_key(n["tree_id"], list(path[n["node_key"]])) != n["node_key"]:
            bad["n"] += 1; ex.append(n["node_key"])
        ch = sorted(kids.get(n["node_key"], []), key=lambda x: x["ord"])
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        want = K.subtree_key(n["content_key"], n["kind"], [(c["kind"], c["subtree_key"]) for c in ch],
                             not_read=unread)
        if want != n["subtree_key"]:
            bad["b"] += 1; ex.append(n["node_key"])
    back = sum(1 for n in nodes if n["parent_key"] is not None and n["parent_key"] not in by)
    bad["link"] += back
    r = dict(shard=sd, nodes=len(nodes), bad=bad, ok=not any(bad.values()), examples=ex[:3])
    print(json.dumps(r))
    return r["ok"]


if __name__ == "__main__":
    sys.exit(0 if all([check(sd) for sd in sys.argv[1:]]) else 1)
