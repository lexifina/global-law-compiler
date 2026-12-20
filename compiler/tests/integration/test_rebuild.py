"""A resolver may return the expected words at the wrong legal address."""
import unittest

if __package__:
    from .migration import rebuild
else:
    from migration import rebuild


class Rebuild(unittest.TestCase):
    def test_reassignment_amid_word_repairs(self):
        old = [('a', '1', 'p1', 'same'), ('b', '1', 'p2', 'same')]
        new = [('b', '1', 'p1', 'same'), ('a', '1', 'p2', 'fixed')]
        self.assertEqual(rebuild(old, new), {
            'same address': 2, 'changed p': 2, 'changed e': 1,
            'old pair absent': 1, 'old pair moved': 1, 'p moved': 2,
        })

    def test_equal_words_distinct_owners(self):
        rows = [('a', '1', 'p1', 'same'), ('b', '1', 'p2', 'same')]
        self.assertEqual(rebuild(rows, rows[::-1]), {
            'same address': 2, 'old pair stable': 2,
        })

    def test_require_one_version_and_one_owner(self):
        a = ('a', '1', 'p1', 'same')
        for b in [('a', '1', 'p2', 'same'), ('b', '1', 'p1', 'fixed')]:
            with self.assertRaises(ValueError):
                rebuild([a], [a, b])
