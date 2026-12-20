"""Review leads, not errors, inside a single owned byte span.

Use on long leaves (>=90 bytes for the first census). Two internal, consecutive
single-digit markers separated by enough text can indicate folded siblings.
Keep a possible year after a period. A nested quotation, decimal suffix or an
inline list also matches: adjudicate within the source, not from this result.
Not intended to find a single missing boundary after a printed initial label.
"""
import re


_ITEM = re.compile(r'(?:^|[。；：“\s，:,.!;?])([（(]?[一二三四五六七八九1-9][)）、．.\ue010])'
                   r'(?!(?<![、)）])\d(?!\d{3}年))')
_NEXT = {k: v for s in ('123456789', '一二三四五六七八九') for k, v in zip(s, s[1:])}


def chain(piece: bytes, start: int) -> list[int]:
    """Absolute UTF-8 byte positions in source order, each marker at most once."""
    text = piece.decode()
    printed = [m for m in _ITEM.finditer(text) if m.start(1)]
    hits = {}
    for left, right in zip(printed, printed[1:]):
        if right.start()-left.start() < 10:
            continue
        number = left[1][-2]
        if number in _NEXT and left[1].replace(number, _NEXT[number]) == right[1]:
            hits[left.start(1)] = hits[right.start(1)] = None
    offsets = []
    prev = 0
    for pos in hits:
        start += len(text[prev:pos].encode())
        offsets.append(start)
        prev = pos
    return offsets
