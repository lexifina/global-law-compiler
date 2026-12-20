"""Contrast a historical and a shared extraction policy on one byte extent.

Classify the observable difference for triage. Neither policy establishes the
intended legal boundary, especially for incomplete labels and decimal stops.
"""
import hashlib
import re

from compiler.frontends.common.enacted_spans import enacted_spans

if __package__:
    from .bound_words import local_words
    from .whole import expression, normal
else:
    from bound_words import local_words
    from whole import expression, normal


def contrast(data, start, stop, label):
    if not 0 <= start <= stop <= len(data):
        raise ValueError('bad byte extent')
    text = data[start:stop].decode()
    layer = hashlib.sha256(data).hexdigest()
    spans = enacted_spans(data, layer, (layer, start, stop), label or None)
    shared = '\n'.join(data[i:j].decode() for _, i, j in spans)
    literal = local_words(text, label)
    a, b = expression(literal), expression(shared)
    if a == b:
        return a, b, 'same'
    if not label:
        return a, b, 'counted'
    pre, found, rest = text.partition('\n')[0].partition(label)
    if not found:
        return a, b, 'not-in-first-line'
    if any(ch.isalnum() for ch in pre):
        return a, b, 'embedded'
    if re.match(r'[ \t]+[.．]\d', rest):
        return a, b, 'decimal-candidate'
    if rest[:1].isalnum() or re.match(r'[.．-]\d', rest):
        return a, b, 'continuation'
    if normal(shared).lstrip(' .:：．') == normal(literal).lstrip(' .:：．'):
        return a, b, 'separator'
    return a, b, 'other'
