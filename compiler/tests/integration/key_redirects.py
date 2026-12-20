"""Describe incoming key history at stable, unambiguous locations.

Edges are location changes (old p -> new p), NOT legal lineage. Repeated
observations collapse inside each location. Even when a reverse edge is
present the correspondence need not be bijective. Match against all old
locations, including ones that disappeared and ambiguous ones.
"""
from collections import Counter, defaultdict


def redirects(before, after):
    def group(rows):
        locations = defaultdict(set)
        for w, label, e, p in rows:
            if all((w, label, e, p)) and '-' not in (w, label, e, p):
                locations[w, label, e].add(p)
        return locations

    old, new = group(before), group(after)
    history = defaultdict(list)
    for loc, keys in old.items():
        for key in keys:
            history[key].append(loc)

    def changed():
        for loc, a in old.items():
            b = new.get(loc)
            if b and len(a) == len(b) == 1 and a != b:
                yield loc, next(iter(a)), next(iter(b))

    edges = {(p, q) for _, p, q in changed()}
    totals, cases = Counter(), {}
    for loc, p, q in changed():
        def mark(kind):
            totals[kind] += 1
            cases.setdefault(kind, (loc, p, q, history.get(q, [])[:2]))

        mark('changed')
        if (q, p) in edges:
            mark('reciprocal edges')
        if q not in history:
            mark('unseen')
            continue
        for field, name in [(0, 'work'), (2, 'expression')]:
            matches = {loc[field] == prior[field] for prior in history[q]}
            scope = 'mixed' if len(matches) > 1 else 'same' if True in matches else 'different'
            mark(scope + ' ' + name)
    return totals, cases
