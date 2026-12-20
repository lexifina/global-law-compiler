"""Compare all bindings of one exact (provision, expression) pair across cuts.

Input rows are (work witness, raw label witness) from a common namespace;
'-' means no observed label. Only compare after matching both typed keys.
Repeated labels can be legitimate and are not proof of a legal identity.
"""
from collections import Counter


def classify(previous, current):
    a, b = Counter(previous), Counter(current)
    if not a and not b:
        raise ValueError('empty comparison')
    for bag in a, b:
        for work, label in bag:
            if work == '-' or any(not isinstance(v, str) or not v or v.startswith('n:')
                                  for v in (work, label)):
                raise ValueError('expected work and label witnesses')
    if not a or not b:
        return 'missing' if a else 'new'
    owners = {w for w, _ in a} != {w for w, _ in b}
    if any(label == '-' for bag in (a, b) for _, label in bag):
        return 'owners' if owners else 'unlabelled'
    labels = {l for _, l in a} != {l for _, l in b}
    if owners or labels:
        return 'owners and labels' if owners and labels else 'owners' if owners else 'labels'
    if a.keys() != b.keys():
        return 'association'
    if a == b:
        return 'same'

    def margins(bag):
        works, labels = Counter(), Counter()
        for (work, label), n in bag.items():
            works[work] += n
            labels[label] += n
        return works, labels

    return 'multiplicity' if margins(a) != margins(b) else 'association counts'
