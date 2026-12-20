import unittest

if __package__:
    from .parallel_expression import compare
else:
    from parallel_expression import compare


class ParallelTest(unittest.TestCase):
    def test_repetition_is_not_equivalence(self):
        x = compare('aba', 'ab', '_')
        self.assertEqual(x['unique_both'], 1)
        self.assertEqual(x['shared_rows'], 2)
        self.assertEqual(x['left_only'], 1)
        self.assertEqual(x['bag_change'], 1)

    def test_reorder(self):
        x = compare('ab', 'ba', '_')
        self.assertEqual(x['reorder'], 1)
        self.assertEqual(x['bag_change'], 0)

    def test_empty_never_witness(self):
        x = compare('___', '_', '_')
        self.assertEqual(x['shared_rows'], 0)
        self.assertEqual(x['left_empty'], 3)
        self.assertEqual(x['right_empty'], 1)
        self.assertEqual(x['nonempty_equal'], 0)

    def test_project_away_blanks_before_order(self):
        x = compare(iter('_a'), 'a_', '_')
        self.assertEqual(x['nonempty_equal'], 1)
        self.assertEqual(x['reorder'], 0)

    def test_missing_side(self):
        x = compare([], 'a', '_')
        self.assertEqual(x['right_only'], 1)
        self.assertEqual(x['disjoint_nonempty'], 0)
        self.assertEqual(compare('b', 'a', '_')['disjoint_nonempty'], 1)

    def test_missing_expression(self):
        for bad in ('-', '', None):
            with self.assertRaises(ValueError):
                compare([], [bad], '_')
