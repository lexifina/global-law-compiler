"""One citation across two forms; an ambiguity is not two copies of one key."""
import unittest
from fixtures.synth import build
from glcv.checks import run_all


def checks(change):
    b = build()
    change({r['ref_id']: r for r in b.rows('reference')})
    return [r['check'] for r in run_all(b)[0] if not r['ok']]


class Coverage(unittest.TestCase):
    def test_reference_controls(self):
        self.assertEqual([], checks(lambda refs: None))
        self.assertEqual([], checks(lambda refs: refs['ref-1'].update(
            resolution='ambiguous', explanation=None, candidates=['w:ee/a', 'w:ee/b'])))

    def test_one_candidate(self):
        for key in ('ref-1', 'ref-2'):
            with self.subTest(key=key):
                def change(refs):
                    refs[key].update(resolution='ambiguous', target_instrument=None,
                                     explanation=None, candidates=['w:ee/a']*2)
                self.assertIn('C05_references', checks(change))

    def test_parallel_work(self):
        def change(refs):
            refs['ref-d1']['target_instrument'] = 'w:ee/external-a'
            refs['ref-d2']['target_instrument'] = 'w:ee/external-b'
        self.assertTrue(checks(change))

    def test_partial_ecli(self):
        for cut in (1, 2, 3, 5):
            with self.subTest(cut=cut):
                def change(refs):
                    t, s, e = refs['ref-d1']['span']
                    refs['ref-d1']['span'] = [t, s, e-cut]
                self.assertIn('K06_decision_citations', checks(change))
