from pathlib import Path as P
from formal.replay import replay
import json,hashlib,gzip,collections
root=P('..').resolve();base=P('proofs/register');cache={};C=collections.Counter
# Compare raw, not normalized, bytes. Don't treat pseudo paths as file names.
def check(d):
 if not d:return 'single'
 key=d['file'],d['sha']
 if key not in cache:
  f=(root/key[0]).resolve();st='unlocated'
  if f.is_relative_to(root/'corpora') and f.is_file()and f.stat().st_size<16e6:
   h=hashlib.sha256(f.read_bytes()).hexdigest();st='match' if h==key[1]else 'not-file-digest'
  cache[key]=st
 return cache[key]
counts=C();diff=C();modes=C();unique=set()
with gzip.open(base/'evidence.gz','wt')as out:
 for ([ps,r],b) in zip(map(json.loads,gzip.open(base/'records.gz')),map(json.loads,gzip.open(base/'boxes.gz')),strict=True):
  assert b['receipt']==r['receipt'];q=r['question'];t=q['template'];w=q['twin'];rg,_=replay(t,w['rules'],q['domain']);th=not rg['eligible'] if t=='impossible' else bool(rg['hit']);u,v=check(q['doc']),check(q['second']);counts[u,v]+=1;diff[t,b['global_hit']==th]+=1
  if b['trivial']:modes[q['rules'].get('mode',t)]+=1
  d=dict(receipt=r['receipt'],src=u,second=v,global_twin=th,global_same=b['global_hit']==th,permitted_source_hash=(u=='match'and v in ('single','match')))
  print(json.dumps(d),file=out)
print(counts,diff,modes)
