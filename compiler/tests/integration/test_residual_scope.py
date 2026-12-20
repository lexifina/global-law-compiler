"""Even a full apparent reading does not necessarily identify its owner."""
import unittest

if __package__:
    from .residual_scope import residual, postings
else:
    from residual_scope import residual, postings


class ResidualScope(unittest.TestCase):
    def test_different_owners_of_identical_layers(self):
        self.assertEqual(residual([('a', 'v', 'text'), ('b', 'v', 'text')]), (1, 2, 2, 0))

    def test_count_joint_group_not_owner_margins(self):
        rows = [('a', 'v1', 'x'), ('a', 'v1', 'x'), ('a', 'v2', 'y'), ('b', 'v2', 'y')]
        self.assertEqual(residual(rows), (1, 2, 2, 0))
        self.assertEqual(residual([('a', 'v1', 'x'), ('b', 'v2', 'x')]), (0, 0, 0, 0))

    def test_missing_does_not_coalesce(self):
        self.assertEqual(residual([('a', '-'), ('b', '-')]), (0, 0, 0, 2))
        self.assertEqual(residual([('-', 'x'), ('a', 'x')]), (0, 0, 0, 1))

    def test_duplicate_is_not_a_new_owner(self):
        self.assertEqual(residual([('a',), ('a',)]), (0, 0, 0, 0))
        self.assertEqual(residual([('a',), ('a',), ('b',)]), (1, 3, 2, 0))

    def test_posting_target_must_exist_once_in_local_index(self):
        a, b = b'a' * 32, b'b' * 32
        self.assertEqual(list(postings(a + b, [b, a])), [1, 0])
        with self.assertRaises(ValueError):
            list(postings(a + a, [a]))
        with self.assertRaises(ValueError):
            list(postings(a + b'b', [a]))
        with self.assertRaises(KeyError):
            list(postings(b, [a]))
