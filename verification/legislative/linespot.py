"""Local diagnostic for a single unchanged, UTF-8 held file with an LF/CRLF index.

Record source intervals and same-position metadata notes separately. A note
never supplies an indexed path. No validation decision or aggregate score.
"""
from collections import Counter
from itertools import accumulate


def align(raw, index, observed, notes):
    """Read one-based inclusive index lines against half-open observed byte ranges.

    Each input row begins with the literal path (string or tuple), except notes
    which are bare (lo, hi) pairs. Do not mix files, encodings or derivations.
    """
    raw.decode('utf-8')
    if b'\r' in raw.replace(b'\r\n', b''):
        raise ValueError('unsupported newline')
    offsets = list(accumulate(map(len, raw.splitlines(True)), initial=0))

    def span(lo, hi):
        if not (0 <= lo < hi <= len(raw)):
            raise ValueError('invalid byte interval')
        b = raw[lo:hi]
        b.decode('utf-8')
        if not b.strip():
            raise ValueError('blank interval')
        return hi - len(b.lstrip()), lo + len(b.rstrip())

    def source(start, end):
        if not 1 <= start <= end < len(offsets):
            raise ValueError('invalid index lines')
        return span(offsets[start - 1], offsets[end])

    want = Counter((p, *source(a, b)) for p, a, b in index)
    have = Counter((p, *span(lo, hi)) for p, lo, hi in observed)
    available = Counter(span(lo, hi) for lo, hi in notes)
    missing = sorted((want - have).elements())
    coincident = []
    for p, lo, hi in missing:
        if p in ('pre', ('pre',)) and available[lo, hi]:
            coincident.append((p, lo, hi))
            available[lo, hi] -= 1
    return sorted((want & have).elements()), missing, sorted((have - want).elements()), coincident
