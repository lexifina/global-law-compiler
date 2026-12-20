'''Exact finite counts by area, no solver or producer imports. Reads constructed populations, not legal text. Pinned base family only. Run in work.'''
import json,hashlib,gzip,itertools,time,collections,math
from pathlib import Path

def read(name,dig):
 b=Path('compose',name).read_bytes();assert hashlib.sha256(b).hexdigest()==dig;return b
cases=[json.loads(read('p.test','b4fe201cc5de910fb9ed692f78812f4bd59c31f2a611a80142874e5e1bddbc71'))]+json.loads(read('switch.json','b40639ba2f9793462af9ef521766e61b4fa7fc644cf2374cae67b1cdb802eeb2'))
tests=list(map(json.loads,gzip.decompress(read('profiles.jsonl.gz','01d74bf6fd342aa6af53a5e338797ad28e16de37e6df76846927758ec420ced5')).splitlines()))
D=collections.defaultdict
# Spectrum: number of women feasible, keyed by principals, alternates, X principals.
def convolve(a,b,pmax,amax):
 c=D(int)
 for (p,t,x),l in a.items():
  for (q,u,y),r in b.items():
   if p+q>pmax or t+u>amax:continue
   # bit set sum
   if l&(l-1)==0:
    c[p+q,t+u,x+y]|=r<<(l.bit_length()-1);continue
   if r&(r-1)==0:
    c[p+q,t+u,x+y]|=l<<(r.bit_length()-1);continue
   h=l
   while h:
    v=h&-h;c[p+q,t+u,x+y]|=r<<(v.bit_length()-1);h-=v
 return c
unit={(0,0,0):1}
def spectrum(rows,N,amax):
 areas=D(lambda:D(list));fields=collections.Counter();stock=collections.Counter()
 for area,loc,f,g,m in rows:
  assert f in 'XY'and g in 'FM' and m>0;areas[area][loc].append((f,g,m));fields[f]+=m;stock[area]+=m
 # Unique entitlement: sum(floors) equals seats. Increasing one means taking from another with last quotient >= 2, next < 2, impossible under pairwise order.
 assert all(sum(n//2 for n in margins.values())==N for margins in [stock,fields]) and min(fields.values())>=2
 m=unit;eq={}
 for area,sites in areas.items():
  n=stock[area]//2;r=unit
  for site,blocks in sites.items():
   s=unit
   for f,g,b in blocks:
    x={(p,t,p if f=='X' else 0):1<<((p+t)if g=='F' else 0) for p in range(b+1) for t in range(b+1-p)}
    s=convolve(s,x,n,amax)
   if site:s.pop((0,0,0),None)
   r=convolve(r,s,n,amax)
  r={k:v for k,v in r.items() if k[0]==n}
  if area in ('Madeira','Açores'):eq[area]=r
  else:m=convolve(m,r,N,amax)
 a,b=eq.values();isles=D(int)
 for p,t,x in a:
  for q,u,y in b:
   if p+t==q+u:
    for k,w in convolve({(p,t,x):a[p,t,x]},{(q,u,y):b[q,u,y]},N,amax).items():isles[k]|=w
 return {t:s for (p,t,x),s in convolve(m,isles,N,amax).items() if x==fields['X']//2 and p==N}
def answer(rows,r,w):
 n=w['seats'];assert w['allot']==n==72;pool=sum(l[-1]for l in rows);female=sum(l[-1]for l in rows if l[3]=='F');waive=min(female,pool-female)*100<w['trigger']*pool
 possible=[]
 for t,s in r.items():
  if t*w['frac']>n:continue
  k=0 if waive else (w['min']*(n+t)+99)//100
  possible.extend((t,j)for j in range(k,n+t-k+1)if s>>j&1)
 return ('sat' if possible else 'unsat'),len(possible)
for i,c in enumerate(cases):
 rows=c['rows'];t0=time.process_time();runs=[]
 for _ in range(3):
  t=time.process_time();r=spectrum(rows,72,7);a=answer(rows,r,c['projection']['values']);runs.append(time.process_time()-t)
 print(i,'possible',a,'t:maxF',sorted((k,v.bit_length()-1)for k,v in r.items()),'CPU',runs,flush=True);assert c['projection']['steps']['positive']['result']==a[0]
 if not i:
  ps=[t['projection']for t in tests if t['projection']['mode']=='base'];t=time.process_time();r=spectrum(rows,72,max(72//p['values']['frac']for p in ps));ans=[answer(rows,r,p['values'])[0]for p in ps];print('incl edits',collections.Counter(ans),time.process_time()-t);assert ans==[p['steps']['positive']['result'] for p in ps]
