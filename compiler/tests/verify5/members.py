"""Reconcile many-source trees before applying emitted-only operational checks."""
from collections import defaultdict


def emitted_members(draw, rows, expected_holds):
    """Require an independent, exact non-emitted set. These remain B1 failures."""
    groups = defaultdict(list)
    for row in rows:
        groups[row['id']].append(row)
    if not draw or len(draw) != len(groups) or set(draw) != groups.keys():
        raise ValueError('draw and member inventory')
    held = set()
    result = []
    trees = set()
    for key in draw:
        members = groups[key]
        ids = {r['tree_id'] for r in members}
        if len(ids) != 1:
            raise ValueError('mixed emission or multiple trees')
        tree = ids.pop()
        paths = {r['path'] for r in members}
        if not all(paths) or len(paths) != len(members):
            raise ValueError('member location')
        if tree is None:
            held.add(key)
            continue
        if not tree or tree in trees:
            raise ValueError('invalid or shared tree')
        trees.add(tree)
        acqs = {r['acquisition'] for r in members}
        if not all(acqs) or len(acqs) != len(members):
            raise ValueError('member acquisition')
        result.append((key, members))
    if held != set(expected_holds):
        raise ValueError('unexpected non-emitted set')
    return result
