from first7 import *
import unittest

class Spans(unittest.TestCase):
 def test_held(self):
  p=json.loads(Path('first7.json').read_bytes())
  n=m=0
  for z,v in p['decks'].items():
   for d in v['segments']+([v['title']]if 'title'in v else []):
    b=(ROOT/d['file']).read_bytes();s=b[d['start']:d['end']];n+=1
    self.assertEqual((len(b),H(b),H(s)),(d['size'],d['sha'],d['span']))
    self.assertNotEqual(H(b[d['start']+1:d['end']]),d['span'])
   for a in v['quotes']:
    d=v['segments'][a['segment']];b=(ROOT/d['file']).read_bytes();m+=1
    self.assertTrue(d['start']<=a['start']<a['end']<=d['end'])
    s=b[a['start']:a['end']];self.assertEqual(H(s),a['span'])
    self.assertEqual(a['span']==a['quote_sha'],a['mapping']=='identity')
  self.assertEqual((n,m),(22,17))
 def test_locator(self):
  spans=[(dict(start=42),'λaa bb'.encode())]
  self.assertEqual(locate('aa bb',spans,'Z1')['start'],44)
  for v in ['absent','a','aa\xa0bb']:
   with self.assertRaises(Reject):locate(v,spans,'Z1')
  with self.assertRaises(Reject):locate('bb',spans*2,'Z1')
 def test_corrupt(self):
  d=json.loads((D/'ev/Z2.src').read_bytes().splitlines()[0])
  d['text'][0]=d['text'][0][:-1]+'?'
  with self.assertRaises(Reject):bind(d,False,'albania')
  d=json.loads((D/'ev/Z1.src').read_bytes().splitlines()[0]);d['node']['segments'][0][0]='0'*64
  with self.assertRaises(Reject):bind(d,True,'japan')
if __name__=='__main__':unittest.main()
