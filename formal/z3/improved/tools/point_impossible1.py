"""Point versus a closed row. Internal software diagnostics only.
Classify sensitivity to an endpoint substituted for an interval and to a
misread point obscured even by exhaustive tests of global + point labels.
"""
from functools import lru_cache
from itertools import product
from pathlib import Path as P
import collections as C,json,sys,gzip
assert __debug__

def regime(a,c,d):
 if a<c:return 'below'
 if a>d:return 'above'
 if c==d:return 'equal'
 if a==c:return 'left'
 if a==d:return 'right'
 return 'inside'

def words(a,c,d):
 r=regime(a,c,d)
 return f'{a} lies in [{c},{d}] but is not {d}; testing just the upper endpoint would reject it.' if r in ('inside','left') else f'{a} vs [{c},{d}]: {r}.'

def gaps(given):
 # a boolean table on the six possible relative orders determines existence.
 # If it predicts true only a can witness, so it determines each point too.
 L=('below','above','equal','left','right','inside');want=dict(zip(L,(False,False,True,True,True,True)))
 assert set(given)<=set(L)
 allowed=[t for t in product((False,True),repeat=6) if all(b==want[k] for k,b in zip(L,t) if k in given)]
 def encode(t):return ''.join(str(int(b)) for b in t)
 # smallest width, then numerically least (a,c,d), nonnegative coordinates
 extra=[]
 for j,k in enumerate(L):
  if k in given:continue
  mutant=tuple(b!= (i==j) for i,b in enumerate(want.values()));assert mutant in allowed
  h,a,c,d=min((h,a,c,d) for h in range(3) for a,c,d in product(range(h+1),repeat=3) if c<=d and regime(a,c,d)==k)
  extra.append(dict(case=k,h=h,a=a,c=c,d=d,want=want[k],one_bit=encode(mutant),words=words(a,c,d)))
 return dict(regimes=L,correct=encode(want.values()),compatible=list(map(encode,allowed)),extra=extra)

@lru_cache(None)
def release(l,h,a,b):
 # Retain exact agreeing twin {b},{b}, intervention side and singleton shape.
 # All original AND labels agree exactly when original point differs from b.
 assert l<=a<=h and l<=b<=h and a!=b
 candidates=[v for v in range(l,h+1) if v!=b]
 # Deletion of the lower of row0 or upper of row1 restores a model iff a>b.
 same=[v for v in candidates if (a>b)==(v>b)]
 return dict(possible=candidates,with_core=same,branch_probe=a if len(candidates)>1 else None,
   witness=next((v for v in same if v!=a),next((v for v in candidates if v!=a),None)))

def report(r,p):
 i=r['id'];l,h=r['domain'];assert p['id']==i and p['signal']
 orig,twin=(s['rules']['rows'] for s in (r,r['twin']))
 (a,aa),(b,bb)=orig;assert a==aa and b==bb and a!=b
 (x,xx),(c,d)=twin;assert x==xx==d and c<=d and x==r['twin']['x']
 if x==b:
  assert twin==[[b,b],[b,b]]; m=release(l,h,a,b);side='first'
 else:
  # Exact twin anchors the point; original second row is a singleton.
  # No inference of a fixed origin for that singleton just because c==b.
  assert x==a; m=release(l,h,b,a);side='second'
 v=m['witness'];alt=None
 if v is not None:
  alt=[[v,v],[b,b]] if side=='first' else [[a,a],[v,v]]
  assert alt!=orig
 return dict(id=i,side=side,orig=regime(a,b,b),twin=regime(x,c,d),release=m,alternative=alt,
  same_core=(v in m['with_core']) if v is not None else None,
  explanation=(f'The changed row can name {v} instead. The rows still disagree everywhere. Test the changed row alone at {m["branch_probe"]}.' if alt else 'The other value in this two-point box is forced.'))

def put(stage,name,rows):
 b=''.join(json.dumps(x,sort_keys=True,separators=(',',':'))+'\n' for x in rows).encode()
 if stage:
  with open(name,'xb') as f:f.write(b)
 else:assert P(name).read_bytes()==b

def main(stage):
 src=json.load(gzip.open('sources.json.gz'))['rows']; plain=map(json.loads,open('plain.jsonl'))
 out=[report(*z) for z in zip(src,plain,strict=True)];seen=C.Counter(k[t] for k in out for t in ['orig','twin'])
 c=C.Counter()
 for o in out:
  m=o['release'];c['unseen']+=len(m['possible'])-1;c['ambiguous']+=bool(o['alternative'])
  c['unseen_with_core']+=len(m['with_core'])-1;c['ambiguous_with_core']+=o['same_core'] is True
  c['probe']+=m['branch_probe'] is not None
 g=gaps(seen);print(seen,c,'compatible',len(g['compatible']),'missing',[t['case'] for t in g['extra']])
 put(stage,'point.jsonl',out);put(stage,'point-counts.json',[dict(c=c,seen=seen,grammar=g)])
if __name__=='__main__':
 assert sys.argv[1:] in (['stage'],['check']);main(sys.argv[1]=='stage')
