"""Negative control suite for the reducer, synthetic vectors only."""
import unittest
from q import *
def allok(kind):
    d=dict.fromkeys(set(BASE+EXTRA[kind])|set(POINTS[kind]),True)
    if kind=='z3':d['strength']='time'
    return d
class Q(unittest.TestCase):
    def test_vetoes(self):
        for kind in POINTS:
            v=allok(kind); self.assertEqual(assess(kind,v)['q'],100)
            for k in BASE+EXTRA[kind]:
                for x in [v|{k:False},{i:j for i,j in v.items()if i!=k}]:
                    r=assess(kind,x);self.assertFalse(r['excellent']);self.assertIn(k,r['failed']);self.assertEqual(r['q'],0)
            for c in KNOWN:self.assertEqual(assess(kind,v,[c])['q'],0)
    def test_threshold(self):
        v=allok('z3')|dict(replay=False,used=False)
        self.assertTrue(assess('z3',v)['excellent']);self.assertEqual(assess('z3',v)['q'],80)
        for s in STRENGTHS:self.assertEqual(assess('z3',v|dict(strength=s))['q'],80)
        for s in ('plain','','test','ground'):self.assertEqual(assess('z3',v|dict(strength=s))['q'],0)
        self.assertEqual(assess('z3',allok('z3')|dict(binding=False))['q'],75)
        self.assertFalse(assess('lean',allok('lean')|dict(faithful=False))['excellent'])
    def test_types(self):
        for d in [dict(search=1),dict(search='false'),dict(ok=True),dict(strength=[]),dict(q=100)]:
            with self.assertRaises(ValueError):assess('z3',d)
        with self.assertRaises(ValueError):assess('lean',{},['X'])
if __name__=='__main__':unittest.main()
