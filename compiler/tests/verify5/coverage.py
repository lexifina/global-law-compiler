"""Check ownership over whole rendition texts, including beyond the root.

Pass one tree at a time. Texts, own-word pieces (without child bytes)
and explicit not-read spans must all belong to that tree. The replay
check separately compares all bytes including leading/trailing space.
"""
import codecs
from collections import defaultdict


_SPACES = frozenset((*range(9, 14), 32, 133, 160, 5760, *range(8192, 8203),
                     8232, 8233, 8239, 8287, 12288))


def _points(data, encoding):
    try:
        if codecs.lookup(encoding).name != 'utf-8':
            return ()  # no inference from undeclared or unsupported encodings
        return tuple(map(ord, data.decode('utf-8', errors='strict')))
    except (UnicodeError, LookupError, TypeError):
        return ()


def _valid(data, a, b):
    return (data is not None and type(a) is int and type(b) is int
            and 0 <= a <= b <= len(data)
            and all(i == len(data) or data[i] & 0xc0 != 0x80 for i in (a, b)))


def ownership_errors(texts, pieces, marks, *, gaps=None, encoding='utf-8'):
    """Assumes byte-exact replay is separately required. Record each raw gap.

    Unicode White_Space between nodes only. Continue to accept ASCII edge
    padding on nonempty trees, not whole unassigned documents.
    """
    errors = []
    own = defaultdict(list)
    covered = defaultdict(list)
    for t, a, b, key in pieces:
        if not _valid(texts.get(t), a, b):
            errors.append(('invalid', t, a, b, key))
        elif a < b:
            own[t].append((a, b, key))
            covered[t].append((a, b))
    for t, a, b in marks:
        if _valid(texts.get(t), a, b) and a < b:
            covered[t].append((a, b))
    for t, data in texts.items():
        end, owner = 0, None
        for a, b, key in sorted(own[t], key=lambda part: part[:2]):
            if a < end:
                errors.append(('overlap', t, a, min(b, end), owner, key))
            if b > end:
                end, owner = b, key
        end = 0
        for a, b in sorted(covered[t]) + [(len(data), len(data))]:
            if a > end:
                points = _points(data[end:a], encoding)
                internal = end > 0 and a < len(data)
                allowed = bool(points and covered[t]) and all(
                    p in _SPACES and (internal or p < 128) for p in points)
                if gaps is not None:
                    gaps.append((t, end, a, points, allowed))
                if not allowed:
                    errors.append(('gap', t, end, a))
            end = max(b, end)
    return errors


def stored_pieces(ix, tid, segments):
    """Return explicit own roles verbatim; subtract child spans only for plain hulls."""
    for n in ix.tree_nodes[tid]:
        declared = [(t, a, b) for t, a, b, role in segments(n) if role is not None]
        for t, a, b in declared or ix.own_pieces(n):
            yield t, a, b, n['node_key']
