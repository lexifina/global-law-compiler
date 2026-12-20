import unittest

from .column import column_owners


class Columns(unittest.TestCase):
    def setUp(self):
        self.a = ('a', 't')
        self.b = ('b', 't')
        self.probes = {self.a: [(10, 14), (33, 35)], self.b: [(10, 14)]}
        self.rows = [('a', 'h', 'provision', [('t', 10, 27, None)]),
                     ('a', 'i', 'unparsed', [('t', 29, 38, None)]),
                     ('b', 'j', 'provision', [('t', 1, 23, None)])]

    def test_preserve_all_occurrences(self):
        self.assertEqual(column_owners(self.probes, self.rows[::-1]), {
            self.a: [('start', 'h'), ('marked', 'i')],
            self.b: [('inside', 'j')]})

    def test_no_envelope_credit(self):
        rows = self.rows[1:] + [
            ('a', 'root', 'instrument', [('t', 0, 100, None)]),
            ('a', 'd', 'division', [('t', 10, 38, None)]),
            ('a', 'n', 'provision', [('t', 2, 10, None), ('t', 14, 20, None)]),
            ('a', 'v', 'provision', [('z', 10, 14, None)])]
        self.assertEqual(column_owners(self.probes, rows)[self.a][0], ('absent', None))

    def test_partial_or_duplicate(self):
        rows = [('a', 'h', 'provision', [('t', 10, 11, None)])]
        self.assertEqual(column_owners(self.probes, rows)[self.a][0], ('split', 'h'))
        self.assertEqual(column_owners(self.probes, rows + self.rows)[self.a][0],
                         ('multiple', None))

    def test_continuation_not_start(self):
        rows = [('a', 'h', 'provision', [('t', 3, 6, None), ('t', 10, 16, None)])]
        self.assertEqual(column_owners(self.probes, rows)[self.a][0], ('inside', 'h'))

    def test_invalid(self):
        for p in ({}, {self.a: []}, {self.b: [(3, 3)]}, {self.b: [(0, 1)] * 2}):
            with self.assertRaises(ValueError):
                column_owners(p, self.rows)
