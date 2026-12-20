"""Separate finite oracle. Does not import the program or take verdicts on trust."""
from pathlib import Path as P
import json,sys,gzip,hashlib,itertools,collections
assert __debug__
sha=lambda b:hashlib.sha256(b).hexdigest()
read=lambda p:[json.loads(s) for s in P(p).read_bytes().splitlines()]
rows=json.load(gzip.open('sources.json.gz'))['rows'];tests=json.load(gzip.open('necessity.json.gz'))
results=read('plain.jsonl');manifest=read(sys.argv[1]);reviews=read('reviews.jsonl');official=read('official.jsonl')
ids=P('ids').read_text().splitlines(); assert len(set(ids))==len(ids) and [m['original_id'] for m in manifest]==ids
for stream in [rows,results,reviews,official]:assert [r['id'] for r in stream]==ids
seen=set();n=collections.Counter()
for row,r,review,m,q in zip(rows,results,reviews,manifest,official):
 assert q==row['quality'] and m['gates']['failed']==q['failed'] and m['points']==q['points'] and len(review['defects'])==19
 assert m['before_q']==m['after_q']==q['q']==0 and not m['new_id'] and m['status']=='retired'
 assert all(m[name+'_sha']==sha((json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()) for name,obj in [('score',q),('review',review),('plain',r)])
 l,h=row['domain'];box=set(range(l,h+1)); n['points']+=len(box)
 def truth(z):
  a,b,c,d=z;assert a<=b and c<=d
  A=box.intersection(range(a,b+1)); B=box.intersection(range(c,d+1));return (A-B,B-A)
 def unpack(a):return [v for s in 'ab' for p in a[s] for v in p]
 def expand(table):return tuple({x for u,v in seq for x in range(u,v+1)} for seq in table)
 z=unpack(row['rules']);t=unpack(row['twin']['rules']);ref=truth(z);actual=expand(r['result'])
 assert actual==ref and expand(r['historical_twin'])==truth(t) and any(ref)!=any(truth(t))
 assert box-truth(t)[0]-truth(t)[1] and r['background']==[l,h,*z,l]
 for k,key in enumerate(['clean','planted','hidden']):
  s=r['synthetic'];pred=truth(s[key]);assert pred==expand(s['observed'][k]) and sorted(set.union(*pred))==s['predictions'][k]
  assert any(pred)==(k!=0);n[key]+=1
 # Mutate a directional result without changing the hit; small controls separate polarity and order.
 assert expand(s['observed'][1])!=truth(s['hidden']) and truth(s['planted'])[::-1]!=truth(s['planted'])
 if r['key'] in seen:continue
 seen.add(r['key']);masks=tests[r['key']]['tests']; bounded=set([l,h,*z]);assert len(masks)==16
 # Build complete hit and table sensitivity by alignment of all compatible patches.
 possible=collections.defaultdict(set);different=set()
 for lo,hi in itertools.combinations_with_replacement(sorted(bounded),2):
  for j,k in itertools.combinations_with_replacement(sorted(bounded),2):
   p=[lo,hi,j,k];table=truth(p); keep=sum(1<<i for i in range(4) if p[i]==z[i])
   for mask in range(16):
    if mask&keep==mask:
     possible[mask].add(int(any(table)))
     if table!=ref:different.add(mask)
 for mask,entry in masks.items():
  b=int(mask);assert possible[b]==set(map(int,entry['outcomes'])) and (b in different)==(entry['changed_table']!=None)
  def ok(p):return all(not(b>>i&1) or v==z[i] for i,v in enumerate(p))
  for bit,p in entry['outcomes'].items():
   assert ok(p) and int(any(truth(p)))==int(bit);n['outcome_witnesses']+=1
  p=entry['changed_table']
  if p!=None:assert ok(p) and truth(p)!=ref;n['table_witnesses']+=1
 stable={x for x,y in possible.items() if len(y)==1}
 assert sorted(x for x in stable if not any(y!=x and y&x==y for y in stable))==r['minimal_hit_masks']
assert set(tests)==seen
print('Set replay:',len(rows),'ids,',len(seen),'states',dict(n))
