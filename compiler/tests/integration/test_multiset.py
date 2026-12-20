"""Test rebuild churn without assuming a label identifies one provision."""
import unittest

if __package__:
    from .migration import retained
else:
    from migration import retained


class RepeatedAddresses(unittest.TestCase):
    def test_stable_repetition(self):
        rows = [(('w', '1', 'e'), p) for p in ['p1', 'p2', 'p1']]
        c, examples = retained(rows, reversed(rows))
        self.assertEqual((c['retained'], c['delta'], c['1x1']), (3, 0, 0))
        self.assertFalse(examples)

    def test_same_set_but_different_weights(self):
        a = [(('w', 'I', 'e'), p) for p in ['a', 'a', 'b']]
        b = [(('w', 'I', 'e'), p) for p in ['a', 'b', 'b']]
        c, examples = retained(a, b)
        self.assertEqual((c['groups'], c['delta'], c['retained']), (1, 1, 2))
        self.assertEqual(examples['delta'][0], ('w', 'I', 'e'))
        self.assertNotIn('changed', examples)

    def test_swapped_owners_and_absent_scopes(self):
        a = [('be', 'a'), ('ch', 'b'), ('x', 'a'), ('y', 'c')]
        b = [('be', 'b'), ('ch', 'a'), ('x', 'a'), ('z', 'c')]
        c, examples = retained(a, b)
        self.assertEqual((c['groups'], c['delta'], c['old'], c['new']), (5, 4, 4, 4))
        self.assertEqual((c['1x1'], c['stable'], c['retained']), (3, 1, 1))
        self.assertIn(examples['changed'][0], ('be', 'ch'))
