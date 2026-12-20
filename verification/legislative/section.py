"""Project live BillSection spans onto XML nonspace characters independently.

A local nesting spot test, not raw byte replay or a shared release check. Only
text-bearing sections in the two observed contexts are supported. Whitespace
inserted during markup stripping has no independently prescribed spelling.
"""
from xml.etree.ElementTree import fromstring


def compact(s):
    return ''.join((s or '').split())


def expected(xml):
    parts, rows = [], []
    pos = 0
    direct = ('MeasureDoc', 'Bill', 'BillSection')

    def emit(s):
        nonlocal pos
        part = compact(s)
        parts.append(part)
        pos += len(part)

    def walk(elem, path, parent):
        tag = elem.tag.split('}')[-1]
        path = path + (tag,)
        if tag == 'BillSection':
            i, lo = len(rows), pos
            if path == direct:
                role = 'provision', None, False
                parent = i
            elif path == direct + ('Fragment', 'BillSection'):
                role = 'division', parent, True
            else:
                raise ValueError('unknown section ancestry')
            rows.append(None)
        emit(elem.text)
        for child in elem:
            walk(child, path, parent)
            emit(child.tail)
        if tag == 'BillSection':
            if pos == lo:
                raise ValueError('empty section')
            rows[i] = (*role, lo, pos)

    walk(fromstring(xml), (), None)
    return ''.join(parts), rows


def compare(xml, data, rows):
    """Rows in reading order; ancestor indices are zero-based among sections."""
    text, want = expected(xml)
    if compact(data.decode()) != text:
        raise ValueError('derived characters differ')
    edges = set()
    for *_, a, b in rows:
        if not 0 <= a < b <= len(data):
            raise ValueError('invalid endpoints')
        edges.update((a, b))
    coords, prev, index = {}, 0, 0
    for off in sorted(edges):
        index += len(compact(data[prev:off].decode()))
        coords[off], prev = index, off
    got = [(*role, coords[a], coords[b]) for *role, a, b in rows]
    if got != want:
        raise ValueError('section inclusion, ancestry or span mismatch')
    quoted = sum(row[2] for row in want)
    return len(want) - quoted, quoted
