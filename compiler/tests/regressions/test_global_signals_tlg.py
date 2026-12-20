"""Table 16 printed signals and table 15 joined case attribution."""
import unittest
from fixtures.synth import build
from glcv.checks import run_all


class Attribution(unittest.TestCase):
    def failures(self,b):
        return [x['check'] for x in run_all(b)[0] if not x['ok']]

    def test_baseline(self):
        self.assertFalse(self.failures(build()))

    def test_decision_link(self):
        for rid in ('ref-d1','ref-d2'):
            for defect in ('foreign','empty'):
                with self.subTest(rid=rid,defect=defect):
                    b=build()
                    r=next(x for x in b.rows('reference') if x['ref_id']==rid)
                    own=r['span'][0]
                    other=next(x['text_sha256'] for x in b.rows('text') if x['text_sha256']!=own)
                    r['signal_raw']=[other,0,1] if defect=='foreign' else [own,0,0]
                    self.assertTrue(self.failures(b))

    def test_join(self):
        b=build()
        b.rows('party')[0]['docket']='unlisted-case'
        self.assertTrue(self.failures(b))

    def test_missing_role_evidence(self):
        b=build()
        r=b.rows('party')[0]
        r.pop('role_raw',None)
        r['role']='appellant'
        self.assertTrue(self.failures(b))


if __name__=='__main__':
    unittest.main()
