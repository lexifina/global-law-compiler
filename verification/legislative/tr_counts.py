"""Locate possible Turkish article totals for direct source reading.

Byte offsets into the supplied text. None keeps the hit in view even when
its number is unparseable. A reference to another instrument or a repeated
copy of a decree must be resolved by the reader, not by this search.
"""
import re
from typing import Iterator, NamedTuple


class Candidate(NamedTuple):
    number: int | None
    start: int
    stop: int


_TOTAL = re.compile(
    r'\b(?:(\d{1,18})\s*(?:\([^()\n]{1,60}\)\s*)?)?'
    r'(?:maddeden|madde\s+(?:üzerinden|oluş\w*|ibaret\w*|müteşekkil\w*|teşekkül\w*))\b',
    re.I,
)
_ORDINAL = re.compile(r'\d+\.\s*$', re.I)
_AFTER = re.compile(r'\s+sonra\b', re.I)


def candidates(data: bytes) -> Iterator[Candidate]:
    text = data.decode('utf-8')
    cursor = offset = 0
    for hit in _TOTAL.finditer(text):
        if (_AFTER.match(text, hit.end()) and not hit[1]
                and _ORDINAL.search(text, max(0, hit.start() - 32), hit.start())):
            continue
        start = offset + len(text[cursor:hit.start()].encode())
        offset = start + len(hit[0].encode())
        cursor = hit.end()
        yield Candidate(int(hit[1]) if hit[1] else None, start, offset)
