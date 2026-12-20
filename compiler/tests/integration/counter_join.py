"""Compare a five-counter dashboard row to a separately held shard's stats.

No result is a cryptographic pin. The fractional-mtime case covers copies
that preserve times only to seconds; same-second races are still possible.
"""
import re


def tally(rows):
    trees = functional = nodes = provisions = references = 0
    for row in rows:
        trees += 1
        mismatch = (row.get('stated_basis') == 'source' and row.get('stated') is not None
                    and row.get('stated') != row.get('provisions'))
        functional += bool(row.get('sha_ok')) and not (row.get('unparsed') or mismatch)
        nodes += int(row.get('nodes') or 0)
        provisions += int(row.get('provisions') or 0)
        references += int(row.get('references') or 0)
    return [trees, functional, nodes, provisions, references]


def reconcile(cached, stat, observed):
    if cached is None:
        return 'absent'
    tag, published = cached
    m = re.fullmatch(r'source-v1:(\d+):(\d+)', tag)
    if not m or len(published) != 5 or len(observed) != 5:
        raise ValueError('unknown counters')
    size, when = map(int, m.groups())
    equal = list(published) == list(observed)
    if (size, when) == stat:
        return 'stamp and totals' if equal else 'stale totals'
    if not equal:
        return 'different'
    second = 10**9
    if size == stat[0] and when // second == stat[1] // second and (
            when % second == 0 or stat[1] % second == 0):
        return 'seconds and totals'
    return 'totals only'
