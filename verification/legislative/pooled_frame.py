"""Partition a predeclared pooled spot draw for independent source readings.

The caller authenticates each release manifest and passes its hex digest in
release order together with every (tree, node) occurrence, roots included.
Return the seed and the ordered (scope index, occurrence) stream for joining
back to the readers. No grading, detector or harness logic.
"""
from hashlib import sha256
from random import Random
from re import fullmatch


def frame(scopes, size):
    pins, owners, trees = [], {}, {}
    for slot, (pin, pairs) in enumerate(scopes):
        if not fullmatch('[0-9a-f]{64}', pin) or pin in pins:
            raise ValueError('manifest')
        pins.append(pin)
        before = len(owners)
        for tree, node in pairs:
            if not tree or not node or (tree, node) in owners:
                raise ValueError('occurrence')
            if trees.setdefault(tree, slot) != slot:
                raise ValueError('mixed scopes')
            owners[tree, node] = slot
        if len(owners) == before:
            raise ValueError('empty scope')
    if size <= 0 or size > len(owners):
        raise ValueError('draw size')
    seed = int.from_bytes(sha256(bytes.fromhex(''.join(pins))).digest()[:8], 'big')
    draw = Random(seed).sample(sorted(owners), size)
    return seed, [(owners[k], k) for k in draw]
