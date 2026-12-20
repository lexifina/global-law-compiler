# • count warnings disappearing into silence for selected kit rows
from pathlib import Path as P
import hashlib, gzip,json,collections as C
assert __debug__
b=P('proofs/register/verify64.py').read_bytes();assert hashlib.sha256(b).hexdigest()=='74a03191e482f6267998e0db8c0ac9c4e0cbf4c7fb1024a9365aa422de3dcd18'
exec(compile(b.split(b'source=[')[0],'verify64.py','exec'))
seen=C.Counter();dist=C.defaultdict(set);eg={};other=C.Counter()
for (_,r),(rec,token,probes) in zip(map(json.loads,gzip.open(p/'records.gz')),json.loads(gzip.decompress(raw))['drops'],strict=True):
 assert rec==r['receipt'];q=r['question'];l,h=q['domain'];t=q['template'];rr=q['rules']
 if t not in ['power','outcomes']:continue
 x=mask(t,rr,l,h)
 for (field,index,variant),(f,i,label,plus,minus,unk) in zip(edits(t,rr),probes,strict=True):
  assert field==f and index==i;y=mask(t,variant,l,h);new=y['silent']&~x['silent'];assert not x['silent']&~y['silent']
  if label=='lose':
   a=x['hit'];assert a and not y['hit'];key=t,'all' if new&a==a else 'some' if new&a else 'none'
   seen[key]+=1;dist[key].add(rec);eg.setdefault(key,[rec,i,minus]);assert bool(new)==any(row!=x['silent'] for row in [y['silent']])
  elif label=='unchanged' and new:other[t]+=1
print(seen,{k:len(s) for k,s in dist.items()},other,eg)
# Same question about actual twins. Compare the side without a local warning.
ctl=C.Counter();samples={}
for _,r in map(json.loads,gzip.open(p/'records.gz')):
 q=r['question'];t=q['template'];l,h=q['domain'];u=mask(t,q['rules'],l,h);v=mask(t,q['twin']['rules'],l,h);x=1<<(q['twin']['x']-l);a,b=(u,v) if u['hit']&x else (v,u);assert a['hit']&x and not b['hit']&x
 if t in ['power','outcomes']:
  k=t, 'silent' if b['silent']&x else 'active',bool(b['hit']);ctl[k]+=1;samples.setdefault(k,r['receipt'])
print(ctl,samples)
