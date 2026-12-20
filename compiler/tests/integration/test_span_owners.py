"""A changed address can keep its old token despite a new exact owner."""
import unittest

if __package__:
    from .span_owners import transitions
else:
    from span_owners import transitions


class SpanOwners(unittest.TestCase):
    a = [['x', 1, 4, None]]
    b = [['x', 4, 6, None]]
    u = [['x', 1, 3, None], ['y', 1, 3, None]]

    def test_inserted_predecessor_retains_old_token(self):
        old = [('p', '2', self.b)]
        new = [('p', '1', self.a), ('q', '2', self.b)]
        self.assertEqual(list(transitions(old, new)), [('p', 'disjoint', 'q')])

    def test_repeated_raw_label_does_not_hide_reassignment(self):
        old = [('p', '2', self.b), ('m', '2', self.a)]
        new = [('p', '2', self.a), ('m', '2', self.b)]
        self.assertEqual(set(transitions(old, new)),
                         {('p', 'disjoint', 'm'), ('m', 'disjoint', 'p')})

    def test_nonunique_slot_or_key_is_not_attributed(self):
        a, b = ('p', None, self.b), ('p', None, self.a)
        q = ('q', None, self.b)
        for new in ([b, q, q], [b, q, ('q', 'extra', self.u)], [b, q, ('r', None, self.b)]):
            self.assertEqual(list(transitions([a], new)), [('p', 'disjoint', None)])
        self.assertEqual(list(transitions([a, a], [b, q])), [('p', 'ambiguous', None)])

    def test_exact_old_intervals_but_different_label(self):
        new = [('p', '3', self.a), ('q', '4', self.b)]
        self.assertEqual(list(transitions([('p', '1', self.b)], new)),
                         [('p', 'disjoint', None)])

    def test_overlap_requires_same_artifact_on_any_nonempty_part(self):
        old = [('p', '2', self.u), ('q', None, []), ('n', None, self.a)]
        new = [('p', '2', [['y', 2, 4]]), ('q', '', self.a), ('n', None, self.a)]
        self.assertEqual(dict((p, state) for p, state, _ in transitions(old, new)),
                         {'p': 'overlap', 'q': 'unscored', 'n': 'same'})
        self.assertEqual(list(transitions(old[:1], [('p', '2', [['z', 1, 3]])])),
                         [('p', 'disjoint', None)])
