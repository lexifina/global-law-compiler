"""Historical citations must not be reassigned silently even to identical words."""
import unittest

if __package__:
    from .citation_history import compare_owners
else:
    from citation_history import compare_owners


class OwnerSets(unittest.TestCase):
    def test_multiwork_reassignment_not_hidden_by_number_of_hits(self):
        self.assertEqual(compare_owners(['a', 'b'], ['d', 'c']), 'disjoint')
        self.assertEqual(compare_owners(['a', 'b'], ['c']), 'disjoint')
        self.assertEqual(compare_owners(['a', 'b'], ['a', 'c']), 'partial')
        self.assertEqual(compare_owners(['a', 'b'], ['a']), 'partial')

    def test_missing_duplicate_and_order(self):
        self.assertEqual(compare_owners(['a'], []), 'missing')
        self.assertEqual(compare_owners(['a', 'b'], iter(['b', 'a', 'b'])), 'same')
        for before, after in (([], ['a']), (['a'], ['']), ([None], ['a'])):
            with self.assertRaises(ValueError):
                compare_owners(before, after)
