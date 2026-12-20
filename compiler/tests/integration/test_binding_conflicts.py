"""A work hit or a stable text hash need not identify one legal target."""
import unittest

if __package__:
    from .legacy_edges import conflicts
else:
    from legacy_edges import conflicts


class TargetDimensions(unittest.TestCase):
    def test_twin_text_does_not_settle_identity(self):
        rows = [('a', 'c1', 'd'), ('b', 'c1', 'd')]
        self.assertEqual(conflicts(iter(rows)), {'work'})

    def test_same_owner_different_readings(self):
        rows = [('a', 'c1', 'd'), ('a', 'c2', 'e')]
        self.assertEqual(conflicts(rows), {'content', 'text'})

    def test_check_all_candidates(self):
        rows = [('a', 'c1', 'd'), ('b', 'c1', 'd'), ('b', 'c2', 'e')]
        self.assertEqual(conflicts(rows), {'work', 'content', 'text'})

    def test_missing_is_not_evidence_of_disagreement(self):
        rows = [('a', 'c', 'd'), (None, 'c', None)]
        self.assertEqual(conflicts(rows), {'unknown work', 'unknown text'})
        self.assertEqual(conflicts([]), {'absent'})

    def test_repeat_equal_is_not_a_unique_binding(self):
        self.assertEqual(conflicts([('a', 'c', 'd')] * 2), set())
