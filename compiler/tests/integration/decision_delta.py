"""Independent alignment of two sets of decision projections by issuer and id."""
from collections import Counter


def _index(rows):
    result = {}
    for court, decision, fields in rows:
        k = (court, decision)
        if not court or not decision or k in result:
            raise ValueError('need one row per court and decision')
        result[k] = fields
    return result


def compare(before, after):
    left, right = _index(before), _index(after)
    shared = left.keys() & right.keys()
    delta = Counter(matched=len(shared), lost=len(left) - len(shared),
                    gained=len(right) - len(shared))
    missing = object()
    for key in shared:
        a, b = left[key], right[key]
        for k in a.keys() | b.keys():
            if k in ('lost', 'matched', 'gained'):
                raise ValueError('reserved field')
            if a.get(k, missing) != b.get(k, missing):
                delta[k] += 1
    return delta
