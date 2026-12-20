"""Negative template tests. No producer assertions accepted as admissions."""
import unittest,copy
from boundary import *

def toy():
 raw={'c':'§ 1 2'.encode()}
 def r(a):return field(raw,'c',3+a*2,4+a*2,'number',1+a)
 f=[r(0),r(1)]
 edges={'a':['text'],'b':['text'],'statement':['a','b'],'observed':['statement'],
        'reference':['text'],'expected':['reference'],'review':['observed','expected']}
 return dict(raw=raw,a=f,b=copy.deepcopy(f),graph=edges)

class Failures(unittest.TestCase):
 def test_valid(self):
  self.assertIsNone(screen(**toy()))
 def test_input(self):
  for k,v in [('sha','bad'),('slice','bad'),('role','list'),('value',3),('value',True),('start',4),('end',5),('file','other')]:
   d=toy();d['b'][0][k]=v
   with self.subTest(k=k),self.assertRaises(Stop):screen(**d)
  d=toy();d['raw']['c']+=b' '
  with self.assertRaises(Stop):screen(**d)
  d=toy();d['a'].pop()
  with self.assertRaises(Stop):screen(**d)
  d=toy();d['a']=d['b']=[]
  with self.assertRaises(Stop):screen(**d)
 def test_transitive(self):
  for sink,source in [('a','b'),('b','a'),('observed','expected'),('statement','expected'),('reference','a'),('expected','observed'),('reference','statement'),('review','unknown'),('statement','review'),('text','reference')]:
   d=toy();g=d['graph'];g['tmp']=[source];g.setdefault(sink,[]).append('tmp')
   with self.subTest(sink=sink,source=source),self.assertRaises(Stop):screen(**d)
  d=toy();g=d['graph'];g.update(shared=['text'],a=['shared'],b=['shared'])
  with self.assertRaises(Stop):screen(**d)
  d=toy();d['graph']['statement']=['a']
  with self.assertRaises(Stop):screen(**d)
 def test_witness_keys(self):
  ds=[('live',i)for i in range(100)];self.assertEqual(distinct(ds),100)
  with self.assertRaises(Stop):distinct(ds[1:]+ds[1:])
  with self.assertRaises(Stop):distinct(ds[1:]+[('test',0)])
 def test_controls(self):
  ds=[(str(i),False,True,False,False,True,False) for i in range(20)]
  check_twins(ds)
  for tail in [[],ds[:1],[('19',False,True,False,False,False,False)],[('19',False,True,False,False,True,True)],[('19',False,True,False,False,1,False)],[('19',True,True,True,True,True,True)]]:
   with self.assertRaises(Stop):check_twins(ds[:-1]+tail)
 def test_preflight(self):
  self.assertEqual(route('fixed'),'plain');self.assertEqual(route('unknown'),'hold')
  self.assertEqual(route('time'),'audit');self.assertEqual(route('PASS'),'hold')
if __name__=='__main__':unittest.main()
