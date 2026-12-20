"""Semantic challenge to a distinct encoding of a live three-list subbranch.
Find a separating tally for each edit; then verify prewritten prints and stable control.
"""
from pl_check import *

A=[[4,4,4,4,3,3,1],[3],[2]]
B=[[4,4,4,3,3,3,1],[3],[2]]
C=[[4,4,4,3,3,3,1],[2,1],[2]]
D=[[4,4,3,3,3,3,2],[3],[2]]
E=[[6,6,6,6,6,6,5],[2,1],[2]]
ops=['printed','weak','party','last','equal']

def replay(rows):
 out={}
 for op in ops:
  trial=ranks(7,rows,op);require(trial==read(7,rows,**({}if op=='printed'else{op:True})),'trace')
  out[op]=[trial['passed'],trial['levels']]
 return out

def main():
 a=z.Ints('w1 w2 w3 w4 w5 w6 w7');b=z.Ints('u v');c=z.Int('t');var=a+b+[c];w=z.Sum(a);p=z.Sum(b);v=w+p+c
 bg=[x>0 for x in a]+[b[0]>0,b[1]>0,c>0,w>7*p,w>7*c]+[u>=t for u,t in zip(a,a[1:])]+[a[-2]>a[-1],b[0]>=b[1]]
 # under bg I alone gets all 7 seats, uniquely weakest and unambiguous seat set
 wins={}
 for op in ops:
  passes=[];hits=[]
  for i,u in enumerate(b+[c]):
   ok={'printed':14*u>v,'weak':14*u>=v,'last':14*u>w,'party':14*(p if i<2 else c)>v,'equal':14*u>v}[op]
   hit=z.And(ok,z.And(a[-1]<=u,u<a[-2])if op=='equal'else z.And(a[-1]<u,u<=a[-2]))
   passes.append(ok);hits.append(hit)
  wins[op]=passes+hits
 def differs(op):return z.Or(*[a!=b for a,b in zip(wins['printed'],wins[op])])
 def match(op,rows,ans):
  extras=rows[1]+rows[2];guard=[]
  for j,x in enumerate(extras):
   ok=x in ans[0];hit=x in ans[1]
   if op=='party' and extras.count(x)>1:
    ok=F(sum(rows[j//2+1]))>F(sum(map(sum,rows)),14);hit=ok and sum(t<x for t in rows[0])==1
   guard.extend((wins[op][j]==ok,wins[op][j+3]==hit))
  return z.And(*guard)
 result={}
 for case,rows,infections in [('A',A,{'weak','last','equal'}),('B',B,{'equal'}),('C',C,{'party'}),('D',D,{'equal'}),('E',E,set())]:
  ans=replay(rows);require({o for o in ops if ans[o]!=ans['printed']}==infections,'case '+case+' '+str(ans));print(case,ans);result[case]=[rows,ans]
 # Real search, not a solver comparison of the prints.
 for op in ops[1:]:
  q=Pair(var);q.run('stable',bg+[z.Not(differs(op))],'sat')
  n,t=q.least(bg+[differs(op)],v);vals=[t[str(x)]for x in var];rows=[vals[:7],vals[7:9],vals[9:]];ans=replay(rows)
  require(ans[op]!=ans['printed'],'separating');print(op,n,rows,ans['printed'],ans[op]);fix=[x==y for x,y in zip(var,vals)]
  q.run('recount',bg+fix+[z.Not(z.And(match(op,rows,ans[op]),match('printed',rows,ans['printed'])))],'unsat')
  q.save('mut-'+op+'.gz',rows=rows,ans=ans,n=n,prints=result,fields=pin)
  p=Path('mut-'+op+'.gz');require(not p.exists(),'file');Path(str(p)+'.new').rename(p)
if __name__=='__main__':main()
