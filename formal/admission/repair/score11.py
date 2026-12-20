import unittest,json,gzip,collections,copy
if not __debug__:raise RuntimeError('asserts required')
def read(name):
 with gzip.open(name+'11.gz')as f:return list(map(json.loads,f))
def score(pred,test):
 idx={x['id']:x for x in test};used=set();groups=collections.defaultdict(dict);counts=collections.Counter()
 assert len(pred)==len(idx)==len(test)==4055
 for r in pred:
  k=r['id'];obs=idx[k];assert k not in used;used.add(k);g=groups[r['source']]
  tag=r['case'];assert tag not in g;g[tag]=r['bits']
  assert obs['lean']==r['bits']==obs['z']
  terms=obs['terms'];n=r['n'];assert len(terms)==len(r['ids'])==n
  assert [x for x,a,b in terms[:-1]]==list(range(1,n))
  assert terms[-1][0]==n+dict(clean=0,stable=0,copy=-1,drop=-2,over=1)[tag]
  assert [[a,b]for x,a,b in terms]==[[u+(2 if tag=='stable' and i==n-1 else 0)for u in p]for i,p in enumerate(r['ids'])]
  counts.update(name for name,bit in zip(('same','unique','bounded','future'),obs['lean'])if bit=='1')
 assert len(groups)==811
 for g in groups.values():
  assert set(g)=={'clean','copy','stable','drop','over'} and g['clean']==g['stable']=='0000'
  assert all(any(y=='1'for y in x)for x in zip(*g.values()))
 return counts
class Hostile(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.pred=read('oracle');cls.test=read('observed')
 def test_align(self):print('alarms per backend',score(self.pred,self.test))
 def test_sign(self):
  for name in ['lean','z']:
   d=self.test[0];bad=dict(d,**{name:('0' if d[name][0]=='1'else '1')+d[name][1:]})
   with self.assertRaises(AssertionError):score(self.pred,[bad,*self.test[1:]])
 def test_alias(self):
  with self.assertRaises(AssertionError):score(self.pred,self.test[1:]+self.test[1:2])
 def test_shift(self):
  d=copy.deepcopy(self.test[0]);d['terms'][0][1]+=1
  with self.assertRaises(AssertionError):score(self.pred,[d,*self.test[1:]])
if __name__=='__main__':unittest.main()
