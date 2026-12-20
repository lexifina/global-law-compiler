"""Evaluate a historical citation against all current hits, not a preferred one."""
if __package__:
    from .whole import expression, normal
else:
    from whole import expression, normal


def replay(citation, rows):
    """Each row: p, e, extracted words, and an independent owner witness."""
    p, e, words, owner = citation
    if not p.startswith('p:') or expression(words) != e:
        raise ValueError('not a witnessed citation')
    owners = set()
    expected = normal(words)
    for q, f, text, where in rows:
        if (p, e) == (q, f):
            if normal(text) != expected:
                return 'wrong text'
            owners.add(where)
    if not owners:
        return 'missing'
    if len(owners) > 1:
        return 'multiple'
    return 'exact' if owner in owners else 'moved'


def compare_owners(previous, current):
    """Compare entire work sets per citation; report separately from text replay.

    Use comparable work anchors across cuts, including any confirmed aliases.
    Without such a crosswalk this only diagnoses token churn, not legal change.
    """
    old, new = set(previous), set(current)
    if not old or not all(old | new):
        raise ValueError('missing owner witness')
    if not new:
        return 'missing'
    if old == new:
        return 'same'
    return 'disjoint' if old.isdisjoint(new) else 'partial'
