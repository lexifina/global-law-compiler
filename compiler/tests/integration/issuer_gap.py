"""Compare issuance on two observations of a shard, independent of row order."""
from collections import Counter


def _index(trees, keys):
    owners = {}
    rows = {}
    for t, signature, size, count in trees:
        if t in owners or not 0 <= count <= size:
            raise ValueError("ambiguous tree or invalid count")
        owners[t] = signature, size, count
        rows[t] = Counter()
    for t, p, e in keys:
        if t not in rows:
            raise ValueError("unknown tree")
        rows[t][p, e] += 1
    for t, (_, _, count) in owners.items():
        if rows[t].total() != count:
            raise ValueError("incomplete projection")
    return owners, rows


def compare(old_trees, old_keys, new_trees, new_keys):
    """Count trees by change and citation rows by multiset difference.

    Trees: (tree ID, owner signature excluding key count, nodes, p count).
    Keys: (tree ID, provision, expression or missing marker). 'only issued'
    means zero to positive on the same signature, not proof of legal identity.
    """
    a, left = _index(old_trees, old_keys)
    b, right = _index(new_trees, new_keys)
    out = Counter()
    for t in a.keys() | b.keys():
        x, y = left.get(t, Counter()), right.get(t, Counter())
        out["kept"] += (x & y).total()
        out["lost"] += (x - y).total()
        out["gained"] += (y - x).total()
        if t not in a:
            state = "added"
        elif t not in b:
            state = "removed"
        elif a[t][:2] != b[t][:2]:
            state = "owner changed"
        elif x == y:
            state = "same"
        elif not x:
            state = "only issued"
        else:
            state = "revised"
        out[state] += 1
    return out
