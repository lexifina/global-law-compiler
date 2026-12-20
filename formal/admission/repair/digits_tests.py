from digits import *
import unittest,copy,random

def record(t):
 h=H(t.encode());return literal(dict(text=t,ref=dict(file='in-memory',start=0,end=len(t.encode()),size=len(t.encode()),span=h,sha=h),key=h))
class Tests(unittest.TestCase):
 def test_tamper(self):
  u=record('§ 𝟏7 — 5');doc=u['source']['locator'];self.assertEqual(stream(u,doc)[0][0].v,17)
  for k,v in [('value','17'),('start_byte',2),('end',1)]:
   r=copy.deepcopy(u);r['fields'][0][k]=v
   with self.assertRaises(Reject):stream(r,doc)
  with self.assertRaises(Reject):stream(record('§ 𝟏7 — 6'),doc)
  u['fields'].pop()
  with self.assertRaises(Reject):stream(u,doc)
 def test_reparse(self):
  u=sources();n=0;seen=set()
  # Fixed-slot twins generated on the raw text by a separate byte scanner.
  # No original stream, paired side, chooser, query or prediction in this loop.
  tests=[]
  for k in sorted(u,key=lambda k:H(('hostile2'+k).encode())):
   r=u[k];ref=r['source']['locator'];a=r['text'].encode()
   if ref['start']or ref['end']!=ref['size']or ref['sha']in seen:continue
   m=re.search(rb'(?<![0-9])([1-8])([0-9]*)(?![0-9])',a)
   if not m:continue
   i,j=m.span();raw=int(m[0]);step=10**(j-i-1);seen.add(ref['sha'])
   for txt,y in [(a,raw),(a+b' ',raw),(a[:i]+bytes([a[i]+1])+a[i+1:],raw+step)]:
    tests.append((txt,i,j,y))
   if len(tests)==384:break
  self.assertEqual(len(tests),384)
  random.Random('twins2').shuffle(tests)
  for txt,i,j,y in tests:
   r=record(txt.decode());a,fields=stream(r,r['source']['locator'])
   slot,=[k for k,z in enumerate(fields) if z['start_byte']==i and z['end_byte']==j]
   self.assertEqual((a[slot].v,int(fields[slot]['value'])),(y,y))
if __name__=='__main__':unittest.main()
