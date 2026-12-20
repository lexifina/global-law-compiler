"""Audit displacements, not alias links, from span_owners.transitions."""
from collections import defaultdict


def paths(edges):
    """Partition replacements into maximal runs inside one tree pair.

    For each (old tree, new tree, sequence), adjacent tokens p, q denote
    old p's slot occupied by new q. Never collapse a run to its endpoints:
    the second edge would start at *old* q. A closed run ends at its
    first token and represents a permutation, not a lineage cycle.
    """
    groups = defaultdict(lambda: ({}, set()))
    for a, b, p, q in edges:
        if q is None:
            continue
        after, targets = groups[a, b]
        if not a or not b or not p or not q or p == q or p in after or q in targets:
            raise ValueError('expected unique, nontrivial slot assignments')
        after[p] = q
        targets.add(q)
    for (a, b), (after, targets) in sorted(groups.items()):
        # Start with every open path. The rest are disjoint permutations;
        # start each on its lexical minimum token for stable evidence.
        for p in sorted(after.keys() - targets) + sorted(after):
            if p not in after:
                continue
            run = [p]
            while run[-1] in after:
                run.append(after.pop(run[-1]))
            yield a, b, tuple(run)
