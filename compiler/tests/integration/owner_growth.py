"""Distinguish new owners from lost ones even if all prior shards remain.

Rows: draft provision, expression, nonempty work witness (not the occurrence).
Use comparable work anchors on both sides. Prefixes are type guards only;
validation of the text and owner evidence is a separate prerequisite.
"""
from collections import Counter, defaultdict


def _index(rows, restrict=None):
    out = {'p': defaultdict(set), 'pair': defaultdict(set)}
    for p, e, w in rows:
        if not (isinstance(p, str) and p.startswith('p:') and len(p) > 2
                and isinstance(e, str) and e.startswith('e:') and len(e) > 2
                and isinstance(w, str) and w not in ('-', '') and not w.startswith('n:')):
            raise ValueError('missing typed evidence')
        for kind, key in (('p', p), ('pair', (p, e))):
            if restrict is None or key in restrict[kind]:
                out[kind][key].add(w)
    return out


def _delta(a, b):
    if not b:
        return 'missing'
    if a == b:
        return 'unchanged'
    if a.isdisjoint(b):
        return 'disjoint'
    if a < b:
        return 'expanded'
    if b < a:
        return 'shrank'
    return 'replaced'


def compare(previous, current):
    """Return an exhaustive partition of *historical* keys by owner-set change."""
    before = _index(previous)
    after = _index(current, before)
    return {kind: Counter(_delta(owners, after[kind].get(k))
                          for k, owners in table.items())
            for kind, table in before.items()}
