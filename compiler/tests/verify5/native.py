"""Source-side witnesses for spots on imported ASTs. No legal text parsing."""
import re
from collections import Counter
from unicodedata import normalize


def byte_interval(raw, start, end):
    """Independently measure LF/NFC prefix lengths, including end inside CRLF."""
    if not 0 <= start <= end <= len(raw):
        raise ValueError('bounds')

    def n(data):
        return normalize('NFC', data.decode().replace('\r\n', '\n').replace('\r', '\n')).encode()
    a, b = n(raw[:start]), n(raw[:end])
    if not n(raw).startswith(b) or a + n(raw[start:end]) != b:
        raise ValueError('not a normalized slice')
    return len(a), len(b)


def address(nodes, seq, with_heading):
    """Number structural siblings from the upstream sequence, allowing one leading title."""
    path = {None: []}
    counts = Counter()
    for n in nodes[:seq+1]:
        p, k = n['parent'], n['id']
        if p not in path or k in path:
            raise ValueError('parent or duplicate')
        counts[p] += 1
        path[k] = path[p] + [counts[p]]
        counts[k] = int(k in with_heading)
    return path[nodes[seq]['id']]


def empty_witness(data, label, title, repealed, children, end):
    """Prove two narrow cases, not a general equivalence or a payload exception.

    Relative byte positions; supply bytes from the parent's start through the
    last child's end if later than the native end. Require the full printed
    label and a precise header, then a dotted marker or only child text and
    separators. Check children's own evidence separately.
    """
    if not label or not data.startswith(b'# ') or not 0 < end <= len(data):
        return None
    first, _, body = data.partition(b'\n')
    stop = len(first) + 1
    if stop > end:
        return None
    name = first[2:].decode()
    if repealed and not children and not title and end == len(data):
        if name.replace(' ', '') == label.replace(' ', '') and re.fullmatch(rb'[ \t\r\n]*\.{3,}[ \t\r\n]*', body):
            return 'marker'
        return None
    if repealed or not title or not children or not (
            name == label+' '+title or name == title and title.endswith(' '+label)):
        return None
    present = False
    for a, b in sorted(children):
        if not stop <= a < b <= len(data) or a < end < b or data[stop:a].strip(b' \r\n\t'):
            return None
        present |= b <= end and bool(data[a:b].strip(b' \r\n\t'))
        stop = b
    if present and not data[stop:].strip(b' \r\n\t'):
        return 'envelope'
    return None
