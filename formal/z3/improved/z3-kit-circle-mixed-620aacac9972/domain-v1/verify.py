"""Check all lock subsets by direct relational joins, not the producer's bitmask pruning."""
from itertools import product,combinations_with_replacement
from pathlib import Path as P
from collections import Counter
import json
assert __debug__
forms=json.load(open('forms.json'));tot=Counter()
def subsets(keys):
 for use in product((False,True),repeat=len(keys)):
  yield frozenset(k for k,b in zip(keys,use) if b)

def options(r,j,radius):
 s=r['steps'][j]; domains=[[0,1]];keys=['flip'+str(j)];base=[int(s['otherwise']=='invert')]
 for side in ['yes','no']:
  if s[side]:
   keys.extend(side+str(j)+'_0_'+suffix for suffix in ['from','to']);base+=s[side][0]
   domains.append(list(combinations_with_replacement(range(-radius,2+radius),2)))
  else:domains.append([()])
 assert len(keys)==len(base)
 choices=[]
 for flip,Y,N in product(*domains):
  entry=dict(zip(keys,[flip,*Y,*N],strict=True));ok=not (Y and N and set(range(Y[0],Y[1]+1))&set(range(N[0],N[1]+1)))
  choices.append((entry,ok))
 return dict(zip(keys,base)),choices

def table(d,n):
 def points(x):
  parity=0
  for j in reversed(range(n)):
   for side in ('yes','no'):
    k=f'{side}{j}_0_'
    if k+'from' in d and d[k+'from']<=x<=d[k+'to']:return (int(side=='yes')^parity,)
   parity^=d['flip'+str(j)]
  return () if parity else (0,1)
 return (points(0),points(1))

def scan(r,radius):
 base={};domains=[];n=len(r['steps']);res={'schema':{},'relaxed':{}}
 for j in range(n):
  values,choices=options(r,j,radius);base.update(values);domains.append(choices)
 for combination in product(*domains):
  v={k:x for d,_ in combination for k,x in d.items()};changes=frozenset((k,x) for k,x in v.items() if base[k]!=x)
  y=table(v,n);res['relaxed'][changes]=y
  if all(z for _,z in combination):res['schema'][changes]=y
 return base,res

def H(t):return not all(len(item)==1 for item in t)
def sig(data):return {(frozenset(k for k,x in d),p) for d,p in data.items()}
def check_witness(w,allowed):
 key=frozenset(w['changes'].items());assert key in allowed;t=allowed[key]
 assert list(map(list,t))==w['points'] and w['hit']==H(t);return t
for h,f in forms.items():
 r=f['rules'];base,full=scan(r,2);assert f['slots']==base
 t=table(base,len(r['steps']));assert list(map(list,t))==f['base']
 assert [len(full[k]) for k in ('relaxed','schema')]==f['representatives']
 for radius in (0,1):
  small=scan(r,radius)[1]['schema'];missing=sig(full['schema'])-sig(small)
  assert bool(missing)==(radius==0)
  tot[f'schema_radius_{radius}_missing']+=len(missing)
 tot['schema_signatures']+=len(sig(full['schema']))
 for name,valid in full.items():
  block=f[name];ts=set(valid.values())
  assert ts=={check_witness(w,valid) for w in block['tables'].values()}
  assert {H(u) for u in ts}=={False,True}
  for k,obs in [('table',lambda a:a),('hit',H)]:
   def different(p):return obs(p)!=obs(t)
   ok=set();minimal=set()
   for keep in subsets(base):
    if not any(different(v) and all(a not in keep for a,b in z) for z,v in valid.items()):ok.add(keep)
    tot['lock_subsets']+=1
   minimal={a for a in ok if not any(b<a for b in ok)}
   expect=block[k]['cores'];assert len(expect)==len(minimal) and minimal=={frozenset(core['keep']) for core in expect}
   for core in expect:
    assert set(core['keep'])==set(core['delete']);tot[name+'_minimal']+=1
    for q,w in core['delete'].items():
     assert set(core['keep'])&w['changes'].keys()=={q} and different(check_witness(w,valid));tot[name+'_drops']+=1
   release=block[k]['release'];assert set(release)==set(base)|{a+','+a[:-4]+'to' for a in base if a.endswith('from')}
   for fields,w in release.items():
    free=set(fields.split(','));assert bool(w)==(frozenset(base.keys()-free) not in ok)
    if w:assert w['changes'].keys()<=free and different(check_witness(w,valid))
    tot['releases']+=1
print(json.dumps(tot,sort_keys=True))
