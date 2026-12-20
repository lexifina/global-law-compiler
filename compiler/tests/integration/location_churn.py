"""Test key continuity for a stable (work, address, expression) tuple.

Use this only as drift evidence. Historical and current keys can both be
legal and a shared label need not identify a single provision. 'reused'
means an incoming p was already observed in another complete tuple, not
that its old owner necessarily disappeared. No occurrences are cited.
"""
from collections import Counter, defaultdict


def changes(before, after):
    totals = Counter()
    cases = {}

    def index(rows, stage):
        slots = defaultdict(dict)
        for work, address, expression, provision in rows:
            totals[stage] += 1
            slot = work, address, expression
            if not all(slot) or not provision or '-' in slot or provision == '-':
                totals['incomplete rows'] += 1
                continue
            keys = slots[slot]
            keys[provision] = keys.get(provision, 0) + 1
        return slots

    old, new = index(before, 'old'), index(after, 'new')
    known = {p for keys in old.values() for p in keys}
    for slot, a in old.items():
        b = new.get(slot)
        if not b:
            continue
        totals['common'] += 1
        if len(a) != 1 or len(b) != 1:
            totals['ambiguous'] += 1
            continue
        x, y = next(iter(a)), next(iter(b))
        kind = 'retained' if x == y else 'renamed'
        totals[kind] += 1
        if x != y:
            cases.setdefault(kind, (slot, x, y))
            if y in known:
                totals['reused'] += 1
                cases.setdefault('reused', (slot, x, y))
        totals['lost rows'] += a[x] - (min(a[x], b[y]) if x == y else 0)
        totals['gained rows'] += b[y] - (min(a[x], b[y]) if x == y else 0)
    return totals, cases
