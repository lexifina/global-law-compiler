"""Check a citation's hits across cuts without choosing a preferred hit."""
from collections import Counter


def classify(before, after):
    """Return semantic replay and locator drift, independently.

    Rows: shard, work, printed-label digest or None, layer, start, end,
    digest of independently extracted normalized words. The enclosing
    lookup must already select a single provision/expression pair.
    Repartition does not change an address. A hit is not a legal owner.
    """
    def collect(rows):
        words = set()
        places = Counter()
        for _, work, label, layer, lo, hi, digest in rows:
            if (not work or work == '-' or not layer or not digest or
                    type(lo) is not int or type(hi) is not int or not 0 <= lo <= hi):
                raise ValueError('missing or invalid witness')
            words.add(digest)
            places[work, label, layer, lo, hi] += 1
        return words, places

    expected, old = collect(before)
    observed, new = collect(after)
    if len(expected) != 1:
        raise ValueError('need an unambiguous historical text witness')
    if not new:
        return 'missing', 'missing'
    a, b = {x[0] for x in old}, {x[0] for x in new}
    if expected != observed:
        replay = 'wrong text'
    elif len(b) > 1:
        replay = 'multiple'
    elif a == b:
        replay = 'exact'
    else:
        replay = 'moved' if a.isdisjoint(b) else 'narrowed'

    if a != b:
        change = 'disjoint' if a.isdisjoint(b) else 'partial'
    elif old == new:
        change = 'same'
    elif old.keys() == new.keys():
        change = 'multiplicity'
    elif {x[:2] for x in old} != {x[:2] for x in new}:
        change = 'label'
    else:
        change = 'extent'
    return replay, change
