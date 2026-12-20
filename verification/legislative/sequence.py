"""Suggest adjacent-number line pairs for a reader, not a structural score."""
import re


_STARTS = tuple(map(re.compile, (
    r'^(\d{1,3})\.\s+[^\d\s]',
    r'^(\d{1,3})\s?-\s+[^\d\s]',
    r'^\(\s?(\d{1,3})\s?\)\s*[^\W\d_]',
    r'^\.(\d{1,3})\s*[^\W\d_]',
)))


def pairs(raw: bytes) -> list[tuple[int, int, int, int]]:
    """Return (byte start, next byte start, first number, intervening nonblank lines).

    Keep last marker per family; a counter reset in that family ends the
    sequence. Offsets address the original UTF-8, including indent and CRLF.
    """
    if re.search(rb'\r(?!\n)', raw):
        raise ValueError('Expected LF or CRLF')
    result = []
    previous = {}
    offset = nonblank = 0
    for line in raw.split(b'\n'):
        content = line.lstrip(b' \t')
        start = offset + len(line) - len(content)
        offset += len(line) + 1
        text = content.rstrip(b' \t\r').decode('utf-8')
        if not text:
            continue
        for pattern in _STARTS:
            match = pattern.match(text)
            if match:
                number = int(match[1])
                if pattern in previous:
                    old, pos, row = previous[pattern]
                    if old + 1 == number:
                        result.append((pos, start, old, nonblank - row - 1))
                previous[pattern] = number, start, nonblank
                break
        nonblank += 1
    return sorted(result)
