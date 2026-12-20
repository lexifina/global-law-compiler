"""Look up actual byte owners of manually confirmed operative marks in one text.

Advisory only. Feed strictly increasing (start, end) byte pairs for complete
marks after checking the source, numbering series, quotes and contents. Run
per reading position: if one text is bound several times restrict the walk to
the actual member's subtree. Don't count equal offsets as the test of ownership.
"""
from typing import NamedTuple


class Hit(NamedTuple):
    start: int
    stop: int
    key: str | None
    kind: str | None
    exact: bool


def trace(ix, tree, tx, marks, member=None):
    data = ix.text_bytes(tx)
    nodes = ix.tree_nodes.get(tree)
    if not nodes or not data or not marks or ix.dup_keys:
        raise ValueError('missing or ambiguous evidence')
    if member is not None:
        if member not in {n['node_key'] for n in nodes}:
            raise ValueError('member not in tree')
        nodes = [ix.by_key[member]]
        seen = set()
        for n in nodes:
            k = n['node_key']
            if k in seen or n['tree_id'] != tree:
                raise ValueError('invalid member tree')
            seen.add(k)
            nodes.extend(ix.children.get(k, ()))
    ranges = [(s, e, n) for n in nodes for t, s, e in ix.own_pieces(n) if t == tx]
    if not ranges:
        raise ValueError('text not accounted for')
    hits, last = [], 0
    for a, z in marks:
        if not last <= a < z <= len(data) or not data[a:z].decode().strip():
            raise ValueError('invalid byte range')
        last = z
        overlaps = [(s, e, n) for s, e, n in ranges if a < e and s < z]
        if len(overlaps) != len({(s, e, n['node_key']) for s, e, n in overlaps}):
            raise ValueError('duplicate piece')
        overlaps.sort(key=lambda r:r[:2])
        if any(i[1] > j[0] for i,j in zip(overlaps, overlaps[1:])):
            raise ValueError('ambiguous owner')
        full = [n for s, e, n in overlaps if s <= a and z <= e]
        if not full:
            hits.append(Hit(a, z, None, None, False))
            continue
        n, = full
        exact = any(t == tx and s == a for t,s,_ in ix.extent(n))
        hits.append(Hit(a, z, n['node_key'], n['kind'], exact))
    if not hits:
        raise ValueError('no marks')
    return hits
