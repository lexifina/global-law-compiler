"""Screen one normalized member for division/title boundary candidates.

Supply disjoint own pieces (UTF-8 byte start, end, kind), not parent hulls.
The caller still checks the sequence and context against the source: even a
standalone line can belong to a quotation, index or editorial annotation.
"""
import re
from collections.abc import Iterable, Iterator


_MARKER = re.compile(
    r'(?m)^(?:- )?(?:PART|TITRE|Capítulo|CAPÍTULO|SECCIÓN) (?:[IVXLCDM]+|SETIMA)'
    r'(?:(?: -)?\n+[ \t]*|\. +)(?P<title>[^\n]+)'.encode())


def division_edges(data: bytes, pieces: Iterable[tuple[int, int, str]]
                   ) -> Iterator[tuple[int, int, str]]:
    """Yield marker start, affected start, and cause for each candidate."""
    spans = sorted(pieces)
    cursor = 0
    for lo, hi, kind in spans:
        if not (cursor <= lo <= hi <= len(data)):
            raise ValueError('expected disjoint own byte spans')
        cursor = hi
    i = 0
    for m in _MARKER.finditer(data):
        title = m['title'].decode()
        if not title[0].isupper() or (data[m.start('title')-2:m.start('title')] != b'. '
                                      and not title.isupper()):
            continue
        prefix = data[max(0, m.start()-80):m.start()].rstrip()
        if prefix.endswith(('«'.encode(), '“'.encode(), b'"')):
            continue
        for offset, expected, reason in [(m.start(), 'provision', 'marker in provision'),
                                         (m.start('title'), 'note', 'title in note')]:
            while i < len(spans) and spans[i][1] <= offset:
                i += 1
            if i < len(spans) and spans[i][0] <= offset and spans[i][2] == expected:
                yield m.start(), offset, reason
