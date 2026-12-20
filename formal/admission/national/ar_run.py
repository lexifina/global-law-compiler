"""Cross read two solver transcripts as explicit ballot boxes. Not law instances."""
import gzip,json,itertools,collections,sys
from pathlib import Path

def need(cond):
 if not cond:raise ValueError('contract')
ps=list(map(''.join,itertools.permutations('ABC')))
x=json.load(gzip.open('ar-result.gz'));y=json.load(gzip.open('ar-projection.gz'))
ks=sorted(x['profile']);need(len(ks)==12)

def orders(m):
 need(sorted(m)==ks and all(type(v)==int and v>=0 for v in m.values()))
 return [tuple(k.split('_')) for k in ks for j in range(m[k])]

def lift(m):
 def by(c):return [m[c+t]for t in '01xy']
 a0,a1,ax,ay=by('A');b0,b1,bx,bY=by('B');c0,c1,cx,cY=by('C')
 def chain(s,t,u,g,h,k):
  mid=min(t,g-s);return s,mid,t-mid,g-s-mid,h-t+mid,k
 b=chain(a0,b0,b1,ax,bx,bY);c=chain(a1,c0,c1,ay,cx,cY)
 l=orders(dict(zip(ks,(b[0],c[0],*b[1:],*c[1:]),strict=True)))
 need([sum(row[i]==t for row in l)for i in range(2)for t in ps]==[a0,a1,b0,b1,c0,c1,ax,ay,bx,bY,cx,cY]);return l

def scores(l):
 n=len(l);first=collections.Counter(k[0]for k in l);pool=sorted('ABC',key=first.get if len(first)==3 else lambda k:first[k],reverse=True)[:2]
 marks=collections.Counter(next(i for i in k if i in pool)for k in l)
 def duels(opp):return sum(k.index('A')<k.index(opp)for k in l)
 state=(0 if len({first[i]for i in 'ABC'})<3 else 1 if first[pool[0]]*2>n else
  2 if 'A'not in pool else 3 if marks['A']*2==n else 4 if marks['A']*2>n else 5)
 return [*(first[k]for k in 'ABC'),duels('B'),duels('C'),state]

def result(l):
 ok=all(a+'_'+b in ks for a,b in l)
 p,q=(scores([row[j]for row in l])for j in (0,1))
 return [len(l),int(ok),int(ok and len(l)>=2 and p[-1]==4 and q[-1]==5 and q[0]>p[0]),*p,*q]

def cases():
 neg=0
 for k,v in x['runs'].items():
  if v['z3']!='sat':continue
  try:l=orders(v['model'])
  except ValueError:
   need(k.startswith('without:')and k.endswith(':count') and min(v['model'].values())<0);neg+=1;continue
  yield k,l
 need(neg==8)
 for k,v in y['runs'].items():
  if v['z3']!='sat':continue
  l=lift(v['model']);yield k,l;yield 'flip-'+k,[(s.translate(str.maketrans('BC','CB')),t.translate(str.maketrans('BC','CB')))for s,t in l]
 clean=orders(x['profile']);yield 'empty',[]
 for i,(s,t) in enumerate(itertools.product(ps,repeat=2)):yield 'card'+str(i),clean+[(s,t)]
 for i in range(len(clean)):yield 'omit'+str(i),clean[:i]+clean[i+1:]
 for i in range(3):yield 'scale'+str(i),clean*(i+2)

def lean(l):
 return '['+','.join('('+a.lower()+','+b.lower()+')'for a,b in l)+']'

if __name__=='__main__':
 rows=list(cases());out=[result(l)for _,l in rows];mutate=sys.argv[1]=='bad'
 print('import Rounds\nopen Runoff Poll Rank')
 for j,((k,l),r) in enumerate(zip(rows,out)):
  name=f'b{j}'
  print(f'def {name} : Box := {lean(l)}')
  if mutate and j>=36:continue
  val=r[2]^mutate
  print(f'example : count {name} = {str(bool(val)).lower()} := by decide')
  if val and not mutate: print(f'example : 21 ≤ {name}.length := least {name} (by decide)')
 if not mutate:
  print('def main : IO Unit := do')
  for j in range(len(rows)):print(f'  IO.println (inspect b{j})')
  print('stats',len(out),len({str(l)for _,l in rows}),sum(r[0] for r in out),sum(r[2]for r in out),collections.Counter(v for r in out for v in (r[8],r[-1])),file=sys.stderr)
  print('solvers',len({str(l)for k,l in rows[:36]}),[k for k,l in rows[:36]if result(l)[2]],file=sys.stderr)
  Path('expect.new').write_text(''.join(str(r)+'\n'for r in out))
