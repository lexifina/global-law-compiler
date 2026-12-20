"""Opt-in diagnostic on one emitted tree, not a verifier or a key generator."""
from collections.abc import Callable, Iterable, Mapping


def check_tree(tree_id: str, root_key: str, rows: Iterable[Mapping],
               core_node_key: Callable[[str, tuple[int, ...]], str]) -> int:
    """Count rows checked or raise ValueError. Supply the independently pinned
    compiler.ids.keys.node_key, never the adapter wrapper. Use the emitted tree
    ID and root pointer, all its node rows, and a root row with ord=1. This
    probes occurrence mapping only: check tree derivation and rerun separately.
    """
    def text(value):
        return type(value) is str and bool(value)

    if not text(tree_id) or not text(root_key):
        raise ValueError('missing tree or root')
    children = {}
    seen = set()
    for row in rows:
        if not isinstance(row, Mapping) or row.get('tree_id') != tree_id or 'parent_key' not in row:
            raise ValueError('expected a complete row of this tree')
        key, parent, ordinal = row.get('node_key'), row['parent_key'], row.get('ord')
        if not text(key) or key in seen or (parent is not None and not text(parent)):
            raise ValueError('missing or duplicate key, or invalid parent')
        if type(ordinal) is not int or ordinal < 1:
            raise ValueError('invalid ordinal')
        seen.add(key)
        siblings = children.setdefault(parent, {})
        if ordinal in siblings:
            raise ValueError('duplicate sibling ordinal')
        siblings[ordinal] = key
    if children.get(None) != {1: root_key}:
        raise ValueError('missing or inconsistent root')

    # Unique keys and one parent per row imply no cycle can be reached
    # from the root. A detached component leaves the count short.
    stack = [(root_key, ())]
    count = 0
    while stack:
        key, path = stack.pop()
        if core_node_key(tree_id, path) != key:
            raise ValueError(f'occurrence mismatch at path {path}')
        count += 1
        for ordinal, child in children.get(key, {}).items():
            stack.append((child, path + (ordinal,)))
    if count != len(seen):
        raise ValueError('unreachable rows')
    return count
