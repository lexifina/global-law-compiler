"""Synthetic angles and adversarial packets, never deposited in the gate."""
import unittest,tempfile
from itertools import product
from test_q import allok
from q import BASE,EXTRA as HARD,KNOWN
from q3 import *
from review import *

class Angles(unittest.TestCase):
    def setUp(self):
        f=tempfile.TemporaryDirectory(dir='.');self.addCleanup(f.cleanup);self.root=Path(f.name)
        self.axes={a:dict(reviewer='observer',decision='approve',reason='test only',evidence=self.put(a.encode()),replacement=None) for a in AXES}
        self.packet=dict(id='fixture',kind='lean',producer='builder',receipt='0'*64,format='angles1',axes=self.axes,qualities={})
    def put(self,b):
        h=digest(b);(self.root/h).write_bytes(b);return h
    def go(self,**kw):
        r=self.packet|kw;k=r['kind']
        data=json.dumps(r).encode();pin=self.put(data)
        return assess3(k,allok(k),packet=dict(pin=pin,item='fixture',receipt='0'*64,root=self.root,producer='builder'))
    def test_veto(self):
        for kind in V2:
            v=allok(kind)
            for k in BASE+HARD[kind]:
                r=assess3(kind,v|{k:False});self.assertIn(k,r['failed']);self.assertEqual(r['q'],0)
            for c in KNOWN:self.assertEqual(assess3(kind,v,[c])['q'],0)
            for a in AXES:
                self.axes[a]['decision']='changes needed';self.assertEqual(self.go(kind=kind)['q'],0)
                self.axes[a]['decision']='approve'
        self.axes['reuse']['decision']='block'
        with self.assertRaises(ValueError):self.go()
        self.axes['reuse']['replacement']='reuse-me';self.assertEqual(self.go()['failed'],['audit','unique'])
    def test_pins(self):
        for x in [dict(id='x'),dict(receipt='f'*64),dict(other=1),dict(producer='fake'),dict(qualities={'bogus':True})]:
            with self.assertRaises(ValueError):self.go(**x)
        a=self.axes['scope'];b=self.axes['reuse']
        for x in [dict(reviewer='builder'),dict(reason=''),dict(evidence=b['evidence']),dict(decision='ok')]:
            with self.assertRaises(ValueError):self.go(axes=self.axes|dict(scope=a|x))
        (self.root/a['evidence']).write_bytes(b'changed')
        with self.assertRaises(ValueError):self.go()
    def test_points(self):
        s=SPECIAL|WEIGHTS
        for k in V2:
            self.assertEqual(100,sum(POINTS[k].values()))
            for flags in product([0,1],repeat=len(s)):
                qual={a:self.put(a.encode())for a,b in zip(s,flags) if b}
                r=self.go(kind=k,qualities=qual)
                self.assertEqual(r['q'],85+sum(s[a]for a in qual))
                self.assertLessEqual(r['q'],r['v2_q']);self.assertTrue(r['excellent'])
            for flags in product([False,True],repeat=6):
                v=allok(k)|dict(zip(list(V2[k])[:6],flags));r=assess3(k,v);old=assess2(k,v)
                self.assertEqual(r['v2_q'],old['q']);self.assertLessEqual(r['q'],old['q'])
                self.assertEqual(old['failed'],r['failed']);self.assertEqual(r['excellent'],not r['failed'] and r['q']>=80)
    def test_sealed(self):
        from q import assess
        for k in V2:
            for flags in product([False,True],repeat=6):
                v=allok(k)|dict(zip(list(V2[k])[:6],flags))
                for codes in [[],['L004']]:self.assertEqual(sealed3(k,assess(k,v,codes)),assess3(k,v,codes))
            for bad in [dict(q=99),dict(version='v2'),dict(failed=['L001']),dict(excellent=1),dict(points={})]:
                with self.assertRaises(ValueError):sealed3(k,assess(k,allok(k))|bad)
