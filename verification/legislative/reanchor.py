"""Evidence helper only: revisit one failure on the same projected source.

Caller authenticates the new store against raw, reprojects and orders its
leaves. A changed derivation may change all occurrence keys: join on bytes,
not keys or draw ranks. A match is not a verdict or proof of the new end.
"""
from hashlib import sha256


def revisit(raw, leaves, *, raw_sha, old_start, old_end, digest, boundary,
            kind, label, project=lambda b: b):
    if sha256(raw).hexdigest() != raw_sha:
        raise ValueError('source changed')
    text = project(raw)
    if not 0 <= old_start <= boundary < old_end <= len(text):
        raise ValueError('outside old span')
    if sha256(text[old_start:old_end]).hexdigest() != digest:
        raise ValueError('old span')
    prev, hit = 0, None
    for x, y, role, printed in leaves:
        if not prev <= x < y <= len(text):
            raise ValueError('leaf partition')
        prev = y
        if x == boundary:
            if role != kind or printed != label:
                raise ValueError('role or marker')
            if printed and not text[x:y].startswith(printed.encode()):
                raise ValueError('not printed')
            hit = x, y
    if hit is None:
        raise ValueError('still absent')
    return hit
