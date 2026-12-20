"""Count agreement cannot authenticate a map of changed and held trees."""
import unittest

if __package__:
    from .replacement_map import compare_exceptions
else:
    from replacement_map import compare_exceptions


class TestExceptions(unittest.TestCase):
    change = ('s', 'issuer/a', 'old', 'new', 7, 9)
    held = ('s', 'issuer/b', 'old2', None, 4, None)
    released = ('s', 'issuer/c', None, 'new2', None, 2)

    def test_order_does_not_matter(self):
        rows = [self.change, self.held, self.released]
        self.assertEqual(compare_exceptions(rows, reversed(rows)), {})

    def test_equal_counts_swapped_work(self):
        a, b = self.held, self.released
        bad = [('s', b[1], *a[2:]), ('s', a[1], *b[2:])]
        self.assertEqual(compare_exceptions([a, b], bad), {'different': 2})

    def test_equal_count_wrong_direction(self):
        a = self.held
        self.assertEqual(compare_exceptions([a], [(*a[:2], *self.released[2:])]),
                         {'different': 1})

    def test_miscount_and_wrong_partition(self):
        a, b = self.held, self.change
        self.assertEqual(compare_exceptions([a, b], [('s2', *a[1:]), (*b[:-1], 8)]),
                         {'different': 1, 'missing': 1, 'extra': 1})

    def test_same_work_twice_even_if_disjoint_shards(self):
        a = self.change
        for rows in ([a, a], [a, ('s2', *a[1:])]):
            with self.assertRaises(ValueError):
                compare_exceptions([a], rows)
            with self.assertRaises(ValueError):
                compare_exceptions(rows, [a])

    def test_no_partial_tuples(self):
        a = self.held
        for bad in [(*a[:-1], 0), (*a[:4], None, None), ('s', 'work', *[None] * 4)]:
            with self.assertRaises(ValueError):
                compare_exceptions([], [bad])
