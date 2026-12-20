"""Compare retained keys inside one independently matched source/edition.

Rows are (p, raw label fingerprint, content fingerprint). A two-way
exchange is a diagnostic, not proof that labels or texts identify a slot.
"""
from collections import Counter


def _maps(rows):
    by_key, by_slot = {}, {}
    for key, label, content in rows:
        slot = (label, content)
        by_key[key] = None if key in by_key else slot
        by_slot[slot] = None if slot in by_slot else key
    return by_key, by_slot


def _complete(slot):
    return slot and all(field and field not in ('-', 'None') for field in slot)


def inspect_slots(previous, current):
    """Return a partition of retained tokens, exchanged subset and witnesses."""
    a, old = _maps(previous)
    b, new = _maps(current)
    counts, example = Counter(), {}
    for p, x in a.items():
        if p not in b:
            continue
        counts['retained'] += 1
        y = b[p]
        if x is None or y is None:
            counts['repeated'] += 1
            continue
        if not (_complete(x) and _complete(y)):
            counts['incomplete'] += 1
            continue
        state = (('same', 'content'), ('label', 'both'))[x[0] != y[0]][x[1] != y[1]]
        counts[state] += 1
        if state == 'same':
            continue
        example.setdefault(state, (p, *x, *y))
        q = new.get(x)
        if (q and q != p and old[x] == new[y] == p and old.get(y) == q
                and a[q] == y and b[q] == x):
            counts['exchanged'] += 1
            example.setdefault('exchanged', (p, *x, *y, q))
    return counts, example
