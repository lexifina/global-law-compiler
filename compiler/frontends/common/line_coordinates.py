"""Byte coordinates in a caller-selected text representation."""
import re

_INDEX = re.compile(r"\r\n|[\n\r\v\f\x1c-\x1e\x85\u2028\u2029]")


def line_coordinates(text: str, *, mode: str) -> tuple[list[str],list[str],list[int]]:
    """Return lines, intervening separators and UTF-8 byte starts; retain final empty line.

    'lf' splits only on LF. 'index' follows str.splitlines boundaries including CRLF.
    No normalization: pass the exact representation being addressed, not another layer.
    """
    if not isinstance(text, str):
        raise TypeError('text must be str')
    if mode == 'lf':
        lines = text.split('\n')
        seps = ['\n'] * (len(lines) - 1)
    elif mode == 'index':
        lines, seps = [], []
        pos = 0
        for boundary in _INDEX.finditer(text):
            lines.append(text[pos:boundary.start()])
            seps.append(boundary.group())
            pos = boundary.end()
        lines.append(text[pos:])
    else:
        raise ValueError('expected lf or index mode')
    starts = [0]
    for line, sep in zip(lines, seps):
        starts.append(starts[-1] + len(line.encode()) + len(sep.encode()))
    lines[-1].encode()  # Validate the final segment as strictly as the earlier ones.
    return lines, seps, starts
