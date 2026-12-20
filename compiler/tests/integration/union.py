"""Independent check on full (p,e,words,work,anchor) projections from several issuers.

Use corroborated, version-adjusted work and anchor addresses, not local keys.
Equality of the cited words need not imply equality of the provision owners.
"""
from collections import Counter, defaultdict

if __package__:
    from .whole import expression
else:
    from whole import expression


def check_union(rows):
    targets = defaultdict(set)
    provisions = defaultdict(set)
    citations = defaultdict(set)
    faults = Counter()
    for p, e, text, work, anchor in rows:
        owner = work, anchor
        targets[owner].add(p)
        provisions[p].add(owner)
        citations[p, e].add(owner)
        if expression(text) != e:
            faults['expression'] += 1
    for label, groups in [('reused', provisions), ('two mints', targets),
                          ('ambiguous pair owner', citations)]:
        faults[label] = sum(len(v) > 1 for v in groups.values())
    return +faults
