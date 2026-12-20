"""A progress counter may select neither the latest nor an existing cut."""
import unittest

if __package__:
    from .exposure import rollup
else:
    from exposure import rollup


class Exposure(unittest.TestCase):
    def row(self, n, p, suffix='s00'):
        return (f'/data/lint/ast-store/glc-a/gen{n}/{suffix}/stats.jsonl',
                ('time', [8, 6, 50, p, 0]))

    def test_pin_is_not_maximum(self):
        r = rollup([self.row(4, 5), self.row(3, 3), self.row(3, 3, 's01')],
                   {'glc-a': [3, 4]})['glc-a']
        self.assertEqual((r['visible'], r['latest']), (3, 4))
        self.assertEqual(r['counts'][3], [2, 16, 12, 100, 6, 0])

    def test_numeric_tie_decisions(self):
        r = rollup([self.row(9, 0), self.row(10, 0)], {'glc-a': [9, 10]})
        self.assertEqual(r['glc-a']['visible'], 10)

    def test_missing_frame_and_retired(self):
        r = rollup([self.row(2, 20)], {'glc-a': [3], 'glc-b': [3], 'glc-c': []})
        self.assertIsNone(r['glc-a']['visible'])
        self.assertEqual(r['glc-a']['outside'], [2])
        self.assertIsNone(r['glc-b']['visible'])
        self.assertIsNone(r['glc-c']['latest'])

    def test_bad_paths_or_double_count(self):
        for rows in [[self.row(2, 1, '../s02')], [self.row(2, 3)] * 2,
                     [self.row(2, 1, 'be/s01')]]:
            with self.assertRaises(ValueError):
                rollup(rows, {'glc-a': [2]})
