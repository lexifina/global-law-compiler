"""Adding shards to an unchanged prefix can invalidate a historical lookup."""
import unittest

if __package__:
    from .owner_growth import compare
else:
    from owner_growth import compare


class Growth(unittest.TestCase):
    def test_distinguish_pair_growth_from_work_key_growth(self):
        a, b = ('p:a', 'e:1', 'a'), ('p:b', 'e:1', 'b')
        old = [a, b, a]
        new = [a, b, ('p:b', 'e:2', 'else'), ('p:a', 'e:1', 'else')]
        self.assertEqual(compare(old, reversed(new)), {
            'p': {'expanded': 2}, 'pair': {'expanded': 1, 'unchanged': 1}})

    def test_distinguish_movement_from_shrink_and_replacement(self):
        old = [(p, 'e:x', w) for p in ('p:1', 'p:2', 'p:3', 'p:4') for w in 'ab']
        new = [(p, 'e:x', w) for p, values in [('p:1', 'bc'), ('p:2', 'c'),
                                             ('p:3', 'a')] for w in values]
        outcomes = {'replaced': 1, 'disjoint': 1, 'shrank': 1, 'missing': 1}
        self.assertEqual(compare(old, new), {'p': outcomes, 'pair': outcomes})

    def test_bad_owner_or_occurrence_cannot_stand_in_for_identity(self):
        for row in [('n:1', 'e:x', 'a'), ('p:1', '-', 'a'), ('p:1', 'e:x', '-'),
                    ('p:1', 'e:x', None)]:
            with self.assertRaises(ValueError):
                compare([], [row])
