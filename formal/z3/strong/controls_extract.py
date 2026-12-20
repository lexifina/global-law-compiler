import collections
from queue1 import *

def rows(roots):
 for root in roots:
  for p in sorted(Path(root).glob('*/done.json')):
   if p.parent.name.endswith('.pending') or json.loads(p.read_text()).get('release')!='p2' or not json.loads(p.read_text())['counts'].get('clear'):continue
   rules={}
   for b in pq.ParquetFile(p.parent/'rules.parquet').iter_batches(use_threads=False):
    for r in b.to_pylist():
     a=r['act'];q=json.loads(r['payload'])
     if r['kind']=='rule':rules[a,r['op']]=q
     if r['status']!='clear':continue
     rs=q.get('rules') or [rules[a,k] for k,*_ in q['links']];s=rs[0]['source'];t=[z['text'][l[-2]:l[-1]] for z,l in zip(rs,q['links'])]
     yield s['lang'],s['cc'],q['kind'],q['op'],rs,q,t
if __name__=='__main__':
 c=collections.defaultdict(collections.Counter)
 for l,cc,k,op,*_ in rows(['run1','run2','linked']):c[k,op][l]+=1
 for key,v in sorted(c.items()):print(key,dict(v.most_common(20)))
