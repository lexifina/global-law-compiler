"""proofimp-z3-20261217-0135. Historical twin substitution, software only."""
import sys,subprocess as sp,json,gzip,hashlib,collections
from pathlib import Path as P
assert __debug__
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(P('../manifest.jsonl').read_bytes())=='6cb9f88239c22c6593ebbd5c81fe750c092b2893a42f80c4423a3d8419190a6c'
def save(name,obj):
 data=(json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()
 if name.endswith('.gz'):data=gzip.compress(data,mtime=0)
 if sys.argv[1:]==['stage']:
  with open(name,'xb') as f:f.write(data)
 else:assert sys.argv[1:]==['check'] and P(name).read_bytes()==data
rows=json.load(gzip.open('../sources.json.gz'))['rows'];plains=map(json.loads,P('../plain.jsonl').read_bytes().splitlines())
ids=P('../ids').read_text().splitlines();assert len(set(ids))==len(ids)==391
cards={};key={};replays=[];counts=collections.Counter()
def at(r,u):
 a,b=[any(lo<=u<=hi for lo,hi in r[k]) for k in 'ab']
 return '-' if a==b else ('A' if a else 'B')
def show(z):return {'-':'neither side alone','A':'A alone','B':'B alone'}[z]
for ident,r,p in zip(ids,rows,plains,strict=True):
 assert ident==r['id']==p['id'];l,h=r['domain']; x=r['twin']['x']; assert l<=x<=h
 rules=[r['rules'],r['twin']['rules']];pred=[p['result'],p['historical_twin']]
 changed,=[k for k in 'ab' if rules[0][k]!=rules[1][k]];counts['edited_'+changed]+=1
 for rr in rules:assert rr['mode']=='either' and all(len(rr[k])==1 for k in 'ab')
 table=[[at(rr,u) for u in range(l,h+1)] for rr in rules]
 diff=[u for u in range(l,h+1) if table[0][u-l]!=table[1][u-l]];assert x in diff
 atx=[a[x-l] for a in table];assert atx.count('-')==1
 misses=[u for u,z in r['worked'] if u in diff]; assert all((table[0][u-l]!='-')==z for u,z in r['worked'])
 counts['worked_has_x']+=x in misses;counts['worked_detects_swap']+=bool(misses)
 counts['worked_covers_all_changes']+=set(misses)==set(diff)
 counts['original_nonempty']+=atx[0]!='-';counts['domain_points']+=h-l+1
 for j,rr in enumerate(rules):
  for k,claim in enumerate(pred):
   token=sha(f'{ident}:twin:{j}:{k}'.encode());assert token not in cards
   cards[token]=[token,[l,h],rr['a'][0],rr['b'][0],*claim]
   flags=[]
   for side,spans in zip('AB',claim):
    actual={u for u,d in enumerate(table[j],start=l) if d==side}
    offered={u for lo,hi in spans for u in range(lo,hi+1)}
    if actual!=offered:flags.append(side)
   wrong=(any(t!='-' for t in table[j])!=any(claim))
   assert wrong==(j!=k) and flags==(['A','B'] if wrong else [])
   assert any(lo<=x<=hi for spans in claim for lo,hi in spans)==(atx[k]!='-')
   key[token]=[ident,j,k,flags,wrong]
   counts['substitution' if wrong else 'aligned']+=1
 replays.append(dict(id=ident,edited=changed,changed_points=diff,worked_hits=misses,witness=x,
  replay=f'At {x} the original gives {show(atx[0])}, the twin gives {show(atx[1])}. Exchanging their answers fails in both directions.'))
save('replay.json.gz',replays)
enc=lambda a:(''.join(json.dumps(a[k],separators=(',',':'))+'\n' for k in sorted(a))).encode()
inputs=enc(cards);calls={};digests={'cards':sha(inputs),'key':sha(enc(key))}
for name in ['boundaries','bitmap']:
 result=sp.check_output([sys.executable,'-B','../scope-v1/'+name+'.py'],input=inputs)
 digests[name]=sha(result);calls[name]=[json.loads(x) for x in result.splitlines()]
for name,answers in calls.items():
 for token,ans in zip(sorted(key),answers,strict=True):
  i,j,k,flags,wrong=key[token];assert ans[:2]==[token,flags]
  if name=='boundaries':assert ans[2:]==[wrong]
  counts[name+('_rejected' if wrong else '_accepted')]+=1
assert counts['aligned']==counts['substitution']==782
save('receipt.json',dict(counts=counts,sha256=digests))
print('Historical swaps OK',dict(counts))
