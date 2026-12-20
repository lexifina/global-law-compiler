"""Compare flat printed provision series in one physical layer occurrence."""
from collections import defaultdict
from typing import NamedTuple


class Series(NamedTuple):
    lo: int
    stop: int
    body: tuple[tuple[str, int], ...]


def _positions(a, b):
    return type(a) is int and type(b) is int and 0 <= a < b


def inspect_series(sources, provisions):
    """Diagnose body starts, labels and escaped tails per independent series.

    Use disjoint, complete series in source order. Include a printed inventory
    in [lo, stop) but take expected (label, offset) strictly from the body.
    The caller supplies only the appropriate provision level in this layer,
    as (key, label, ordered half-open ranges); label comparison is exact.
    A detached annex may be outside scope. An owner starting outside scope
    that reaches into a checked series requires the caller to widen review.
    Use other checks for whole-layer coverage and semantic end positions.
    """
    sources = list(sources)
    if not sources:
        raise ValueError('no series')
    bound = 0
    for s in sources:
        if not _positions(s.lo, s.stop) or s.lo < bound or not s.body:
            raise ValueError('empty, out of order or overlapping series')
        cursor = s.lo
        for label, start in s.body:
            if not label or type(start) is not int or not cursor <= start < s.stop:
                raise ValueError('invalid or repeated body start')
            cursor = start + 1
        bound = s.stop

    by_start = [defaultdict(list) for _ in sources]
    seen = set()
    for key, label, spans in provisions:
        spans = list(spans)
        if not key or key in seen or not spans:
            raise ValueError('missing spans or invalid key')
        seen.add(key)
        cursor = 0
        for a, b in spans:
            if not _positions(a, b) or a < cursor:
                raise ValueError('invalid or unordered extent')
            cursor = b
        pos = spans[0][0]
        for s, index in zip(sources, by_start):
            if s.lo <= pos < s.stop:
                index[pos].append((key, label, spans))
                break
        else:
            if any(a < s.stop and s.lo < b for a, b in spans for s in sources):
                raise ValueError('external owner intersects series')

    result = []
    for s, index in zip(sources, by_start):
        issues = []
        ends = [p for _, p in s.body[1:]] + [s.stop]
        for (want, pos), stop in zip(s.body, ends):
            owners = index.pop(pos, ())
            if not owners:
                issues.append(('missing', want, pos))
            elif len(owners) > 1:
                issues.append(('ambiguous', pos, tuple(sorted(k for k, _, _ in owners))))
            for key, label, spans in sorted(owners):
                if want != label:
                    issues.append(('label', key, want, label, pos))
                issues.extend(('spill', key, a, b) for a, b in spans if b > stop)
        for pos, owners in sorted(index.items()):
            issues.extend(('extra', key, pos) for key, _, _ in sorted(owners))
        result.append(issues)
    return result
