"""A conclusion about A relies on B, but not on C."""
import unittest

from compiler.ids.canon import IdentityError, hashed_key
from compiler.ids.crosswalk import Crosswalk
from compiler.ids.keys import pexpr_key
from compiler.ids.lineage import Lineage
from compiler.ids.registry import Registry
from compiler.ids.resolver import occurrence, resolve
from compiler.ids.tombstone import Tombstones


class ContextReview(unittest.TestCase):
    def setUp(self):
        self.reg = Registry()
        self.cross = Crosswalk(self.reg)
        self.stones = Tombstones()
        self.work, self.v1, self.v2 = [self.reg.mint(k, 'first_seen', 'g1')
                                      for k in ('work', 'expression', 'expression')]
        self.initial = self.build('g1', self.v1)
        self.a, self.b, self.c = self.initial

    def build(self, gen, version, b='definition', c='unrelated'):
        occ = [occurrence(hashed_key('node', [gen, addr]), addr, pexpr_key(text))
               for addr, text in [('a', 'rule'), ('b', b), ('c', c)]]
        rows = resolve(self.reg, self.cross, Lineage(), self.stones, gen, self.work,
                       version, None, occ, from_version=self.v1 if version == self.v2 else None)
        return [(r['provision_key'], r['pexpr']) for r in rows]

    def review(self, current, dependencies):
        from compiler.ids.context import review_pairs
        return review_pairs(self.reg, self.a, dependencies, current)

    def test_external_change(self):
        now = self.build('g2', self.v2, b='changed definition')
        self.assertEqual(now[0], self.a)
        self.assertEqual(now[1][0], self.b[0])
        self.assertNotEqual(now[1][1], self.b[1])
        self.assertEqual(self.review(iter(now), iter([self.b])), (self.b,))
        self.assertEqual(self.review(now, []), ())

    def test_unrelated_and_rebuild(self):
        rebuilt = self.build('g2', self.v1)
        self.assertEqual(self.review(reversed(rebuilt), [self.b]), ())
        now = self.build('g3', self.v2, c='other words')
        self.assertNotEqual(now[2], self.c)
        self.assertEqual(self.review(now, [self.b]), ())

    def test_unknown_or_conflicting_is_not_current(self):
        self.assertEqual(self.review([self.a], [self.b]), (self.b,))
        self.assertEqual(self.review([], [self.b]), (self.a, self.b))
        conflict = (self.b[0], self.c[1])
        self.assertEqual(self.review([self.a, self.b, conflict], [self.b]), (self.b,))
        self.assertEqual(self.review([self.a, self.b, self.b], [self.b]), ())
        self.assertEqual(self.review([(self.a[0], self.c[1]), self.b], [self.b]), (self.a,))

    def test_not_citation_pairs(self):
        for bad in [(self.work, self.a[1]), (self.a[0], self.v1),
                    (hashed_key('node', ['path']), self.a[1]), self.a[:1]]:
            with self.subTest(bad=bad), self.assertRaises(IdentityError):
                self.review(self.initial, [bad])
