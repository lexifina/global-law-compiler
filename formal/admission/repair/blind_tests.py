from blind_extract import *
import unittest
class Reader(unittest.TestCase):
 def parse(self,t):return fields(t)
 def test_digits(self):
  fs=self.parse('# Section 8a\nლ 3.000,2 ſ-٢٣ 23Ⅲ')
  self.assertEqual([a['value'] for a in fs if a['role']=='number'],['8','3','000','2','٢٣','23'])
 def test_offset(self):
  t='AБ© (iii) (iii) (v)\nquatre (04) ans'
  fs=self.parse(t);self.assertEqual([x['value']['roman']for x in fs if x['role']=='list'],[3,3,5,None]);a=next(x for x in fs if x['role']=='quantity');self.assertEqual(t[a['start']:a['end']],'quatre (04) ans')
 def test_literal(self):
  a=self.parse('a 7 — two years; *séptimo (4)')
  self.assertEqual([x['value']for x in a if x['role']=='quantity'],[dict(value='2',unit='year',round='none')])
if __name__=='__main__':unittest.main()
