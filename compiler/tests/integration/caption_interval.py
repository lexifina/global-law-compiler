"""Audit the whole-interval (caption included) enactment profile only.

Use a digest-checked layer. Pass the literal label only for a text label,
and disjoint node-owned intervals (including any child heading) in that layer.
Reject unseen words in gaps rather than silently incorporating another node.
"""


def enacted(data, owned, label, captions=()):
    if not owned:
        raise ValueError('no direct interval')
    layer = owned[0][0]
    spans = sorted([*owned, *captions], key=lambda r: r[1])
    start = end = spans[0][1]
    for h, lo, hi, *_ in spans:
        if h != layer or not end <= lo < hi <= len(data) or start < 0:
            raise ValueError('incompatible intervals')
        if data[end:lo].decode('utf8').strip():
            raise ValueError('unowned words')
        data[lo:hi].decode('utf8')
        end = hi
    text = data[start:end].decode('utf8')
    if label:
        _, found, text = text.partition(label)
        if not found:
            raise ValueError('label not printed in interval')
    return text
