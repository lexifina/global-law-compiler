"""Two deterministic software checks, not separate legal readers.
The functions see no key, labels, outcomes, twin, IDs, or defect flags.
"""
import json,gzip,hashlib,sys,re
from pathlib import Path as P
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
def number(s):
 assert re.fullmatch('[0-9]+',s);return int(s)
def anchor(part,src):
 if part=='record':
  lo,hi=src;assert type(lo)==int and lo==hi;return lo
 assert part=='digit';name,digest,pos=src
 root=P('/data/lint/corpora/ireland-law/international').resolve()
 file=P('/data/lint',name).resolve();assert root in file.parents
 raw=file.read_bytes();assert hashlib.sha256(raw).hexdigest()==digest
 text=raw.decode('utf8');assert pos>0 and not text[pos-1].isdigit()
 end=pos
 while end<len(text) and text[end].isdigit():end+=1
 return number(text[pos:end])
def coverage(ref,submission,box):
 # Compare supports at every integer, not just overall existence.
 def selected(x,z):return (z[0]==x)!=(z[1]==x)
 return any(selected(x,ref)!=selected(x,submission) for x in range(box[0],box[1]+1))
def field(ref,submission,box):
 # Compare the two field values separately, including order.
 return any(a!=b for a,b in zip(ref,submission,strict=True))
def review(c):
 ref=[anchor(c['kind'],s) for s in c['source']];vals=list(map(number,c['marks']))
 assert len(ref)==len(vals)==2 and all(c['box'][0]<=x<=c['box'][1] for x in ref+vals)
 return [f(ref,vals,c['box']) for f in (coverage,field)]
ans={k:review(v) for k,v in json.load(gzip.open('cards.gz')).items()}
b=gzip.compress((json.dumps(ans,sort_keys=True,separators=(',',':'))+'\n').encode(),mtime=0)
if sys.argv[1]=='stage':
 with open('predictions.gz','xb') as f:f.write(b)
else:assert P('predictions.gz').read_bytes()==b
print('decisions:',len(ans))
