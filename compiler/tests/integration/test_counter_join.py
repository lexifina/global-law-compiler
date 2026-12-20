"""A promoted path isn't a snapshot; counts alone aren't an object pin."""
import unittest

if __package__:
    from .counter_join import reconcile, tally
else:
    from counter_join import reconcile, tally


class CounterJoin(unittest.TestCase):
    def setUp(self):
        self.r = dict(nodes=8, provisions=1, references=0, sha_ok=True,
                      stated_basis='source', stated=0)
        self.key = 'source-v1:90:1000000010'
        self.a = [1, 0, 8, 1, 0]

    def test_declared_zero(self):
        self.assertEqual(tally([self.r]), self.a)
        self.assertEqual(tally([dict(self.r, stated=1)])[1], 1)

    def test_non_source_is_not_an_independent_count(self):
        self.assertEqual(tally([dict(self.r, stated_basis='derived')])[1], 1)
        self.assertEqual(tally([dict(self.r, stated=None, unparsed=1)])[1], 0)

    def test_missing_is_not_zero(self):
        self.assertEqual(reconcile(None, (0, 0), [0]*5), 'absent')

    def test_same_key_changed_totals(self):
        b = [1, 0, 8, 1, 1]
        self.assertEqual(reconcile([self.key, b], (90, 1000000010), self.a), 'stale totals')

    def test_copy_may_lose_subsecond_precision(self):
        self.assertEqual(reconcile([self.key, self.a], (90, 1000000000), self.a),
                         'seconds and totals')
        self.assertEqual(reconcile([self.key, self.a], (90, 1000000009), self.a),
                         'totals only')

    def test_equal_counts_do_not_certify_bytes(self):
        self.assertEqual(reconcile([self.key, self.a], (90, 1000000010), self.a),
                         'stamp and totals')
        self.assertEqual(reconcile([self.key, self.a], (91, 1000000010), self.a),
                         'totals only')

    def test_different_generation_payload(self):
        self.assertEqual(reconcile([self.key, self.a], (85, 1), [2]*5), 'different')

    def test_schema_change(self):
        with self.assertRaises(ValueError):
            reconcile(['old:90:10', self.a], (90, 10), self.a)
