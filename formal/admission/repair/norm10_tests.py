import unittest,reader10
from norm10 import *
class Tests(unittest.TestCase):
 def test_bound(self):
  self.assertEqual([],reader10.extract('it','31 febbraio 2025'))
  self.assertEqual([],reader10.extract('dk','1. mxxx 1998'))
 def test_coupling(self):
  a,b='3. januar 2001','4. januar 2001'
  self.assertNotEqual(*[reader10.extract('dk',s)[0]['value']for s in (a,b)])
 def test_alignment(self):
  q=next(q for ps,i,q,m in targets()if ps==['waves/w11/formal/discover.locks.gz']);s=json.loads(Path('source10.json').read_bytes());r=json.loads(Path('dates10.json').read_bytes())
  self.assertEqual(align(q,s,r)[1],'sample')
  self.assertEqual(align(q|dict(rules={}),s,r)[1],'discordant')
  f=raw(q['doc']);self.assertEqual(align(q,s,r|{f:r[f]*2})[1],'unknown')
  self.assertRaises(Reject,align,q|dict(second=q['second']|dict(sha='0'*64)),s,r)
 def test_duplicate_field(self):
  s='"adopted":"2007-02-02"'
  self.assertRaises(ValueError,reader10.eu,s+s)
if __name__=='__main__':unittest.main()
