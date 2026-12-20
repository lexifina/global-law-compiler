"""case builder: shuffle controls, keep predictions separate.
No legal transformations. Compare purported computed input marks to held digits
or, only on packet cases, to the supplied software input (never document bytes).
"""
from pathlib import Path as P
from hashlib import sha256
import json,gzip,sys,re,collections
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
def h(b):return sha256(b).hexdigest()
def encode(obj):return (json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()
def out(name,obj):
 b=gzip.compress(encode(obj),mtime=0)
 if sys.argv[1]=='stage':
  with open(name,'xb') as f:f.write(b)
 else:assert P(name).read_bytes()==b
assert h(P('../manifest.jsonl').read_bytes())=='5ee7d86e3725c7da80aca008ac396d7d1507792d27c128af4578d972a8b10b65'
rows=json.load(gzip.open('../sources.json.gz'))['rows'];refs=json.load(gzip.open('../refs.json.gz'))
cards={};key={};counts=collections.Counter()
for r,z in zip(rows,refs,strict=True):
 i=r['id'];assert i==z['id'];a,b=[r['rules'][k][0][0] for k in 'ab'];l,u=r['domain']
 located=r['doc']['part']=='national';kind='digit' if located else 'record'
 if located:
  anchors=[]
  for field,side in [('doc','english'),('second','irish')]:
   src=r[field];v=z[side];n=v['nums'][v['selected']]
   assert v['file']==src['file'] and v['sha']==src['sha']
   anchors.append([v['file'],v['sha'],n['char']])
 else:
  assert z['blocked'] and 'L018' in r['quality']['original']
  anchors=[r['rules'][k][0] for k in 'ab']
 # Move matching marks together, or transpose the distinct marks. XOR is unchanged
 # at every point even though both fields have the wrong values. Also plant a
 # unilateral change flipping global truth; balance each with stable controls.
 other=next(x for x in range(l,u+1) if x not in (a,b))
 silent=(other,other) if a==b else (b,a)
 loud=(a,other if a==b else a)
 for label,pair in [('stable',(a,b)),('stable0',(a,b)),('silent',silent),('flip',loud)]:
  values=[str(x).zfill(5) if label=='stable0' else str(x) for x in pair]
  token=h(encode(['review IE-2',i,label]))
  assert token not in cards
  cards[token]=dict(kind=kind,source=anchors,marks=values,box=[l,u])
  key[token]=[i,label];counts[kind,label]+=1
assert len(cards)==4*259
out('cards.gz',cards);out('key.gz',key);print('cases:',dict(counts))
