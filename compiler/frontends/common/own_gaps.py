"""Diagnostic only: gaps in a single continuous extent, not a key or coverage check."""
from collections.abc import Iterable


def own_gaps(data: bytes, parent: tuple | list, children: Iterable[tuple | list]
             ) -> list[tuple[str, int, int]]:
    """Subtract disjoint direct child extents, returning nonempty byte triples.

    Caller verifies valid UTF-8 and text ID binding once per stream. Supply only
    (text ID, start, end) triples on that stream. Use only where all bytes not
    in children belong to the parent. Not for role pieces, markup, or hulls
    containing unowned bytes. Empty extents are checked but never split words.
    """
    if not isinstance(data, bytes):
        raise TypeError('expected UTF-8 bytes')

    def checked(span):
        if not isinstance(span, (tuple, list)) or len(span) != 3:
            raise ValueError('expected an extent triple')
        text, a, b = span
        if not isinstance(text, str) or not text:
            raise ValueError('missing text ID')
        if type(a) is not int or type(b) is not int or not 0 <= a <= b <= len(data):
            raise ValueError('invalid byte range')
        for i in (a, b):
            if i < len(data) and data[i] & 0xC0 == 0x80:
                raise ValueError('offset inside UTF-8 character')
        return text, a, b

    stream, start, end = checked(parent)
    occupied = []
    for span in children:
        text, left, right = checked(span)
        if text != stream or left < start or right > end:
            raise ValueError('child outside parent')
        if left < right:
            occupied.append((left, right))
    gaps = []
    cursor = start
    for left, right in sorted(occupied):
        if left < cursor:
            raise ValueError('overlapping children')
        if cursor < left:
            gaps.append((stream, cursor, left))
        cursor = right
    if cursor < end:
        gaps.append((stream, cursor, end))
    return gaps
