"""Distinct-level opposition in filled-seat contests. One private frontier, not per-cell credits."""
from dual import *
from pl_eval import seats,pin,read,ballot
import collections,sys

def forecast(s,k,strict=True):
 # This conjecture only generates challengers for independent constraints, not input facts.
 d=k*(k-1)//2
 if k>=s:return None
 y=(s*(k-1)+int(strict)+d)//(s-k)+1;x=y+k-1
 v=s*x+int(strict)+k*y+d
 return v,y,(v+s-1)//s

def witness(s,k,v,y,b):
 x=y+k-1;extra=x-y+2;q,r=divmod(extra,s-1)
 front=[x+q+(i<r) for i in range(s-1)]+[y-1]
 rows=[front]+[[u]for u in range(y,x+1)]
 a=read(s,rows);require((a['v'],a['B'])==(v,b) and a['levels']==list(range(y,x+1))==a['passed'] and a['awards']==[s]+[0]*k and a['bottom']==y-1,'trace')
 return rows,a

def run(s,k):
 levels=[z.Int('x'+str(i)) for i in range(k)];x=levels[-1];y=levels[0];w,v,b=z.Ints('w v b');r=Pair(levels+[w,v,b])
 h={'total':v>=w+z.Sum(levels),'selection':w>s*x,'half':v<2*s*y,**{'ascending'+str(i):a<c for i,(a,c)in enumerate(zip(levels,levels[1:]))}}
 domain=[w>=0,v>=1,b>=1,y>=1,x<=b,v<=s*b,b<=v]
 # bare constraints stronger for lower bound. Check background separately with types restored.
 ds=list(h.values());bg=domain+ds[:2]+ds[3:];r.run('background',bg,'sat');r.run('opposite',bg+[z.Not(h['half'])],'sat')
 r.run('half_live',domain+[h['half']],'sat')
 ans=forecast(s,k);row=dict(s=s,k=k)
 if ans is None:
  require(k==s,'range');r.run('crowded',ds,'unsat');row['deletion']=r.deletions(h,[])
 else:
  m,l,n=ans;rows,trace=witness(s,k,m,l,n);row.update(rows=rows,trace=trace)
  a=r.run('joint',domain+ds,'sat')
  r.run('attain',domain+ds+[v==m,b==n,w==sum(rows[0])]+[t==c[0]for t,c in zip(levels,rows[1:],strict=True)],'sat')
  r.run('less',ds+[v<m],'unsat');r.run('fewer',ds+[v<=s*b,b<n],'unsat')
  row['deletion']=r.deletions(h,[v<m])
  # Allow a draw at the list cutoff, lower envelope only. It is not asserted draws were actually held.
  t=forecast(s,k,False)[0];draw=[h['total'],w>=s*x,*ds[2:]]
  r.run('tie_bound',draw+[v<t],'unsat');r.run('tie_attain',draw+domain+[v==t],'sat');row['tie_relaxed']=t
  # No two qualifying entrants on the SAME initially unsuccessful list:
  # W > S times that list total, which is greater than the district common quotient.
  r.run('same_list',[w>s*(levels[0]+levels[1]),w<=v,2*s*levels[0]>v,2*s*levels[1]>v],'unsat')
 row.update(atoms=r.checks,runs=r.out);return row

def main(which,step):
 d=[];p=Path('pl-front'+str(which)+'.gz');require(not p.exists(),'new scratch')
 for s in seats()[which::step]:
  for k in range(2,s+1):d.append(run(s,k))
  print(s,len(d),sum(len(e['runs'])for e in d),sum(e['atoms'] for e in d),flush=True)
 f=Path(str(p)+'.new');f.write_bytes(gzip.compress(json.dumps(dict(pin=pin,vers=g.VERS,data=d),sort_keys=True).encode(),mtime=0));require(json.load(gzip.open(f))['data']==d,'readback');f.rename(p)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
