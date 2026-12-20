"""Regression for reporting denominators across mixed layouts."""
from unittest import TestCase

if __package__:
    from .stats_frame import audit, attempts
else:
    from stats_frame import audit, attempts


flat = 'glc-p1-uk/gen7/s00'
nested = 'glc-f-courts/gen2/br-stj/s00'


class FrameTests(TestCase):
    def test_flat_consumer_misses_units(self):
        rows = [(flat, 2, True), (nested, 4, True),
                ('glc-p9-lang/gen7/be/s00', 6, True),
                ('glc-f-courts-repo/gen1/in-hc-sikkim/s00', 8, True)]
        report = audit(rows, 'glc-*/gen*/s*/stats.jsonl')
        self.assertEqual(report['glc-p1-uk']['matched_trees'], 2)
        self.assertEqual(sum(c['missed_trees'] for c in report.values()), 18)
        self.assertEqual(sum(c['missed'] for c in report.values()), 3)

    def test_one_generation_level_table(self):
        key = "glc-p2-ee/gen3"
        self.assertEqual(audit([(key, 5, True)], "glc-*/gen*/s*/stats.jsonl")["glc-p2-ee"]["missed_trees"], 5)
        with self.assertRaises(ValueError):
            audit([("glc-p1-uk/gen7", 7, True)], "*")

    def test_absent_distinct_from_unselected(self):
        r = audit([(nested, 11, False)], 'glc-*/gen*/*/s*/stats.jsonl')
        self.assertEqual(dict(r['glc-f-courts']), dict(absent=1, absent_trees=11))

    def test_no_directory_expansion(self):
        for name in ['glc-f-test/gen1/.incoming/s00', flat + '.part',
                     flat.replace('gen7', 'gen7c'), flat + '/..', '/' + flat,
                     'glc-f-courts/gen1/' + 'coe-' + 'ecthr/s00',
                     'glc-p1-uk/gen7/other/s00', nested.replace('/', '//', 1)]:
            with self.subTest(name=name), self.assertRaises(ValueError):
                audit([(name, 3, True)], '*')

    def test_no_multiple_credit(self):
        with self.assertRaises(ValueError):
            audit([(flat, 1, True)] * 2, '*')

    def test_error_record_not_a_tree(self):
        r = attempts([dict(sha_ok=False), dict(error='skipped'), dict(sha_ok=True)], 2)
        self.assertEqual((r['rows'], r['errors'], r['extra'], r['residual']), (3, 1, 1, 0))
        self.assertEqual(attempts([dict(error='skipped')], 1)['residual'], -1)

    def test_bijective_even_when_counts_cancel(self):
        if __package__:
            from .stats_frame import reconcile
        else:
            from stats_frame import reconcile
        r = reconcile([{'tree_id': 'a'}, {'tree_id': 'a'}, {'tree_id': 'z'}],
                      ['a', 'b', 'c'], bool)
        self.assertEqual((r['duplicate'], r['unknown'], r['unreported']), (1, 1, 2))
        r = reconcile([{'tree_id': 'a'}, {'tree_id': None, 'ok': True}, {}],
                      ['a'], lambda row: row.get('ok'))
        self.assertEqual((r['no_id'], r['positive_without_id'], r['matched']), (2, 1, 1))
        with self.assertRaises(ValueError):
            reconcile([], ['a', 'a'], bool)
