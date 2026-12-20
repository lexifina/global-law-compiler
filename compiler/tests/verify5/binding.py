"""Bind a rerun to the sample's unique, parentless, core-addressed roots."""
from collections import Counter, defaultdict


def root_errors(expected, rerun, nodes, node_key):
    def roots(rows):
        index = defaultdict(list)
        for row in rows:
            index[row['tree_id']].append(row['root_key'])
        return index

    before, after = roots(expected), roots(rerun)
    parents = defaultdict(list)
    frequency = Counter()
    for n in nodes:
        frequency[n['node_key']] += 1
        if n.get('parent_key') is None:
            parents[n['tree_id']].append(n['node_key'])
    errors = []
    for tid in sorted(set(before) | set(after) | set(parents)):
        key = node_key(tid, [])
        if not (before[tid] == after[tid] == parents[tid] == [key] and frequency[key] == 1):
            errors.append(tid)
    return errors
