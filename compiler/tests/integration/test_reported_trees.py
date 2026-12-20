"""A court's trees counter can mean attempts, successes or a nested report."""
import unittest

if __package__:
    from .reported_trees import check
else:
    from reported_trees import check


class ReportedTrees(unittest.TestCase):
    def test_attempted_including_entirely_missing(self):
        for lost in [0, 282, 2000]:
            m = dict(per_tree=dict(trees=2000, errors=lost))
            self.assertEqual(check(m, 2000-lost), ())
            self.assertIn('trees', check(m, 2001-lost))

    def test_non_integer(self):
        for v in [None, 2.0, False, -1]:
            self.assertIn('counters', check({'per_tree': {'trees': 2, 'errors': v}}, 2))

    def test_held_attribution(self):
        held = dict(attempted=6, emitted=3, no_revision=1, parse_error=1, read_error=1)
        m = dict(held=held, trees=dict(emitted=3))
        self.assertEqual(check(m, 3), ())
        self.assertEqual(check(dict(m, trees={'emitted': 6}), 3), ('summary',))
        self.assertEqual(check(dict(m, held=dict(held, no_revision=0)), 3), ('accounting',))

    def test_publication_counter(self):
        m = dict(outcome=dict(listed=42, emitted=0, held=42, error=0))
        self.assertEqual(check(m, 0), ())
        self.assertEqual(check(m, 42), ('trees',))

    def test_no_guess(self):
        self.assertEqual(check(dict(trees=3), 3), ('profile',))
        self.assertEqual(check(dict(held={}, per_tree={}), 0), ('profile',))
