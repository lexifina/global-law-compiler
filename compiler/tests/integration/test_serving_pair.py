"""Exercise the actual five stores before testing a downstream citation."""
import unittest

from compiler.ids import manifest as M
from compiler.ids.canon import IdentityError, hashed_key
from compiler.ids.crosswalk import Crosswalk, alias
from compiler.ids.keys import pexpr_key
from compiler.ids.lineage import Lineage, event
from compiler.ids.registry import Registry
from compiler.ids.resolver import occurrence, resolve
from compiler.ids.tombstone import Tombstones, tombstone

if __package__:
    from .serving_pair import witness
else:
    from serving_pair import witness


STAMP = '2026-12-15T00:00:00Z'
SRC = 'ab' * 32


class Serving(unittest.TestCase):
    def setUp(self):
        self.reg = Registry()
        self.cw = Crosswalk(self.reg)
        self.ts = Tombstones()
        self.lin = Lineage()
        self.w, self.v, self.next = [self.reg.mint(k, 'first_seen', 'g1')
                                    for k in ('work', 'expression', 'expression')]
        self.text = {}
        self.build('g1')
        self.p = self.cw.generation('g1')[0]['provision_key']
        self.pair = (self.p, pexpr_key('one'))
        self.add('eli', self.p)
        self.add('legacy', self.p)

    def build(self, gen):
        occ = []
        for i, word in enumerate(('one', 'two'), 1):
            node = hashed_key('node', [gen, i])
            occ.append(occurrence(node, f'art:{i}', pexpr_key(word)))
            self.text[node] = (word, SRC, True)
        resolve(self.reg, self.cw, self.lin, self.ts, gen, self.w, self.v, None, occ, observed_at=STAMP)

    def add(self, scheme, p):
        self.cw.add_alias(alias('publisher', scheme, 'art/1', p,
                                {'text': SRC, 'start': 0, 'end': 5}, shared=True))

    def snap(self):
        return dict(registry=self.reg.snapshot(), aliases=self.cw.alias_snapshot(),
                    occurrences=self.cw.snapshot(), lineage=self.lin.snapshot(), tombstones=self.ts.snapshot())

    def read(self, gen='g1', pair=None, owner=None):
        return witness(self.cw, self.ts, gen, pair or self.pair, owner or self.w, self.text,
                       [('eli', 'art/1'), ('legacy', 'art/1')])

    def test_two_manifests(self):
        first = self.snap()
        complete = [(self.w, self.v)]
        m = M.build('g1', first, complete=complete)
        self.build('g2')
        second = self.snap()
        n = M.build('g2', second, m, first, complete=complete)
        M.check(n, second, m, first, complete=complete)
        self.assertNotEqual(*[self.cw.generation(g)[0]['new_occurrence'] for g in ('g1', 'g2')])
        self.assertEqual([self.read(g) for g in ('g1', 'g2')], ['one', 'one'])

    def test_ambiguity_even_if_legacy_unique(self):
        self.add('eli', self.cw.generation('g1')[1]['provision_key'])
        with self.assertRaisesRegex(ValueError, 'alias'):
            self.read()

    def test_binding(self):
        node = self.cw.generation('g1')[0]['new_occurrence']
        with self.assertRaisesRegex(ValueError, 'pair'):
            self.read(pair=(node, self.pair[1]))
        with self.assertRaisesRegex(ValueError, 'owner'):
            self.read(owner=self.reg.mint('work', 'first_seen', 'g2'))
        with self.assertRaisesRegex(ValueError, 'missing'):
            self.read(pair=(self.p, pexpr_key('two')))
        self.text[node] = ('two', SRC, True)
        with self.assertRaisesRegex(ValueError, 'text'):
            self.read()

    def test_nonissuing_and_withdrawn(self):
        node = self.cw.generation('g1')[0]['new_occurrence']
        self.text[node] = ('one', SRC, False)
        with self.assertRaisesRegex(ValueError, 'nonissuing'):
            self.read()
        self.text[node] = ('one', SRC, True)
        self.ts.add(tombstone(SRC, 'source', '2021-01-01', STAMP, 'publisher', 'publisher_removed', None, False))
        with self.assertRaises(IdentityError) as caught:
            self.read()
        self.assertEqual(caught.exception.code, 'revoked_text_served')

    def test_incomplete_endpoint_and_cycle(self):
        def add(a, b, x, y):
            self.lin.add(event(self.w, a, b, 'renumbered', [x], [y], '2021-07-01', 'reader_confirmed',
                               {'review': 'fixture'}))
        add(self.v, self.next, 'art:1', 'art:3')
        M.build('g1', self.snap(), complete=[(self.w, self.v)])
        with self.assertRaises(IdentityError) as caught:
            M.build('g1', self.snap(), complete=[(self.w, self.v), (self.w, self.next)])
        self.assertEqual(caught.exception.code, 'lineage_endpoint_absent')
        add(self.next, self.v, 'art:3', 'art:1')
        with self.assertRaises(IdentityError) as caught:
            M.build('g1', self.snap())
        self.assertEqual(caught.exception.code, 'lineage_cycle')
