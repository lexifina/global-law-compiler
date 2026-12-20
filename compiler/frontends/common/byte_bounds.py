# Copied from the parsing literature lane (glc-tlpar) sandbox, compiler/frontends/common/byte_bounds.py,
# sha256 6511792088c534c4e08d26387529d713ff9d1f01f3bbb269855d43d16ab0b34b; unchanged below this header.
"""Selected UTF-8 byte offsets in final text, not source markup coordinates."""
from collections.abc import Iterable


def utf8_bounds(text: str, positions: Iterable[int]) -> dict[int, int]:
    """Validate all text, including the suffix. Do not normalize or insert separators."""
    if not isinstance(text, str):
        raise TypeError('text must be str')
    requested = set()
    for p in positions:
        if type(p) is not int:
            raise TypeError('character boundary must be int')
        if not 0 <= p <= len(text):
            raise ValueError('character boundary outside text')
        requested.add(p)
    result = {}
    previous = offset = 0
    for point in sorted(requested):
        offset += len(text[previous:point].encode('utf-8'))
        result[point] = offset
        previous = point
    text[previous:].encode('utf-8')
    return result
