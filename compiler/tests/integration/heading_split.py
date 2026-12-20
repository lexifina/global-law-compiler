"""Paired expression replay on a verified contiguous slice, without a label."""
import re
if __package__:
    from .whole import expression
else:
    from whole import expression


def replay(data, left, right):
    """Identify the two rival cuts only where both explain the observed keys."""
    raw = data.decode().strip()
    match = re.match(r'^#+[ \t]+\S+[ \t\r\n]*', raw)
    if not match or '\n' not in raw:
        return 'no-heading'
    a = expression(raw.partition('\n')[2])
    b = expression(raw[match.end():])
    if (left, right) == (a, b):
        return 'both' if a == b else 'line-token'
    if (left, right) == (b, a):
        return 'token-line'
    # Keep the simpler cut when the digests do not distinguish the two.
    lines = raw.split('\n')
    first_body = headings = 0
    for i, line in enumerate(lines):
        if not line.strip():
            continue
        if not re.match(r'^#+[ \t]+\S', line):
            break
        headings += 1
        first_body = i + 1
    if headings > 1:
        block = expression('\n'.join(lines[first_body:]))
        if (left, right) == (block, b):
            return 'block-token'
        if (left, right) == (b, block):
            return 'token-block'
    if left == right == expression(raw):
        return 'raw'
    return 'neither'
