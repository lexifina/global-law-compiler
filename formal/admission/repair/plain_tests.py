import unittest
from plain import *
class Tests(unittest.TestCase):
 def test_singletons(self):
  for lo,hi,hit,eligible in [(1,5,True,False),(1,2,True,False),(1,1,False,False)]:
   a,b=[2,2],[5,5];d=[lo,hi]
   self.assertEqual(calc('kit:limits',json.dumps([d,dict(mode='either',a=[a],b=[b])]))[0],hit)
   self.assertEqual(calc('kit:impossible',json.dumps([d,dict(rows=[a,b])]))[0],eligible)
  for a in ([[1,2]],[[1,1],[3,3]],[[True,True]]):
   with self.assertRaises(Reject):calc('kit:limits',json.dumps([[0,8],dict(a=a,b=[[1,1]],mode='either')]))
 def test_polarity(self):
  self.assertEqual(calc('kit:impossible','[[0,1],{"rows":[[1,1],[1,1]]}]')[:2],(True,False))
  self.assertEqual(calc('detect:same','[8,7,"same"]')[:2],(False,True))
 def test_no_prefix(self):
  f='(and (= p__0 1) (= p__1 2) (distinct p__0 p__1))'
  self.assertTrue(calc('w07:distinct',f)[0]);self.assertFalse(calc('w07:distinct',f.replace(' 2',' 1'))[0])
  for t in [f+' false',f.replace('p__1','p__0')]:
   with self.assertRaises(Reject):calc('w07:distinct',t)
 def test_fault(self):
  r=dict(id='w01:equal:XX',family='w01:equal',statement='(and (= n 3) (= n 4))',evidence=json.dumps(dict(double=[dict(status='sat',second='sat')],r='sat')))
  with self.assertRaises(Reject):check(r)
if __name__=='__main__':unittest.main()
