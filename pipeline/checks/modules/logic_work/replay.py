"""Replay on limited evidence windows; no country rerun. Count once per old instance."""
import json,gzip,sys,random,collections
from pathlib import Path
w=Path(__file__).parent; src=w.parent/sys.argv[1];exec(compile(src.read_bytes(),str(src),'exec'))
for k in sys.argv[3:]:
 stage=sys.argv[2];a=[];H=collections.Counter()
 for j,r in enumerate(map(json.loads,gzip.open(w/f'{stage}.{k}.gz'))):
  if not r:continue
  t=r['evidence'];off=r['a']-r['position']
  for kk,p,q,score,why in scan(t,r['lang'],r['level'],r['prov'],r['act'],cc=r['cc'],title=r['title'],enabled={k}):
   if kk==k and max(p+off,r['a'])<min(q+off,r['b']):
    d={**r,'words':t[p:q],'position':p,'a':p+off,'b':q+off,'source_id':j,'score':score,'why':why};a.append(d);H[r['cc']]+=1;break
 random.Random(1015).shuffle(a)
 with gzip.open(w/f'{stage}R.{k}.gz','wt') as f:
  for d in a:print(json.dumps(d,ensure_ascii=False),file=f)
 print(k,'after',len(a),H.most_common(3))
