"""Member map replay: each source member (reading position, its acquisition and raw bytes) of an act is
bound to its nodes exactly once (review ruling 16 Dec 03:26Z under B1.2/.3/.5).

The member map is written beside each shard (member_map.jsonl, one row per reading position). This module
replays it against an independent inventory, the act folder's files in reading order with their hashes,
and the tree's nodes and text blobs. It is evidence for the verifier's direct per-member replay; it is
not a gate exception and changes no shared check or schema."""
from __future__ import annotations

import hashlib


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def replay(rows, inventory, nodes, blobs, text_of=None):
    """rows: member map rows of one act; inventory: [(position, path, raw bytes)] listed independently;
    nodes: the tree's node rows; blobs: {text_sha256: bytes}. -> list of failures (empty when bound)."""
    bad = []
    by_pos = {}
    for r in rows:
        if r["position"] in by_pos:
            bad.append(("map_position_repeated", r["position"]))
        by_pos[r["position"]] = r
    inv = {p: (path, raw) for p, path, raw in inventory}
    if sorted(by_pos) != sorted(inv):
        bad.append(("members_differ", sorted(set(by_pos) ^ set(inv))))
    paths = [r["path"] for r in rows]
    if len(set(paths)) != len(paths):
        bad.append(("path_reused", sorted({p for p in paths if paths.count(p) > 1})))
    seen_th = {}
    for p in sorted(set(by_pos) & set(inv)):
        r, (path, raw) = by_pos[p], inv[p]
        if r["path"] != path or r["source_sha256"] != _sha(raw):
            bad.append(("source_differs", p))
        if r.get("read"):
            dup = seen_th.get(r["text_sha256"], 0)
            if r.get("duplicate_index") != dup:
                bad.append(("duplicate_index", p))
            seen_th[r["text_sha256"]] = dup + 1
    root = next((n for n in nodes if n.get("parent_key") is None), None)
    kids = {n.get("parent_key") for n in nodes}
    owner = {}
    for n in nodes:
        if n is root:
            continue
        m = (n.get("ext") or {}).get("member")
        if m not in by_pos:
            bad.append(("foreign_member", n["node_key"], m))
            continue
        if n["node_key"] in owner:
            bad.append(("node_reused", n["node_key"]))
        owner[n["node_key"]] = m
    for r in rows:
        keys = r.get("node_keys") or []
        if any(owner.get(k) != r["position"] for k in keys) or \
                sorted(keys) != sorted(k for k, m in owner.items() if m == r["position"]):
            bad.append(("node_keys_differ", r["position"]))
        if not r.get("read"):
            if keys:
                bad.append(("unread_member_bound", r["position"]))
            continue
        A = blobs.get(r["text_sha256"])
        if A is None or _sha(A) != r["text_sha256"]:
            bad.append(("text_missing", r["position"]))
            continue
        pos = r["position"]
        dup = [(n.get("ext") or {}).get("dup_of") for n in nodes
               if n is not root and owner.get(n["node_key"]) == pos and (n.get("ext") or {}).get("dup_of")]
        if dup:                                   # a repeated text: read through the first occurrence
            pos = owner.get(dup[0])
            if pos is None or by_pos.get(pos, {}).get("text_sha256") != r["text_sha256"]:
                bad.append(("dup_of_differs", r["position"]))
                continue
        leaves = sorted((sg[1], sg[2], sg[0]) for n in nodes
                        if n is not root and owner.get(n["node_key"]) == pos
                        and not (n.get("ext") or {}).get("dup_of")
                        for sg in (n["segments"][:1] if n["node_key"] not in kids
                                   else [x for x in n["segments"] if x[3] is not None]))
        if any(t != r["text_sha256"] for _, _, t in leaves):
            bad.append(("leaf_text_differs", r["position"]))
        at = 0
        for s, e, _ in leaves:
            if s < at:
                bad.append(("overlap", r["position"], s))
            elif A[at:s].strip():
                bad.append(("gap", r["position"], at, s))
            at = max(at, e)
        if at > len(A) or A[at:].strip():
            bad.append(("gap", r["position"], at, len(A)))
        if not leaves and A.strip():
            bad.append(("missing", r["position"]))
    if root is not None:
        ms = (root.get("ext") or {}).get("members") or []
        if ms != [r["position"] for r in sorted(rows, key=lambda x: x["position"]) if r.get("read")]:
            bad.append(("root_members_differ", ms))
    return bad


def same_binding(rows_a, rows_b):
    """Two runs bind the same way: equal positions, raw hashes, duplicate indexes and node keys."""
    f = lambda rows: sorted((r["position"], r["path"], r["source_sha256"], r.get("text_sha256"),
                             r.get("duplicate_index"), tuple(r.get("node_keys") or ())) for r in rows)
    return f(rows_a) == f(rows_b)
