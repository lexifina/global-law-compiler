"""A listing correction is scoped by publisher member, not by work alone."""
from dataclasses import replace
import unittest

if __package__:
    from .member_moves import Slot, Move, reconcile
else:
    from member_moves import Slot, Move, reconcile


class MemberMoves(unittest.TestCase):
    def setUp(self):
        self.a = Slot(('zip', 'one', 'edition', 'rendition'), 3, '1', 'content',
                      'listed', 'tree1', 'node1', 'old1')
        self.b = replace(self.a, work='owner', tree='tree2', node='node2', p='new1')
        self.c = replace(self.a, ordinal=4, node='node3', p='old2')
        self.d = replace(self.b, ordinal=4, node='node4', p='new2')
        self.fixed = replace(self.a, ordinal=5, node='node5', p='same')
        self.left = [(self.a, self.b), (self.c, self.d)]
        self.right = [Move.of(*row) for row in self.left]

    def test_order_independent_and_stable_slots_need_no_links(self):
        stable = self.fixed, replace(self.fixed, tree='other', node='rebuilt')
        self.assertEqual(reconcile([stable, *self.left], reversed(self.right)),
                         (1, 2))

    def test_equal_marginals_crossed_at_same_words_and_label(self):
        x, y = self.right
        with self.assertRaises(ValueError):
            reconcile(self.left, [replace(x, after=y.after), replace(y, after=x.after)])

    def test_slot_not_just_words(self):
        for bad in [dict(member=('zip', 'one', 'other', 'rendition')), dict(ordinal=5),
                    dict(content='drift'), dict(label=None), dict(ordinal=True)]:
            with self.assertRaises(ValueError):
                reconcile([(self.a, replace(self.b, **bad))], self.right[:1])

    def test_exact_multiset(self):
        for bad in [self.right[:1], self.right*2, self.right[:1]*2]:
            with self.assertRaises(ValueError):
                reconcile(self.left, bad)
        with self.assertRaises(ValueError):
            reconcile(self.left*2, self.right*2)

    def test_corrected_keys_not_reused_at_unaffected_slot(self):
        for p in ['old1', 'new2']:
            extra = replace(self.fixed, p=p)
            with self.assertRaises(ValueError):
                reconcile([*self.left, (extra, extra)], self.right)

    def test_one_to_many_or_occurrence_reused(self):
        for bad in [dict(p='new1'), dict(node='node2'), dict(p='old1')]:
            rows = [self.left[0], (self.c, replace(self.d, **bad))]
            with self.assertRaises(ValueError):
                reconcile(rows, map(lambda row: Move.of(*row), rows))

    def test_work_change_without_key_change_is_not_stability(self):
        with self.assertRaises(ValueError):
            reconcile([(self.a, replace(self.b, p=self.a.p))], [])
