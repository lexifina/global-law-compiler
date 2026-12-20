"""Run with verifier compiler/tests on the import path. All identities invented."""
import unittest
from fixtures.synth import build
from glcv.checks import run_all

class CourtContract(unittest.TestCase):
    def failures(self,b):
        return [x['check'] for x in run_all(b)[0] if not x['ok']]

    def test_clean(self):
        self.assertEqual([],self.failures(build()))

    def test_unique_part(self):
        for table,change in [('opinion',dict(opinion_type='majority')),('party',dict(role='state'))]:
            with self.subTest(table=table):
                b=build()
                b.tables[table].append(dict(b.rows(table)[0],**change))
                self.assertTrue(self.failures(b))

    def test_no_cross_text_evidence(self):
        for table,field in [('opinion','author_raw'),('opinion','joined_scope_raw'),('party','role_raw')]:
            with self.subTest(field=field):
                b=build()
                own=b.rows('party')[0]['name_span'][0]
                other=next(x['text_sha256'] for x in b.rows('text') if x['text_sha256']!=own)
                b.rows(table)[0][field]=[other,0,1]
                self.assertTrue(self.failures(b))

    def test_retrieval_utc(self):
        for stamp in ('2025-02-29T00:00:00Z','令和六年','2025-01-01T24:99:00Z'):
            with self.subTest(stamp=stamp):
                b=build()
                b.rows('acquisition')[0]['retrieved_at']=stamp
                self.assertTrue(self.failures(b))

if __name__=='__main__':unittest.main()
