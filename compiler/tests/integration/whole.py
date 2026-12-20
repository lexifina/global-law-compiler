"""Independent checks on a projection of resolver output, not a key issuer.

Rows are (provision, expression, enacted words, work, resolved provision anchor).
Use a stable, lineage-adjusted anchor, not a printed number across amendments.
Supply all historical rows including retired pairs. Scope aliases before calling.
"""
import hashlib
import re
import struct
import unicodedata
from graphlib import TopologicalSorter, CycleError

SPACE = re.compile('[\u0009-\u000d\u0020\u0085\u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000]+')


def normal(words):
    return SPACE.sub(' ', unicodedata.normalize('NFC', words)).strip(' ')


def expression(words):
    b = normal(words).encode()
    frame = struct.pack('>I5sIQ', 5, b'pexpr', 1, len(b))
    return 'e:' + hashlib.sha256(b'glc-hash/1\0' + frame + b).hexdigest()


class Snapshot:
    def __init__(self, rows, aliases, lineage):
        self.errors = set()
        self.pairs = {}
        ids, anchors, targets = {}, {}, {}
        for p, e, words, work, anchor in rows:
            if ids.setdefault(p, (work, anchor)) != (work, anchor):
                self.errors.add('reused')
            if anchors.setdefault((work, anchor), p) != p:
                self.errors.add('two mints')
            if expression(words) != e:
                self.errors.add('expression')
            elif self.pairs.setdefault((p, e), normal(words)) != normal(words):
                self.errors.add('ambiguous')
        for a, p in aliases:
            if p not in ids or targets.setdefault(a, p) != p:
                self.errors.add('alias')
        graph = TopologicalSorter()
        for before, after in lineage:
            if before not in ids or after not in ids:
                self.errors.add('dangling')
            graph.add(after, before)
        try:
            graph.prepare()
        except CycleError:
            self.errors.add('cycle')

    def cite(self, provision, exp):
        if not provision.startswith('p:'):
            raise KeyError(provision)
        return self.pairs[provision, exp]


def differences(left, right):
    return [name for name, x, y in zip(('structure', 'labels', 'text', 'version'),
                                       left, right, strict=True) if x != y]


def span_ok(blob, start, end):
    # blob validated as UTF-8 once by the caller
    return (type(start) is type(end) is int and 0 <= start <= end <= len(blob)
            and (start == len(blob) or blob[start] & 192 != 128)
            and (end == len(blob) or blob[end] & 192 != 128))


MINTED_SHAPE = re.compile(r'p:[0123456789abcdefghjkmnpqrstvwxyz]{7,}[0-9a-f]{2}')


def provision_shape(token):
    """Necessary only. Registry membership and checksum are separate obligations."""
    return type(token) is str and bool(MINTED_SHAPE.fullmatch(token))


def acquisition_errors(rows):
    """Project just (key, immutable source identity, retrieval and rights)."""
    bad = set()
    seen = {}
    for q, source, terms in rows:
        if seen.setdefault(q, (source, terms)) != (source, terms):
            bad.add(q)
    return bad


def churn(old, new):
    """Maps of unique matched anchors to provision keys. Do not align by row number."""
    common = old.keys() & new.keys()
    return (len(common), sum(old[x] != new[x] for x in common),
            len(old) - len(common), len(new) - len(common))
