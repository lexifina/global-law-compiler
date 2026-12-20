"""Measure a build replacement via the issuing court, not tree ids."""
import unittest
if __package__:
    from .decision_delta import compare
else:
    from decision_delta import compare


class DecisionDelta(unittest.TestCase):
    def test_not_an_intersection_on_t(self):
        a = ('A', '1', {'tree':'old', 'work':'x', 'content':'0'})
        b = ('A', '1', {'work':'x', 'content':'1', 'tree':'new'})
        c = ('B', '1', {'tree':'new', 'work':'x', 'content':'0'})
        self.assertEqual(dict(compare([a, c], [b])),
                         {'matched':1, 'lost':1, 'gained':0, 'tree':1, 'content':1})

    def test_collision_is_not_last_wins(self):
        a = ('A', '1', {})
        with self.assertRaises(ValueError):
            compare([a, a], [a])
        with self.assertRaises(ValueError):
            compare([], [('', '1', {})])

    def test_loss_of_explicit_null(self):
        self.assertEqual(compare([('A','2',{'e':None})], [('A','2',{})])['e'], 1)
