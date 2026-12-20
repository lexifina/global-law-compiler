import unittest

from .operational import evidence, measure, index_thresholds, validate_pair


class Operational(unittest.TestCase):
    def setUp(self):
        self.pin = dict(commit='a'*40, branch='branch', harness='b'*40, identity='c'*40)
        self.stores = [[{'tree_id': k} for k in ('one', 'two')] for _ in range(2)]
        self.sources = [{'tree_id': t, 'id': i} for i, t in enumerate(('one', 'two'))]

    def pair(self):
        validate_pair(self.pin['commit'], [self.pin]*2, [0, 1], self.sources, self.stores)

    def test_alias_or_wrong_pin(self):
        self.pair()
        self.stores[1] = self.stores[0]
        with self.assertRaises(ValueError):
            self.pair()
        with self.assertRaises(ValueError):
            validate_pair('d'*40, [self.pin]*2, [0, 1], self.sources, self.stores[::-1])

    def test_duplicates_or_missing_tree(self):
        self.sources[1]['tree_id'] = 'one'
        with self.assertRaises(ValueError):
            self.pair()
        self.sources[1]['tree_id'] = 'two'
        self.stores[1][1]['tree_id'] = 'three'
        with self.assertRaises(ValueError):
            self.pair()

    def test_draw_membership(self):
        self.sources[1]['id'] = 9
        with self.assertRaises(ValueError):
            self.pair()

    def test_pinned_evidence(self):
        self.assertTrue(evidence(self.pin, self.pin.copy()))
        for k in self.pin:
            with self.assertRaises(ValueError):
                evidence(self.pin, dict(self.pin, **{k: 'd'*40}))

    def test_nonempty_checks_only(self):
        self.assertEqual(measure(dict(ok=True, num=0, den=0)), 'unexercised')
        self.assertEqual(measure(dict(ok=True, num=1, den=1)), 'pass')
        self.assertEqual(measure(dict(ok=True, num=0, den=1)), 'fail')
        self.assertEqual(measure(dict(ok=False, num=0, den=0)), 'fail')
        with self.assertRaises(ValueError):
            measure(dict(ok=True, num=2, den=1))

    def test_no_prior_credit(self):
        old = dict(checks={'C': dict(threshold='all', value=4, **{'pass': True}),
                           'sample_s00_C': dict(value=4)})
        rows = index_thresholds({'archival': old}, {'C': 'larger scope needed'})
        self.assertEqual(list(rows), ['C'])
        self.assertIs(rows['C']['pass'], False)
        self.assertNotIn('value', rows['C'])
        self.assertEqual(rows, index_thresholds(old, {'C': 'larger scope needed'}))
        with self.assertRaises(KeyError):
            index_thresholds(old, {})
