import unittest
from frontends.common.attempt_probe import summarize

A, B = 'a' * 64, 'b' * 64


class Attempts(unittest.TestCase):
    def test_consecutive(self):
        row = summarize([(A, 1, 17, 5), (B, 2, 0, 1), (A, 3, 124, 8)])
        self.assertEqual(row[A], dict(attempts=2, failed=2, unknown=0,
                                      trailing_failures=2, recovered=0, failed_ms=13))
        self.assertEqual(row[B]['failed'], 0)

    def test_missing_breaks_streak(self):
        r = summarize([(A, i, rc, 2) for i, rc in enumerate([-9, None, 1])])[A]
        self.assertEqual((r['failed'], r['unknown'], r['trailing_failures']), (2, 1, 1))

    def test_recovery(self):
        r = summarize([(A, i, rc, 2) for i, rc in enumerate([2, 3, 0, 0])])[A]
        self.assertEqual((r['trailing_failures'], r['recovered']), (0, 1))

    def test_replayed_or_out_of_order(self):
        for i in (4, 5):
            with self.assertRaises(ValueError):
                summarize([(A, 5, 17, 1), (A, i, 17, 1)])

    def test_reject(self):
        for event in [('text', 1, 1, 1), ('z'*64, 1, 1, 1), (A, True, 2, 1),
                      (A, -1, 2, 1), (A, 1, False, 1), (A, 1, 2, -1), (A, 1, 2, 0.5)]:
            with self.assertRaises(ValueError):
                summarize([event])
