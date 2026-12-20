"""Locate independent heading witnesses in flat article streams."""
from collections import defaultdict


def column_owners(probes, rows):
    """Keep each physical occurrence even if two texts have the same digest.

    probes maps (tree, text) to nonempty byte ranges in the printed layer.
    rows contain (tree, key, kind, own segments). Instrument and division
    envelopes in this profile are not text owners. 'start' checks position
    only; the caller must still verify label, body and context in the source.
    """
    if not probes:
        raise ValueError('empty probe set')
    hits = defaultdict(list)
    for spans in probes.values():
        if not spans or len(set(spans)) != len(spans):
            raise ValueError('missing or repeated probe')
        if any(not 0 <= left < right for left, right in spans):
            raise ValueError('invalid probe range')
    for tree, key, kind, pieces in rows:
        if kind in ('instrument', 'division'):
            continue
        for i, (text, start, end, _) in enumerate(pieces):
            scope = (tree, text)
            for left, right in probes.get(scope, ()):
                if start >= right or end <= left:
                    continue
                if start > left or end < right:
                    state = 'split'
                elif kind == 'unparsed':
                    state = 'marked'
                elif i == 0 and kind == 'provision' and start == left:
                    state = 'start'
                else:
                    state = 'inside'
                hits[scope, left, right].append((state, key))

    def unique(owners):
        if len(owners) == 1:
            return owners[0]
        return ('multiple' if owners else 'absent', None)

    return {scope: [unique(hits[scope, a, b]) for a, b in spans]
            for scope, spans in probes.items()}
