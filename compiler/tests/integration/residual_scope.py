"""Count competing owners after adding context; no issuance or redirects."""
from collections import defaultdict


def residual(rows):
    """Count ambiguous contexts, their rows, summed distinct owners, unknown rows.

    One input lookup key; each row is (owner, *additional_context). Unknown
    evidence cannot separate two bindings. Report it apart from the lower bound.
    """
    buckets = defaultdict(list)
    missing = 0
    for row in rows:
        if any(not v or v == '-' for v in row):
            missing += 1
            continue
        buckets[row[1:]].append(row[0])
    n = total = owners = 0
    for hits in buckets.values():
        k = len(set(hits))
        if k > 1:
            n += 1
            total += len(hits)
            owners += k
    return n, total, owners, missing


def postings(index, targets):
    """Check a projected edge against the exact shard, not the global union."""
    if len(index) % 32:
        raise ValueError('partial occurrence digest')
    slots = {index[i:i+32]: i // 32 for i in range(0, len(index), 32)}
    if len(slots) * 32 != len(index):
        raise ValueError('nonunique occurrence')
    for target in targets:
        yield slots[target]
