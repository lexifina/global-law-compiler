"""Trace exact printed-slot ownership inside two matched tree editions.

Use only on matching artifact layers and sources. Inputs are triples
(nonempty provision token, raw label or None, ordered segments). Compare
half-open byte intervals, not occurrence keys or parser content hashes.
"""


def _index(rows):
    keys, owners = {}, {}
    for p, label, segments in rows:
        spans = tuple((h, i, j) for h, i, j, *_ in segments or ())
        if not spans or any(not h or not 0 <= i < j for h, i, j in spans):
            spans = ()
        slot = (label, spans)
        owners[slot] = p if slot not in owners else None
        keys[p] = slot if p not in keys else None
    return keys, owners


def transitions(old, new):
    """Yield (retained p, span relation, unique replacement at former slot).

    A move is diagnostic only. A replacement requires an unambiguous key
    on the new side and an unambiguous slot on both sides. Do not require
    a reciprocal exchange or a non-null label.
    """
    a, before = _index(old)
    b, after = _index(new)
    for p, x in a.items():
        if p not in b:
            continue
        y = b[p]
        if x is None or y is None:
            yield p, 'ambiguous', None
            continue
        lhs, rhs = x[1], y[1]
        if not lhs or not rhs:
            yield p, 'unscored', None
            continue
        q = after.get(x)
        if before[x] != p or not q or q == p or b[q] != x:
            q = None
        if lhs == rhs:
            relation = 'same'
        elif any(h == k and i < v and u < j
                 for h, i, j in lhs for k, u, v in rhs):
            relation = 'overlap'
        else:
            relation = 'disjoint'
        yield p, relation, q


def survival(old, middle, latest):
    """After each unique displacement, who holds that same slot one build on?

    All three trees must first be strictly matched by the caller. Return
    None on a changed, missing or ambiguous latest slot. This does not
    assert identity of provisions or make changes to the crosswalk.
    """
    first = list(old)
    original, _ = _index(first)
    keys, owners = _index(latest)
    for p, _, q in transitions(first, middle):
        if q is not None:
            x = original[p]
            r = owners.get(x)
            yield p, q, r if r and keys[r] == x else None
