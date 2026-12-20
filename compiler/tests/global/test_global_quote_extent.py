"""A lead quotation does not make the rest of the node quoted material."""
import hashlib
import unittest

from test_global_adjacent_quotes import CASES
from tlg_expected import known

try:
    from compiler.tests.shared import absorb
except ModuleNotFoundError as exc:
    if exc.name not in ('compiler.tests.shared', 'compiler.tests.shared.absorb'):
        raise
    absorb = None


MARKERS = [('provision', 'Publique-se.', 'signature'),
           ('reasoning', 'PAR CES MOTIFS', 'judgment'),
           ('reasoning', 'ORDER', 'judgment')]


def screen(text, scope, marker, module=absorb, pair='«»'):
    kind, start, cls = marker
    first = text + ' is the expression printed in the earlier version of the rule.'
    if scope != 'plain':
        first = pair[0] + first
    if scope == 'closed':
        first += pair[1]
    before = (first + '\nThe amendment applies.\n').encode()
    raw = before + (start + '\n' + ('The claim fails.' if kind == 'reasoning' else '')
                    + (pair[1] if scope == 'inside' else '')).encode()
    h = hashlib.sha256(raw).hexdigest()
    node = dict(tree_id='T', kind=kind, node_key='n', segments=[[h, 0, len(raw)]])
    return [(x.cls, x.conf) for x in module.scan_tree([node], {h: raw}.get)
            if x.offset == len(before)]


@unittest.skipUnless(absorb, 'requires shared absorption screen')
class BoundaryConfidence(unittest.TestCase):
    def check_scope(self, scope, confidence):
        for name, text in CASES.items():
            for marker in MARKERS:
                with self.subTest(name=name, start=marker[1], scope=scope):
                    self.assertEqual(screen(text, scope, marker), [(marker[2], confidence)])

    def test_plain(self):
        self.check_scope('plain', 'high')

    def test_inside(self):
        self.check_scope('inside', 'low')

    @known('FLAG-40246')
    def test_closed(self):
        self.check_scope('closed', 'high')
