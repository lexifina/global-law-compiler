from nation9 import *
import unittest
class Guards(unittest.TestCase):
 def test_formula(self):
  row=link('nation')[26];time9(0,S[0],row)
  self.assertRaises(Reject,time9,0,S[0]|dict(ask='false'),row)
  self.assertRaises(Reject,time9,1,S[0],row)
 def test_missing(self):
  self.assertRaises(Reject,time9,0,S[0]|dict(cites=S[0]['cites'][:1]),link('nation')[26])
 def test_edition(self):
  item=CTX['ro'][0];old=item[1]
  try:
   item[1]+='.'
   self.assertRaises(Reject,time9,0,S[0],link('nation')[26])
  finally:item[1]=old
 def test_control(self):
  p,o=build9();self.assertEqual([r['stem']for r in p['rows'] if r['id']not in {q['id']for q in o}],['N60','N61'])
if __name__=='__main__':unittest.main()
