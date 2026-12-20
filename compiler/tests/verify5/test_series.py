import unittest

from .series import Series, inspect_series


class SecondarySeries(unittest.TestCase):
    def setUp(self):
        # Printed contents: 42, 49. The second series uses a new numbering.
        self.sources = [Series(0, 32, (('1', 7), ('2', 19))),
                        Series(32, 98, (('1', 59), ('1A', 69), ('2', 81)))]
        self.rows = [('a', '1', [(7, 14)]), ('b', '2', [(19, 32)]),
                     ('c', '1', [(59, 67)]), ('d', '1A', [(69, 80)]),
                     ('e', '2', [(81, 91), (93, 98)])]

    def score(self, rows):
        return inspect_series(self.sources, rows)

    def test_all_series_in_source_order(self):
        self.assertEqual(self.score(self.rows[::-1]), [[], []])

    def test_later_sequence_silently_absorbed(self):
        rows = self.rows[:1] + [('b', '2', [(19, 110)])]
        self.assertEqual(self.score(rows), [[('spill', 'b', 19, 110)],
                                          [('missing', '1', 59), ('missing', '1A', 69),
                                           ('missing', '2', 81)]])

    def test_equal_totals_wrong_occurrence(self):
        rows = self.rows[:2] + [('c', '1', [(42, 43)])] + self.rows[3:]
        self.assertEqual(self.score(rows), [[], [('missing', '1', 59), ('extra', 'c', 42)]])

    def test_duplicate_number_wrong_position(self):
        rows = self.rows[:-1] + [('e', '1', [(81, 98)])]
        self.assertEqual(self.score(rows), [[], [('label', 'e', '2', '1', 81)]])

    def test_remote_tail_and_crossing_next(self):
        rows = self.rows[:-1] + [('e', '2', [(81, 98), (111, 125)])]
        rows[0] = ('a', '1', [(7, 14), (21, 25)])
        self.assertEqual(self.score(rows), [[('spill', 'a', 21, 25)], [('spill', 'e', 111, 125)]])

    def test_hidden_duplicate(self):
        rows = self.rows + [('f', '1', [(59, 65)])]
        self.assertEqual(self.score(rows), [[], [('ambiguous', 59, ('c', 'f'))]])

    def test_adjacent_attachment_excluded_only_if_disjoint(self):
        self.assertEqual(self.score(self.rows + [('f', '1', [(98, 112)])]), [[], []])
        with self.assertRaises(ValueError):
            inspect_series(self.sources[1:], [('b', '2', [(19, 36)])])

    def test_bad_witness(self):
        for sources in ([], self.sources * 2, [Series(5, 8, ())],
                        [Series(1, 3, (('1', 3),))],
                        [Series(0, 8, (('1', 3), ('1A', 3)))]):
            with self.assertRaises(ValueError):
                inspect_series(sources, [])

    def test_bad_provision(self):
        for row in [('a', '2', [(42, 44)]), ('f', '2', []),
                    ('f', '2', [(7, 8), (2, 3)]), ('f', '2', [(7, 7)])]:
            with self.assertRaises(ValueError):
                self.score(self.rows + [row])
