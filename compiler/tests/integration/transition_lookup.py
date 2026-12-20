"""Compare replacement and retention on an independently unique pair.

The caller must check the full index for competing owners and pre-existing
shadow targets before interpreting this one-binding counterfactual.
"""
from hashlib import sha256

from compiler.frontends.common.enacted_spans import enacted_spans
from compiler.ids.keys import pexpr_key

if __package__:
    from .bound_words import local_words
    from .citation_history import replay
else:
    from bound_words import local_words
    from citation_history import replay


def compare(p, stored, proposed, data, start, stop, label, owner):
    if not owner or not 0 <= start <= stop <= len(data):
        raise ValueError('missing witness')
    layer = sha256(data).hexdigest()
    old = local_words(data[start:stop].decode(), label)
    ranges = enacted_spans(data, layer, (layer, start, stop), label or None)
    new = '\n'.join(data[i:j].decode() for _, i, j in ranges)
    if stored != pexpr_key(old) or proposed != pexpr_key(new):
        raise ValueError('stale witness')
    before = p, stored, old, owner
    after = p, proposed, new, owner
    return (replay(before, [before]), replay(before, [after]),
            replay(before, [before, after]), replay(after, [after]))
