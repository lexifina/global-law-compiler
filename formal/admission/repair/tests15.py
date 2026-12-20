import unittest
from capture15 import *
from controls15 import generated,match
from locate15 import locate
from receipts import Reject
class Edits(unittest.TestCase):
 def test_drift(self):
  b=b'u\n1234';self.assertEqual(pinpoint(b,H(b),'u',b'234')['start'],3)
  for x,y,z in [(H(b),'u',b'123'),(H(b),'v',b'1234')]:
   with self.assertRaises(Reject):pinpoint(b+b'0',x,y,z)
  with self.assertRaises(Reject):pinpoint(b,H(b),'v',b'12')
 def test_repeat(self):
  b=b'u\n12341234'
  with self.assertRaises(Reject):pinpoint(b,H(b),'u',b'12')
 def test_fixture(self):
  q=dict(doc=dict(file='unit',sha=H(b'abc'),start=0,end=3),second=None)
  self.assertEqual(match(q,[('abc',None)])[0]['size'],3)
  for s in [('abd',None),('abc','abc')]:
   with self.assertRaises(Reject):match(q,[s])
 def test_phrase(self):
  p=json.loads(Path('stage5.json').read_bytes());i=next(iter(json.loads(Path('locations15.json').read_bytes())));x=p[i.replace('real:','')][0]
  with self.assertRaisesRegex(Reject,'absent'):locate(x,'Z___missing')
  x['ref']['span']='0'*64
  with self.assertRaisesRegex(Reject,'ref'):locate(x,'Z___missing')
if __name__=='__main__':unittest.main()
