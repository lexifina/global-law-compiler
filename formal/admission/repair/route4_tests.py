"""Hostile fixtures and independent endpoint comparisons against original producer code (not a reader)."""
from route4 import *
from reduce_kit import reduce
import unittest,ast,os
class Route(unittest.TestCase):
 def test_clock(self):
  a=dict(amount=1,period='day',start=-2,include_first=True,excluded_hours=1)
  b=dict(a,period='hour')
  for start in [-2,0,23,24]:
   for inc in [True,False]:
    c=dict(a,start=start,include_first=inc)
    for l,h,y in reduce('clocks',[-4,108],dict(a=c,b=b)):
     for x in range(l,h+1):
      ok=x>=start and (x-1)//24-start//24+int(inc)<=1
      self.assertEqual(y,ok!=(-2<=x<=0))
 def test_branches(self):
  self.assertEqual(reduce('chain',[0,2],dict(entries=[dict(to=t,when=[i,i])for i,t in enumerate(['q','r','unknown'])],nodes=dict(q='r',r='q'))),[[0,0,True],[1,1,True],[2,2,False]])
  self.assertEqual(reduce('circle',[1,4],dict(steps=[dict(yes=[[2,2]],no=[[2,3]],otherwise='invert'),dict(yes=[],no=[],otherwise='copy')])),[[1,1,True],[2,2,False],[3,3,False],[4,4,True]])
  self.assertEqual(reduce('impossible',[0,3],dict(rows=[[1,2],[2,5]])),[[0,0,False],[1,1,False],[2,2,True],[3,3,False]])
  self.assertRaises(Reject,reduce,'bands',[1,2],dict(rows=[[4,3]]))
 def test_grammar(self):
  for family,s in [('next','(and (= p__0 7) (= p__1 8) (= p__0 7) (= (- p__1 p__0) 1))'),('sum','(and (= p__0 7) (= p__1 8) (= (+ p__0 p__1) 15))')]:
   f=('w07:'if family=='next'else'w01:')+family
   self.assertTrue(fixed(f,s)[0]);self.assertFalse(fixed(f,s.replace('8','9'))[0]);self.assertRaises(Reject,fixed,f,s.replace('p__1','p__0'))
  self.assertFalse(fixed('w06:real','(and (= (/ 1.0 2.0) x) (<= (/ 1.0 2.0) x) (> (/ 2.0 4.0) x))')[0]);self.assertRaises(Reject,fixed,'w06:real','(and (= 5.0 x) (>= 4.0 x) (< 3.0 x))')
  for f,a,b,c in [('bounded',0,2,False),('bounded',2,2,True),('future',9,10,False),('future',10,10,True)]:self.assertEqual(fixed('detect:'+f,json.dumps([a,b,f]))[:2],(c,not c))
 def test_hostile(self):
  seen=set()
  for r in rows():
   f=r['family']
   if f in seen or not f.startswith(('kit:','w06:','detect:')):continue
   e=json.loads(r['evidence']);test=verify if f.startswith('kit:')else wave
   test(r);seen.add(f)
   if test==verify:e['attack']['global_hit']=not e['attack']['global_hit']
   elif f=='w06:real':e['r']='unsat'
   else:e['b']=not e['b']
   self.assertRaises(Reject,test,dict(r,evidence=json.dumps(e)))
  self.assertEqual(len(seen),14)
 def test_points(self):
  file=Path('../../kit/formal/replay.py');p=(file if file.exists()else Path('kit-replay.py')).read_bytes()
  need(H(p)=='22f043ee2c6517a28610557495ca04cf190d796286f1441097501b6422f6a2a1','producer drift')
  scope={};module=ast.parse(p);module.body=[d for d in module.body if isinstance(d,ast.FunctionDef)and d.name in {'deadline','point'}];exec(compile(module,str(file),'exec'),scope)
  n=m=w=0
  for row in rows():
   if not row['family'].startswith('kit:'):continue
   t=row['family'][4:];d,r=json.loads(row['statement']);key='eligible' if t=='impossible' else 'hit'
   k=iter(reduce(t,d,r));prev=d[0]-1;w+=d[1]-d[0]<150
   for lo,hi,sat in k:
    self.assertEqual(lo,prev+1);self.assertLessEqual(lo,hi);prev=hi;m+=1
    for x in (range(lo,hi+1) if hi-lo<150 else {lo,lo+1,hi-1,hi,(lo+hi)//2}):
     self.assertEqual(sat,scope['point'](t,r,x)[key]);n+=1
   self.assertEqual(prev,d[1])
  print(n,'point comparisons across',m,'cells including every point in at least',w,'small boxes')
if __name__=='__main__':unittest.main()
