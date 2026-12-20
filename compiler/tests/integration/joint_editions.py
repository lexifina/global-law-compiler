"""Check complete projections within a candidate act, not just marginals."""
from collections import Counter


FIELDS = ('structure', 'labels', 'text', 'version', 'content')


def compare_group(left, right):
    """Compare bags of edition fingerprints; a hit is not legal equivalence.

    Keep individual set differences when present. Otherwise distinguish
    changed associations (even if the counts also shift) from counts alone.
    """
    a, b = Counter(map(tuple, left)), Counter(map(tuple, right))
    if not a or not b or any(len(row) != len(FIELDS) for bag in (a, b) for row in bag):
        raise ValueError('expected two nonempty groups of five-field edition projections')
    if a == b:
        return ()
    if a.keys() == b.keys():
        return ('multiplicity',)
    changed = tuple(name for i, name in enumerate(FIELDS)
                    if {r[i] for r in a} != {r[i] for r in b})
    return changed or ('binding',)
