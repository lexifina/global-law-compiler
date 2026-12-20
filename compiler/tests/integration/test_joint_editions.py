"""A change in what a version contains can leave all individual sets intact."""
import unittest

if __package__:
    from .joint_editions import compare_group
else:
    from joint_editions import compare_group


class JointEditions(unittest.TestCase):
    def setUp(self):
        self.old = ('s', 'l', 't1', 'v1', 'c1')
        self.new = ('s', 'l', 't2', 'v2', 'c2')

    def test_permuted_bindings(self):
        right = [('s', 'l', 't1', 'v2', 'c1'), ('s', 'l', 't2', 'v1', 'c2')]
        self.assertEqual(compare_group([self.old, self.new], right), ('binding',))

    def test_duplicate_edition_not_a_binding_swap(self):
        a, b = self.old, self.new
        self.assertEqual(compare_group([a, a, b], [b, b, a]), ('multiplicity',))
        self.assertEqual(compare_group([a, b], [a, b, b]), ('multiplicity',))
        self.assertEqual(compare_group([a, b, b], iter([b, b, a])), ())

    def test_localize_known_differences(self):
        self.assertEqual(compare_group([self.old], [self.new]), ('text', 'version', 'content'))
        self.assertEqual(compare_group([self.old], [('s', 'X', 't1', '-', 'c1')]),
                         ('labels', 'version'))

    def test_missing_projection_is_not_agreement(self):
        for rows in ([], [('s',)], [self.new[:-1]]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                compare_group(rows, rows)
