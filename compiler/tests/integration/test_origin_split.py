"""Layer ownership is not inferred from equal bytes or missing terms."""
import unittest

from origin_split import different_owners


class OriginSplit(unittest.TestCase):
    def setUp(self):
        self.rows = {'a': {'source_sha256': 'x', 'licence': 'A', 'path': 'i'},
                     'b': {'source_sha256': 'y', 'licence': 'B', 'path': 'i'},
                     'c': {'source_sha256': 'x', 'licence': 'A', 'path': 'k'}}

    def test_equal_source_not_equal_origin(self):
        self.assertEqual({'path'}, different_owners('a', ['c'], self.rows))
        self.rows['c']['path'] = 'i'
        self.assertEqual(set(), different_owners('a', ['c'], self.rows))

    def test_fanout_order_independent(self):
        for others in (['b', 'c'], ['c', 'b']):
            self.assertEqual({'source_sha256', 'licence', 'path'},
                             different_owners('a', others, self.rows))

    def test_null_is_not_another_licence(self):
        self.rows['b']['licence'] = None
        self.assertEqual({'source_sha256'}, different_owners('a', ['b'], self.rows))

    def test_refuse_inapplicable(self):
        for claim, others in [('a', []), ('a', ['b', 'a']), ('a', ['z']),
                              (None, ['b']), ('a', [None]), ('z', ['a'])]:
            with self.subTest(claim=claim, others=others), self.assertRaises(ValueError):
                different_owners(claim, others, self.rows)


class RawTriplet(unittest.TestCase):
    def test_last_wins_in_both_orders(self):
        from origin_split import triplet
        for rows in [[('a', 'x'), ('b', 'y')], [('b', 'y'), ('a', 'x')]]:
            self.assertIsNone(triplet('a', 'x', rows, {'a': 'x', 'b': 'y'}))

    def test_directions(self):
        from origin_split import triplet
        for h in ('x', 'y', 'z'):
            self.assertEqual(('x', h, 'y'),
                             triplet('a', h, [('b', 'y')], {'a': 'x', 'b': 'y'}))

    def test_repeated_witness(self):
        from origin_split import triplet
        self.assertEqual(('x', 'y', 'x'), triplet('a', 'y', [('b', 'x')] * 2,
                                                 {'a': 'x', 'b': 'x'}))

    def test_unusable(self):
        from origin_split import triplet
        for rows in ([], [('b', 'y'), ('b', 'x')], [('b', 'y'), ('c', 'y')],
                     [('b', 'z')], [('d', 'x')], [(None, 'x')]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                triplet('a', 'x', rows, {'a': 'x', 'b': 'y', 'c': 'y'})
