"""S4: flag a possible move even when the first address is reused.

EU Interinstitutional Style Guide 3.3.2 explains the citation risk.
This is a review signal only, not a claim of legal continuity.
"""
import unittest
from compiler.ids.canon import hashed_key
from compiler.ids.crosswalk import Crosswalk
from compiler.ids.keys import pexpr_key
from compiler.ids.lineage import Lineage, event
from compiler.ids.registry import Registry
from compiler.ids.resolver import occurrence, resolve
from compiler.ids.tombstone import Tombstones


class Reoccupation(unittest.TestCase):
    def transition(self, second, evidenced=False):
        reg = Registry()
        cw, ts = Crosswalk(reg), Tombstones()
        w, a, b = (reg.mint(k, 'first_seen', 'g1')
                   for k in ('work', 'expression', 'expression'))
        edges = Lineage([event(w, a, b, 'renumbered', ['art:b'], ['art:c'],
                               '2021-07-01', 'reader_confirmed', {'review': 'fixture'})]
                        if evidenced else [])

        def build(gen, version, data, prior=None):
            occs = [occurrence(hashed_key('node', [gen, addr]), addr, pexpr_key(t))
                    for addr, t in data]
            rows = resolve(reg, cw, edges, ts, gen, w, version, None, occs,
                           from_version=prior)
            return {r['address']: r for r in rows if r['new_occurrence']}

        prev = build('g1', a, [('art:b', 'currency')])
        now = build('g2', b, second, a)
        return prev['art:b']['provision_key'], now

    def test_signal_survives_reoccupation(self):
        for rows in ([('art:c', 'currency')],
                     [('art:c', 'currency'), ('art:b', 'payment')]):
            with self.subTest(reused=len(rows) == 2):
                key, now = self.transition(rows)
                self.assertNotEqual(now['art:c']['provision_key'], key)
                self.assertIn('same_words_elsewhere', now['art:c']['flags'])

    def test_unrelated(self):
        _, now = self.transition([('art:b', 'payment'), ('art:c', 'place')])
        self.assertNotIn('same_words_elsewhere', now['art:c']['flags'])

    def test_supplied_edge_takes_priority(self):
        key, now = self.transition([('art:b', 'payment'), ('art:c', 'currency')], True)
        self.assertEqual(now['art:c']['provision_key'], key)
        self.assertNotEqual(now['art:b']['provision_key'], key)

    def test_existing_match_is_not_a_move(self):
        # A second copy is not evidence that the first one moved.
        key, now = self.transition([('art:b', 'currency'), ('art:c', 'currency')])
        self.assertEqual(now['art:b']['provision_key'], key)
        self.assertNotEqual(now['art:c']['provision_key'], key)
        self.assertNotIn('same_words_elsewhere', now['art:c']['flags'])

    def test_two_candidates_never_inherit_one_key(self):
        for order in ('cd', 'dc'):
            with self.subTest(order=order):
                key, now = self.transition([('art:b', 'payment')] +
                                           [('art:' + i, 'currency') for i in order])
                self.assertEqual(now['art:b']['provision_key'], key)
                self.assertEqual(len({r['provision_key'] for r in now.values()}), 3)

    def test_accepted_move_does_not_flag_copy(self):
        key, now = self.transition([('art:b', 'payment'), ('art:c', 'currency'),
                                    ('art:d', 'currency')], True)
        self.assertEqual(now['art:c']['provision_key'], key)
        self.assertNotEqual(now['art:d']['provision_key'], key)
        self.assertNotIn('same_words_elsewhere', now['art:d']['flags'])
