"""A rebuild may replace all occurrence ids, even under the same address."""
from unittest import TestCase

if __package__:
    from .location_churn import changes
else:
    from location_churn import changes


class LocationChurn(TestCase):
    def setUp(self):
        self.a = ('w', 'section 2', 'e1', 'p1')
        self.b = ('w', 'section 3', 'e1', 'p2')
        self.c = ('w', 'section 2', 'e1', 'p2')

    def test_rename_or_reuse(self):
        totals, cases = changes([self.a], [self.c])
        self.assertEqual(totals['renamed'], 1)
        self.assertEqual(totals['reused'], 0)
        self.assertTrue(cases)
        totals, cases = changes([self.a, self.b], [self.c])
        self.assertEqual(totals['renamed'], 1)
        self.assertEqual(totals['reused'], 1)
        self.assertTrue(cases)

    def test_distinct_keys_and_row_multiplicity(self):
        totals, _ = changes([self.a, self.a, self.b], [self.b, self.a])
        self.assertEqual((totals['retained'], totals['lost rows']), (2, 1))
        self.assertFalse(totals['renamed'])

    def test_exclude_ambiguous_and_incomplete(self):
        incomplete = ('w', None, 'e1', 'p3')
        totals, _ = changes([self.a, self.c, incomplete], [self.a, incomplete])
        self.assertEqual(totals['ambiguous'], 1)
        self.assertEqual(totals['incomplete rows'], 2)
        self.assertEqual(totals['retained'], 0)

    def test_edit_not_counted_as_key_churn(self):
        totals, _ = changes([self.a], [('w', 'section 2', 'e2', 'p2')])
        self.assertEqual(totals['common'], 0)
        self.assertEqual(totals['renamed'], 0)
