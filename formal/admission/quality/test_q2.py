"""Synthetic gate-only regression inputs. No admission or producer submissions."""
from itertools import product
import unittest
from test_q import allok
from q import assess,BASE,EXTRA,KNOWN
from q2 import V1,assess2,POINTS,SPECIAL
class Delta(unittest.TestCase):
    def test_delta(self):
        for kind,parts in V1.items():
            self.assertEqual(sum(POINTS[kind].values()),100)
            for bits in product((False,True),repeat=len(parts)):
                v=allok(kind)|dict(zip(parts,bits));prior=assess(kind,v)
                r=assess2(kind,v);self.assertEqual(prior['failed'],r['failed'])
                self.assertLessEqual(r['q'],prior['q']);self.assertEqual(r['v1_q'],prior['q'])
                self.assertEqual(r['excellent'],not r['failed'] and r['q']>=80)
                for flags in product((False,True),repeat=len(SPECIAL)):
                    qs=tuple(k for k,f in zip(SPECIAL,flags) if f)
                    if qs and (r['failed'] or prior['q']==r['q']):
                        with self.assertRaises(ValueError):assess2(kind,v,qualities=qs)
                    else:
                        x=assess2(kind,v,qualities=qs)
                        self.assertEqual(x['q'],r['q']+sum(SPECIAL[k] for k in qs))
                        self.assertLessEqual(x['q'],prior['q'])
                        self.assertEqual(x['excellent'],not x['failed'] and x['q']>=80)
    def test_veto(self):
        for kind in V1:
            v=allok(kind)
            for k in BASE+EXTRA[kind]:
                for x in [v|{k:False},{i:j for i,j in v.items()if i!=k}]:
                    r=assess2(kind,x);self.assertEqual(r['failed'],assess(kind,x)['failed']);self.assertEqual(r['q'],0)
            for c in KNOWN:self.assertEqual(assess2(kind,v,[c])['q'],0)
            for qs in [dict(program=True),('program','program'),('mod',),[1],(True,),None]:
                with self.assertRaises(ValueError):assess2(kind,v,qualities=qs)
    def test_marginal(self):
        v=allok('z3')|dict(replay=False,used=False)
        self.assertEqual(assess('z3',v)['q'],80)
        self.assertEqual(assess2('z3',v)['q'],70)
        self.assertFalse(assess2('z3',v,qualities=('memoize','program'))['excellent'])
        self.assertTrue(assess2('z3',v,qualities=tuple(SPECIAL))['excellent'])
