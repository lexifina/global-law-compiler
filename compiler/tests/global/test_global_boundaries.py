"""Verifier-side evidence tests, independent of the identity package."""
import unittest
from fixtures.synth import build
from glcv.checks import run_all


def failed(bundle):
    return [x['check'] for x in run_all(bundle)[0] if not x['ok']]


def layer(bundle):
    return next(t for t in bundle.rows('text') if t['method']=='text_layer')


class Printed(unittest.TestCase):
    def test_fixture(self):
        b=build()
        self.assertEqual([], failed(b))
        t=layer(b)
        size=len(b.blobs[t['text_sha256']])
        self.assertEqual([[1,0,size]], t['page_map'])

    def test_printed_number(self):
        b=build()
        t=layer(b)
        t['page_map']=[[20155,0,len(b.blobs[t['text_sha256']])]]
        self.assertEqual([], failed(b))

    def test_corrupt(self):
        b=build()
        t=layer(b)
        data=b.blobs[t['text_sha256']]
        n=len(data)
        mid=data.index('ä'.encode())+1
        for pages in ([[0,n,1]], [[1,0,n-1]], [[1,0,n+1]], [[True,0,n]],
                      [[1,0,2],[2,1,n]], [[1,0,2],[2,3,n]], [[1,0,mid],[2,mid,n]],
                      [[1,0,2],[1,2,n]], [[1,0,n,2]]):
            with self.subTest(pages=pages):
                b=build()
                layer(b)['page_map']=pages
                self.assertTrue(failed(b))


class Header(unittest.TestCase):
    def test_foreign_owner(self):
        for defect in ('both','one','name'):
            with self.subTest(defect=defect):
                b=build()
                # Isolate this mutation even while the page fixture needs repair.
                t=layer(b)
                t['page_map']=[[1,0,len(b.blobs[t['text_sha256']])]]
                a,z=b.rows('party')
                if defect=='both':
                    a['role_raw'],z['role_raw']=z['role_raw'],a['role_raw']
                elif defect=='one':
                    a['role_raw']=z['role_raw']
                else:
                    a['role_raw']=a['name_span']
                self.assertIn('K03_parties',failed(b))
