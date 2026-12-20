import unittest

from .streams import compare_streams, intersection


class PrintedRuns(unittest.TestCase):
    def setUp(self):
        self.declared = [[11, 21, 35], [51, 65, 81]]
        self.found = [('t', n, p, a) for p, starts in enumerate(self.declared)
                      for n, a in enumerate(starts, 1)]

    def score(self, found):
        return compare_streams('t', self.declared, found)

    def test_translations_independent(self):
        self.assertEqual(self.score(self.found[::-1]), [True, True])
        self.assertEqual(self.score(self.found[1:]), [False, True])
        self.assertEqual(self.score([]), [False, False])

    def test_wrong_scope_same_total(self):
        one = [('t', n, 0, a) for _, n, _, a in self.found]
        self.assertEqual(self.score(one), [False, False])
        self.assertEqual(self.score(self.found[:-1]+[self.found[1]]), [False, False])
        self.assertEqual(self.score(self.found[:-1]+[('x', 3, 1, 81)]), [True, False])

    def test_wrong_address(self):
        for n, p, a in [(2, 1, 81), (3, 1, 80), (3, None, 81), (3, 5, 81)]:
            self.assertEqual(self.score(self.found[:-1]+[('t', n, p, a)]), [True, False])
        self.assertEqual(self.score(self.found+[('t', 4, 1, 91)]), [True, False])

    def test_exclude_unrelated_run(self):
        self.assertEqual(self.score(self.found+[('t', 1, 7, 17)]), [True, True])

    def test_no_empty_or_reused_declaration(self):
        for exp in ([], [[]], [[17, 14]], [[11], [11]], [[-1]]):
            with self.assertRaises(ValueError):
                compare_streams('t', exp, self.found)

    def test_separated_segments(self):
        pieces = [('t', 10, 20, None), ('x', 15, 31, None), ('t', 30, 50, None)]
        self.assertEqual(intersection(pieces, 't', 20, 30), [])
        self.assertEqual(intersection(pieces, 't', 19, 31), [(19, 20), (30, 31)])
        self.assertEqual(intersection(pieces, 't', 21, 31), [(30, 31)])
        with self.assertRaises(ValueError):
            intersection(pieces, 't', 23, 23)
