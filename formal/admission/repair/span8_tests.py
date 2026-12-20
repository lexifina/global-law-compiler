from span8 import *
import unittest,zlib
class Span(unittest.TestCase):
 def test_no_fuzzy(self):
  q='nineteen percent';self.assertTrue(quote8(q,b'nineteen \npercent')['space'])
  for s in (b'nineteen per cent',b'nineteen percent nineteen percent',b'nineteen, percent',b'Nineteen percent'):
   with self.assertRaises(Reject):quote8(q,s)
 def test_garble(self):
  b='año'.encode().decode('cp1252').encode()
  with self.assertRaises(Reject):quote8('año',b)
  self.assertEqual(quote8('año',b,True)['span'],H(b))
 def test_pdf(self):
  q=load('intl')['T1'][0]['quote'].split(' | ')[0];p=ilo(q)
  b=safe(p['file']).read_bytes();s=zlib.decompress(b[p['start']:p['end']]);self.assertEqual(H(s),p['inflated_sha'])
  self.assertEqual(b''.join(s[a:z]for a,z in p['ranges']).replace(b' ',b''),q.replace(' ','').encode())
  for t in (s.replace(b'15 years',b'16 years'),s.replace(b'of)-444.4',b'of)Tj -444.4')):
   with self.assertRaises((Reject,ValueError)):graphic(t,q)
 def test_hold(self):
  d,over=assemble();self.assertEqual(len(over),155);ids={x['id']for x in over};self.assertEqual(len(ids),155)
  for r in d['rows']:self.assertEqual(r['id'] in ids,r['stem']!='Tdecl'and not r['label'].startswith('BR original'))
if __name__=='__main__':unittest.main()
