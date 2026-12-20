"""Inspect document-local legacy ID churn, independently of occurrence IDs."""
from collections import Counter


def transitions(before, after, scope=None):
    """Yield (file, slot, old count, new count) for each changed address.

    Keys are exact relative document names from the same holding and profile.
    Values are ID iterables or counters. An explicit scope can restrict the
    check to matching, nonempty source digests. No pairing is inferred.
    """
    files = before.keys() | after.keys() if scope is None else set(scope)
    for name in sorted(files):
        old = Counter(before.get(name, ()))
        new = Counter(after.get(name, ()))
        for slot in sorted(old.keys() | new.keys()):
            if old[slot] != new[slot]:
                yield name, slot, old[slot], new[slot]


def rebuild(before, after):
    """Compare two resolved snapshots on a known common source scope.

    Input (work address, provision anchor, p, e), one edition per address.
    Fail on a nonfunctional input instead of keeping the last binding.
    Absence from the second snapshot need not mean loss in an archive.
    """
    def index(rows):
        pairs, owners = {}, {}
        for work, anchor, p, e in rows:
            address = work, anchor
            if address in pairs or p in owners:
                raise ValueError('not a one-to-one snapshot')
            pairs[address] = p, e
            owners[p] = address
        return pairs, owners

    old, _ = index(before)
    new, owners = index(after)
    counts = Counter()
    for addr, (p, e) in old.items():
        if addr in new:
            counts['same address'] += 1
            counts['changed p'] += new[addr][0] != p
            counts['changed e'] += new[addr][1] != e
        if p in owners and owners[p] != addr:
            counts['p moved'] += 1
        if p not in owners or new[owners[p]] != (p, e):
            counts['old pair absent'] += 1
        elif owners[p] != addr:
            counts['old pair moved'] += 1
        else:
            counts['old pair stable'] += 1
    return +counts


def retained(before, after):
    """Compare streams of (scope, provision) by multiset, never a lossy map.

    For example, use (work, raw label hash, expression) as the diagnostic
    scope for sidecars across a rebuild. Repeated captions need not identify
    the same legal slot. Report singleton churn separately. Returns counts
    and up to two witnesses; neither is a certificate of legal equivalence.
    """
    def index(rows):
        slots = {}
        for scope, p in rows:
            slots.setdefault(scope, Counter())[p] += 1
        return slots

    left, right = index(before), index(after)
    counts, examples = Counter(), {}
    for key in left.keys() | right.keys():
        a = left.get(key, Counter())
        b = right.get(key, Counter())
        counts['groups'] += 1
        counts['old'] += a.total()
        counts['new'] += b.total()
        counts['retained'] += sum(min(n, b[p]) for p, n in a.items())
        if a != b:
            counts['delta'] += 1
            examples.setdefault('delta', (key, a, b))
        if a.total() == b.total() == 1:
            counts['1x1'] += 1
            counts['stable'] += a == b
            if a != b:
                examples.setdefault('changed', (key, a, b))
    return counts, examples
