"""count by changes, regressions for closed integer arrays."""
from collections import Counter
from functools import lru_cache
import json,schema,replay,typed_controls1 as controls,single_field1 as single,mixed_plain1 as m
from union_limits1 import merge,at
import band_budget1 as budget
T='bands'
def valid(t,d,r):
 assert t==T;schema.interval(d);schema.validate(t,r)
def events(d,rows):
 l,h=d;c=Counter({l:0,h+1:0})
 for a,b in rows:
  if b>=l and a<=h:c[max(l,a)]+=1;c[min(h,b)+1]-=1
 n=0;z=sorted(c)
 for i,j in zip(z,z[1:]):
  n+=c[i];yield i,j-1,n
 assert n+c[h+1]==0

def check(t,d,r):
 valid(t,d,r);a=m.runs(t,d,r);b=merge((x,y) for x,y,n in events(d,r['rows']) if n!=1);assert a==b
 return a
@lru_cache(None)
def free(key):
 d,r=json.loads(key);return single.profile(T,d,r,valid,check)

def point(r,x):return sum(a<=x<=b for a,b in r['rows'])
def describe(d,r):
 y=check(T,d,r);rows=r['rows'];cells=list(events(d,rows));x=y[0][0] if y else d[0];k=point(r,x)
 assert check(T,d,dict(rows=rows[::-1]))==y
 assert all(replay.point(T,r,z)['hit']==(n!=1)==at(z,y) for i,j,n in cells for z in (i,j))
 drops=[]
 for i in range(len(rows)):
  w=dict(rows=rows[:i]+rows[i+1:]);u=check(T,d,w)
  drops.append(dict(row=i,ans=u,effect='global' if bool(u)!=bool(y) else 'local' if u!=y else 'stable'))
 fields=free(m.enc([d,r]));witness={}
 for name,path,_ in m.fields(T,r):
  f=fields[name];effect=f['effect'];v=f['examples'][effect];u=m.changed(r,path,v);a=check(T,d,u)
  assert effect==('global' if bool(a)!=bool(y) else 'local' if a!=y else 'stable')
  witness[name]=dict(path=path,edit=v,ans=a)
 assert rows[0][0]==d[0] and rows[-1][-1]==d[1]
 assert all(a<c and b<e for (a,b),(c,e) in zip(rows,rows[1:]))
 seams=[]
 for i,((a,b),(c,e)) in enumerate(zip(rows,rows[1:])):
  if b+1==c:continue
  out=budget.solve(a,b,c,e);cuts=out['cuts'];assert out['width']==sum(j-i+1 for i,j in y)
  for z in set(cuts):
   new=rows[:i]+[[a,z],[z+1,e]]+rows[i+2:];assert not check(T,d,dict(rows=new))
   assert max(abs(z-b),abs(z+1-c))==out['radius']
  assert y==((min(b+1,c),max(b,c-1)),)
  seams.append(dict(first=i,**out))
 assert len(seams)==int(bool(y))
 if y:
  assert k in [0,2];txt=f'At the first affected integer {x}, {k} rows apply. Every integer from {x} through {y[0][1]} has this count; the rest have one.'
 else:txt=f'From {d[0]} through {d[1]} the rows meet at consecutive integers, exactly one per tick.'
 return dict(answer=y,cells=cells,kind=['gap','clean','overlap'][k],drop=drops,fields=fields,released=witness,repair=seams,explain=txt)

def wrong(d,r):
 # Deliberately deficient global decision procedures, not attributed to producer.
 l,h=d;s=r['rows'];u=sorted(s);c=list(events(d,s));fst=u[0];lst=u[-1]
 return dict(gap_only=any(n==0 for _,_,n in c),overlap_only=any(n>1 for _,_,n in c),
  endpoints_only=any(point(r,x)!=1 for x in d),mass=sum(b-a+1 for a,b in s)!=h-l+1,
  interior=any(b+1!=p for (_,b),(p,_) in zip(u,u[1:])),first=len(u)>1 and fst[1]+1!=u[1][0],
  no_clip=fst[0]!=l or lst[1]!=h or any(b+1!=p for (_,b),(p,_) in zip(u,u[1:])),
  input_order=s[0][0]!=l or s[-1][1]!=h or any(b+1!=p for (_,b),(p,_) in zip(s,s[1:])),
  adjacent_open=any(b!=p for (_,b),(p,_) in zip(u,u[1:])),
  width_one=any(n!=1 and i==j for i,j,n in c), parity=any(n%2==0 for _,_,n in c),
  ignore_left=any(n!=1 and j>l for i,j,n in c),ignore_right=any(n!=1 and i<h for i,j,n in c),
  skip_first_row=any(n!=1 for i,j,n in events(d,s[1:])))

def survive(d,items):
 out=None
 for r,positive in items:
  assert bool(check(T,d,r))==positive
  p={k for k,v in wrong(d,r).items() if v==positive};out=p if out is None else out&p
 return sorted(out)

def probes(d,r,w):
 l,h=d;z=l+1;assert l+3<=h
 clean,bad,path,x=controls.pair(T,d,r)
 assert check(T,d,bad)==((x,x),) and not check(T,d,clean)
 # These are synthetic checks of the general band predicate, not the problem-specific scope.
 fixtures=dict(left=([[z,h]],True),right=([[l,h-1]],True),reverse=([[z,h],[l,l]],False),
  clipped=([[l-1,z],[z+1,h+1]],False),triple=([[l,h],[z,z],[z,z]],True),
  balanced=([[l,z],[z,z],[z+2,h]],True),wide=([[l,l],[h,h]],True))
 assert all(bool(check(T,d,dict(rows=s)))==a for s,a in fixtures.values())
 held=[(r,bool(check(T,d,r))),(w,bool(check(T,d,w)))];initial=survive(d,held)
 kill={name:[k for k in initial if wrong(d,dict(rows=s))[k]!=exp] for name,(s,exp) in fixtures.items()}
 assert set(initial)==set().union(*map(set,kill.values()))
 from itertools import combinations
 minimal=next(v for n in range(8) for v in combinations(fixtures,n) if set().union(*(set(kill[k]) for k in v))==set(initial))
 return dict(erased=[clean,bad],change=path,x=x,fixtures=fixtures,pass_both=initial,kill=kill,minimal=minimal)
