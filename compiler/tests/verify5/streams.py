"""Direct checks for printed parallel texts and discontiguous byte ranges."""
from collections import Counter, defaultdict


def intersection(pieces, text, lo, hi):
    """Clip pieces to a nonempty half-open interval, preserving all gaps."""
    if not 0 <= lo < hi:
        raise ValueError('invalid source interval')
    return [(max(a, lo), min(b, hi)) for t, a, b, _ in pieces
            if t == text and max(a, lo) < min(b, hi)]


def compare_streams(text, declared, found):
    """Compare independently read article starts to (text, number, run, byte).

    Each declaration denotes a complete 1..N sequence in source order. Extra
    detached sequences are out of scope, but reusing any declared start is
    an error even when the extra node has no run identifier.
    """
    expected = []
    seen = set()
    for starts in declared:
        row = tuple(enumerate(starts, 1))
        if not row:
            raise ValueError('empty declaration')
        prev = -1
        for _, start in row:
            if type(start) is not int or start <= prev or start in seen:
                raise ValueError('invalid or reused article start')
            seen.add(start)
            prev = start
        expected.append(row)
    if not expected:
        raise ValueError('no declaration')
    grouped = defaultdict(list)
    owners = Counter()
    for t, number, run, byte in found:
        if t == text:
            owners[byte] += 1
            if run is not None:
                grouped[run].append((number, byte))
    runs = Counter(tuple(sorted(rows, key=lambda x: x[1]))
                   for rows in grouped.values())
    return [runs[row] == 1 and all(owners[start] == 1 for _, start in row)
            for row in expected]
