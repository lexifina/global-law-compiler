"""Legacy addresses must be compared within a document, before merging slots."""
import unittest

if __package__:
    from .migration import transitions
else:
    from migration import transitions


class Migration(unittest.TestCase):
    def test_swapped_slots_not_conserved(self):
        before = {'a': ['1'], 'b': ['2']}
        after = {'a': ['2'], 'b': ['1']}
        self.assertEqual(list(transitions(before, after)), [
            ('a', '1', 1, 0), ('a', '2', 0, 1),
            ('b', '1', 0, 1), ('b', '2', 1, 0)])

    def test_repeated_address(self):
        self.assertEqual(list(transitions({'a': ['n', 'n']}, {'a': ['n']})),
                         [('a', 'n', 2, 1)])

    def test_explicit_scope(self):
        self.assertEqual(list(transitions({'a': ['x']}, {'b': ['x']}, {'a'})),
                         [('a', 'x', 1, 0)])
        self.assertFalse(list(transitions({'a': ['x']}, {}, set())))
