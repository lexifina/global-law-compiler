"""Independent replay for two *provisional* expression profiles, not key issuance.

Use verified single-layer bytes and only text labels. Supply included segments
(descendants too in the line profile); callers remove excluded branches first.
"""
from hashlib import sha256
import json
import re

if __package__:
    from .whole import span_ok
else:
    from whole import span_ok


def _check(data, spans):
    for digest, a, b, *_ in spans:
        if digest != spans[0][0] or not span_ok(data, a, b):
            raise ValueError('bad interval')


def line_words(data, spans, label):
    _check(data, spans)
    parts = []
    end = None
    for i, (_, a, b, *_) in enumerate(sorted(spans, key=lambda s: s[1:3])):
        if i == 0 and label and data.startswith(label.encode(), a, b):
            a += len(label.encode())
            while a < b and data[a] in (9, 32):
                a += 1
        if b == a:
            continue
        if end is not None and end > a:
            raise ValueError('overlap')
        if end is not None and end != a:
            parts.append(b' ')
        parts.append(data[a:b])
        end = b
    return b''.join(parts).decode()


def joined_words(data, spans, label):
    _check(data, spans)
    out = b'\n'.join(data[a:b] for _, a, b, *_ in spans).decode().strip()
    if label and label in out:
        out = out.partition(label)[2]
    if out.startswith('#'):
        out = re.sub(r'^#+\s*\S*\s*', '', out.rstrip())
    return out


def path_fold(work, path):
    """Compare the repository candidate digest with an unambiguous tuple digest."""
    packed = json.dumps([work, path], ensure_ascii=False, separators=(',', ':'))
    return (sha256((work + '|' + '/'.join(path)).encode()).hexdigest()[:20],
            sha256(packed.encode()).hexdigest())
