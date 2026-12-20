"""An offset shift in one rebuild must not turn into a transitive alias."""
import unittest

if __package__:
    from .simultaneous_moves import paths
else:
    from simultaneous_moves import paths


class SimultaneousMoves(unittest.TestCase):
    def test_simultaneous_forward_moves(self):
        edges = [('t', 'u', 'p', 'q'), ('t', 'u', 'q', 'r')]
        # p's slot now belongs to q; r owns q's former slot, not p's.
        self.assertEqual(list(paths(reversed(edges))), [('t', 'u', ('p', 'q', 'r'))])

    def test_only_one_transition_in_scope(self):
        rows = [('t', 'u', 'p', 'q'), ('u', 'v', 'q', 'r'),
                ('x', 'u', 'q', 'r'), ('t', 'w', 'q', 's')]
        self.assertCountEqual(paths(rows), [(a, b, (p, q)) for a, b, p, q in rows])

    def test_swap_is_not_a_lineage_cycle(self):
        rows = [('t', 'u', 'r', 'p'), ('t', 'u', 'p', 'r'),
                ('t', 'u', 'q', None), ('t', 'u', 'x', 'y')]
        self.assertCountEqual(paths(rows), [('t', 'u', ('p', 'r', 'p')),
                                            ('t', 'u', ('x', 'y'))])

    def test_duplicate_and_nonfunctional_assignments_rejected(self):
        for edge in [('p', 'r'), ('p', 'q'), ('r', 'q'), ('r', 'r')]:
            with self.subTest(edge=edge), self.assertRaises(ValueError):
                list(paths([('t', 'u', 'p', 'q'), ('t', 'u', *edge)]))
