"""Replaying against separate sets of owners and labels can hide a reassignment."""
import unittest

if __package__:
    from .pair_bindings import classify
else:
    from pair_bindings import classify


class PairBindings(unittest.TestCase):
    def test_permutation_preserves_every_marginal(self):
        old = [('w1', 'a'), ('w2', 'b')]
        new = [('w2', 'a'), ('w1', 'b')]
        self.assertEqual(classify(old, new), 'association')

    def test_joint_counts_can_change_without_losing_any_edge(self):
        all_four = [('w1', 'a'), ('w2', 'b'), ('w1', 'b'), ('w2', 'a')]
        self.assertEqual(classify(all_four + all_four[:2], all_four + all_four[2:]),
                         'association counts')
        self.assertEqual(classify(all_four, all_four * 2), 'multiplicity')
        self.assertEqual(classify(all_four, reversed(all_four)), 'same')

    def test_label_is_not_a_provision(self):
        old = [('w1', 'a'), ('w2', 'a')]
        self.assertEqual(classify(old, [('w1', 'a')]), 'owners')
        self.assertEqual(classify(old, [('w1', 'b'), ('w2', 'a')]), 'labels')
        self.assertEqual(classify(old, [('w3', 'b')]), 'owners and labels')

    def test_missing_labels_unknown_not_equal(self):
        self.assertEqual(classify([('w', '-')], [('w', '-')]), 'unlabelled')
        self.assertEqual(classify([('w', '-')], [('y', '-')]), 'owners')
        self.assertEqual(classify([('w', '-')], []), 'missing')
        self.assertEqual(classify([], [('w', 'x')]), 'new')

    def test_no_occurrences_or_missing_owner(self):
        for row in [('n:x', 'b'), ('w1', 'n:x'), ('-', 'a'), ('', '')]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                classify([row], [])
        with self.assertRaises(ValueError):
            classify([], [])
