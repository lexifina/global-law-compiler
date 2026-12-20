"""Producer cross-check on frozen or rebuilt outputs, not a gate or Lean proof."""
import sys, gzip, json, collections as C
from pathlib import Path as P
assert __debug__
E,A=map(P,sys.argv[1:])
def read(n):return list(map(json.loads,gzip.open(E/(n+'.jsonl.gz'))))
def data(n):return json.load(gzip.open(n+'.json.gz'))
# Start with the symmetric lists. No t.cut values, compiled results, or decided facts supply the legs.
u=data('U');cc=sorted(u['coverage']);h=sorted(set().union(*u['coverage'].values()))
assert (len(cc),len(h))==(189,26)
g={frozenset((cc.index(x),cc.index(y))):set(v) for x,y,v in u['pairs']}
assert len(g)==len(u['pairs'])==17766 and all(len(p)==2 for p in g)
def decode(m):
 assert 0<=m<1<<26
 return {c for i,c in enumerate(h) if (m>>i)%2}
keys=read('keys');calls=read('calls');results=read('results');controls=read('controls')
assert len(keys)==len(results)==6543 and len(calls)==5799 and len(controls)==736
positions=list(range(6543));assert [r[0] for r in keys]==[r[0] for r in results]==positions
raw=[list(map(int,r[2].split())) for r in keys];real=set();paircount=C.Counter();maskmap={};errors=[]
# Check exact cardinality without using the stored answer vector or trusting enumerator order.
from math import comb
for t in [4,5,6]:
 for pair,v in g.items():
  if len(v)<=t:paircount[t,*sorted(pair)]=comb(26-len(v),t-len(v))
assert C.Counter((t,i,j) for t,i,j,*_ in calls)==paircount
for t,i,j,loss,q,mask in calls:
 assert q not in real and (i,j,loss) not in maskmap and i<j and 0<=q<5799
 maskmap[i,j,loss]=mask;real.add(q);a,b,k,*xy=raw[q]
 assert loss.bit_count()==t and decode(a)==g[frozenset((i,j))] and decode(a)<=decode(loss)
 assert k==1 and len(xy)==374 and decode(b)==set(h)-decode(loss)
 zs=[z for z in range(189) if z not in (i,j)]
 live=set()
 for z,x,y in zip(zs,xy[::2],xy[1::2]):
  assert decode(x)==g[frozenset((i,z))] and decode(y)==g[frozenset((z,j))]
  if x&b and y&b:live.add(z)
 assert mask==sum(1<<z for z in live)
 if not results[q][1]:errors.append([t,cc[i],cc[j],loss,q])
assert errors==read('failed') and C.Counter(e[0] for e in errors)=={6:376}
for t in (4,5,6):
 cut=data('t'+str(t))['cut']
 assert sorted(cut)==sorted([i,j,l,m] for (i,j,l),m in maskmap.items() if l.bit_count()==t)
for q,yes,n,bad in results:
 d,b,k,*xy=raw[q];assert n==sum(bool(x&b and y&b) for x,y in zip(xy[::2],xy[1::2]))
 assert bad==(bool(d&b) or k<=n) and yes==(bool(d&b) or k<n)
assert C.Counter(q in real for q,y,n,bad in results if y!=bad)=={False:132}
assert read('predicted')==[r[:-2] for r in controls]
for q,op,r,before,after,flip,x,y in controls:
 assert (x,y)==(before,after)==(results[q][1],results[r][1]) and flip==(x!=y)
assert sum(r[5] for r in controls)==224
for name in ('same','either','reorder'):
 rows=gzip.open(A/(name+'.out.gz'),'rt').readlines();assert len(rows)==6543
 for q,line in enumerate(rows):
  key,m,v,n=line.split();assert int(key)==q and int(m)*2==len(raw[q])-3
  if name=='reorder':assert (v=='true',int(n))==tuple(results[q][1:3])
print('wire binding: 5799 direct edges and 1084413 slots, exact loss coverage and cut masks matched; failed rows, controls, threshold deltas and source-control row shapes matched')
