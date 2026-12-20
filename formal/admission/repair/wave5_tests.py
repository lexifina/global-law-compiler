import unittest,copy
from wave5 import *
class Cases(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  s=json.loads(Path('stage5.json').read_text());ks={a['key']for k,v in s.items()if k.startswith('w07')for a in v}
  cls.ds={d['source']['source_key']:d for d in map(json.loads,gzip.open('literals.gz')) if d['source']['source_key']in ks}
  cls.sides={k.split(':')[1]:v[0]for k,v in s.items() if k.startswith('w07')}
  cls.rs={e['id'].split(':')[0]:r for r in rows() if r['family']=='w07:next'and (e:=json.loads(r['evidence']))['label']=='held'and e['id'].split(':')[0] in cls.sides}
 def test_before_parse(self):
  # Real edit at disputed token. Replace by the canonical successor,
  # keep a separate stable twin via whitespace at the end of the text.
  changes=0
  for i,s in self.sides.items():
   d=self.ds[s['key']];r=self.rs[i];e=json.loads(r['evidence']);args=wave(r)['args'];v=seven(d,s,e,'next',args)
   j=v['controlled_slot'];p=v['spans'][0][j];a=s['ref'];b=d['text'].encode()
   for changed in [False,True]:
    t=b[:p['start']-a['start']]+v['replacement'].encode()+b[p['end']-a['start']:] if changed else b+b' '
    temp=literal(dict(text=t.decode(),key='edited',ref=dict(file='control',**anchor(dict(sha=H(t),start=0,end=len(t)),t))))
    seq=labels(temp)[v['convention']];j0=next(n for n,o in enumerate(seq) if o['start']==v['spans'][0][0]['start']-a['start'])
    observed=[p['value']for p in seq[j0:j0+len(args[0])]]
    self.assertEqual(observed,e['reader']['clean'if changed else'held']);self.assertEqual(len(set(observed))==len(observed),changed);changes+=changed
  self.assertEqual(changes,6)
 def test_offset(self):
  d=copy.deepcopy(next(iter(self.ds.values())));d['fields'][0]['start_byte']+=1;s=next(s for s in self.sides.values()if s['key']==d['source']['source_key'])
  with self.assertRaises(Reject):linked(s['key'],s,d)
 def test_mismatch(self):
  for i,s in self.sides.items():
   d=self.ds[s['key']];r=self.rs[i];e=json.loads(r['evidence']);args=wave(r)['args'];e['reader']['held'][0]+=1
   with self.assertRaises(Reject):seven(d,s,e,'next',args)
 def test_other_type(self):
  d={'text':'12 years 4 years','source':{'locator':{'start':0}},'fields':[{'value':{'unit':'year','value':v},'start':i,'end':j,'role':'quantity'}for i,j,v in [(0,8,'12'),(9,16,'4')]]}
  self.assertEqual(nearby(d,dict(t='age',pos=0,val=['4','year']))[1],'different nearest value')
if __name__=='__main__':unittest.main()
