"""A work-only test cannot detect distinct addresses reusing one provision."""
import unittest

if __package__:
    from .partitions import audit_candidates
else:
    from partitions import audit_candidates


class CandidateTest(unittest.TestCase):
    def test_two_modes(self):
        rows = [('work', 'first', 'p1', 'fr'), ('work', 'first', 'p2', 'de'),
                ('work', 'second', 'p2', 'de'), ('other', 'first', 'p3', 'fr')]
        counts, examples = audit_candidates(rows)
        self.assertEqual(counts['split'], 1)
        self.assertEqual(counts['joined'], 1)
        self.assertEqual(examples['split'][0], ('work', 'first'))
        self.assertEqual(examples['joined'][0], ('work', 'p2'))

    def test_twins_and_revisions(self):
        rows = [('a', 'first', 'p', 'fr'), ('a', 'first', 'p', 'de'),
                ('a', 'first', 'p', 'fr-new'), ('b', 'first', 'p', 'be')]
        counts, examples = audit_candidates(rows)
        self.assertFalse(examples)  # different works handled by conflicts()
        self.assertEqual(counts['candidates'], 2)
        self.assertEqual(counts['bindings'], 2)

    def test_count_groups_not_pairs(self):
        rows = [('a', 'one', p, i) for i, p in enumerate('xyzyx')]
        counts, _ = audit_candidates(rows)
        self.assertEqual(counts['split'], 1)
        self.assertEqual(counts['joined'], 0)
        self.assertEqual(counts['bindings'], 3)
