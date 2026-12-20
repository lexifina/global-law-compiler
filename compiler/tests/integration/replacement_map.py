"""Check a replacement ledger against observed exceptional work projections.

Applies to one-work-one-tree series with stable shards. For a one-sided hold,
the expectation is the tree in the opposite generation (use a separately
reconstructed work address); this does not validate the legal reason itself.
"""
from collections import Counter


def _entries(rows):
    entries = {}
    seen = set()
    for shard, work, before, after, n_before, n_after in rows:
        if not shard or not work or work in seen or not (before or after):
            raise ValueError('need a unique work and at least one side')
        for tree, size in [(before, n_before), (after, n_after)]:
            if tree is None and size is None:
                continue
            if not tree or type(size) is not int or size < 1:
                raise ValueError('incomplete side')
        seen.add(work)
        entries[shard, work] = before, after, n_before, n_after
    return entries


def compare_exceptions(observed, reported):
    """Return sparse discrepancy counts; do not excuse duplicates or moves."""
    left = _entries(observed)
    right = _entries(reported)
    return +Counter(missing=len(left.keys() - right.keys()),
                    extra=len(right.keys() - left.keys()),
                    different=sum(left[k] != right[k] for k in left.keys() & right.keys()))
