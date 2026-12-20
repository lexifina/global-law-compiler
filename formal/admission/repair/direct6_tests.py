from direct6 import *
import unittest
class Check(unittest.TestCase):
 def check(self,decl,sat,q):
  t,D=parse('test',f'(assert {q})',decl);b,_,w,_=reduce6(t,D);self.assertIs(b,sat)
  if b:self.assertIs(calc6(t,w),True)
 def test_mod(self):
  h='(declare-const c Int)'
  for i in (1,72,99,100,101,102):self.check(h,i>100,f'(and (> c 0) (< c {i}) (= (mod c 100) 0))')
  with self.assertRaises(Reject):self.check(h,True,'(= (mod c 101) 0)')
 def test_gap(self):
  for k in range(-5,4):
   for s in ('Real','Int'):
    self.check(f'(declare-const v {s})',s=='Real',f'(and (< (- 0 {abs(k)}) v) (< v (- 1 {abs(k)})))')
 def test_paths(self):
  h=' '.join(f'(declare-const {v} Real)'for v in ['r','a','x'])
  for i in range(30):
   for j in (48-i,72-i,73-i):
    self.check(h,i+j>72,f'(and (<= 0 r {j}) (<= r a (+ r {i})) (< 72 x a))')
  with self.assertRaises(Reject):self.check(h,True,'(and (< 72 x a) (<= r a (+ r 0.3)))')
 def test_cut(self):
  with self.assertRaises(Reject):self.check('(declare-const k Int)',True,'(= (* k k) 4)')
  self.check('(declare-const k Int)',True,'(= (+ k 8) 0)')
  self.check('(declare-const k Int)',False,'(= (* 10 k) 19)')
 def test_tamper(self):
  r=next(r for r in rows() if r['family']=='nation:N6');e=json.loads(r['evidence']);e['r']='sat'if e['r']=='unsat'else'unsat';
  with self.assertRaises(Reject):replay6(r|dict(evidence=json.dumps(e)))
  with self.assertRaises(Reject):replay6(r|dict(statement=r['statement'].replace('72','73')))
 def test_coverage(self):
  ids=lambda f:{x['id']for x in map(json.loads,gzip.open(f+'.gz'))}
  a,b=ids('direct6'),ids('route4');rr=list(rows());self.assertEqual(len(a&b),60)
  unknown=[r for r in rr if r['id']not in a|b];print('outside',collections.Counter(r['family'].split(':')[0]for r in unknown))
  self.assertEqual(len(unknown),239);self.assertTrue(all(r['family'].startswith(('bench:','many:'))for r in unknown))
if __name__=='__main__':unittest.main()
