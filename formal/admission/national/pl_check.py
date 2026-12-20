"""Cross-check finite lifting by rank counts (no sort of quotients).
Reconstruct all solver jobs for transcript comparison; not an independent proof of UNSAT.
"""
import collections,copy
import pl_front as f
from dual import *
from pl_eval import *

def ranks(s,rows,op='printed'):
 v=sum(sum(r) for r in rows);b=(v+s-1)//s;w=list(map(sum,rows))
 require(all(len(r)>0 and all(type(x)==int and x>=0 for x in r) for r in rows),'row')
 b=max(b,max(max(r)for r in rows));require(1<=b<=v,'ballots')
 # # entries >= T/d = sum_{w_i} min(s, floor(w_i*d/T))
 def elected(t,d):return t>0 and sum(min(s,n*d//t)for n in w)<=s
 n=[sum(elected(t,j)for j in range(1,s+1))for t in w];require(sum(n)==s,'tie')
 hold=[x for i,r in enumerate(rows)for x in r if x and sum(y>=x for y in r)<=n[i]]
 require(len(hold)==s,'filled');passed=[];hits=[]
 for i,r in enumerate(rows):
  if n[i]:continue
  for x in r:
   ok=2*s*x>v
   if op=='weak':ok=2*s*x>=v
   if op=='last':ok=any(2*x*j>t for j,t in zip(n,w) if j)
   if op=='party':ok=2*s*w[i]>v
   if not ok:continue
   passed.append(x)
   if sum((u<=x if op=='equal' else u<x)for u in hold)==1:hits.append(x)
 return dict(s=s,v=v,B=b,totals=w,awards=n,bottom=min(hold),quota=str(F(v,2*s)),passed=sorted(passed),levels=sorted(set(hits)))

def cell(row):
 s,k=row['s'],row['k'];names={'w','b','v'}|{'x'+str(i)for i in range(k)};used=set();cnt=collections.Counter()
 class Tape(Pair):
  def run(self,key,cs,expect=None):
   require(key not in used,'reuse');used.add(key);e=row['runs'][key];stmt=g.formula(cs)
   require(e['smt']==stmt and e['sha256']==sha(stmt.encode()),'script')
   got=e['z3'];require(got==e['cvc5']in ('sat','unsat')and (expect is None or expect==got),'status')
   cnt[got]+=1
   if got=='unsat':require('model'not in e,'no model');return None
   m=e['model'];require(m.keys()==names and all(type(i)is int for i in m.values()),'env')
   require(all(interpret(a,m)is True for a in cs),'assignment');self.checks+=len(cs);return m
 f.Pair=Tape
 try:out=f.run(s,k)
 finally:f.Pair=Pair
 require(used==row['runs'].keys()and out==dict(row,runs={})and all(row['deletion'].values()),'record')
 cnt['deletions']+=len(row['deletion']);cnt['atoms']+=out['atoms']
 if k<s:
  trace=ranks(s,row['rows']);require(trace==row['trace'],'independent')
  y=trace['levels'][0];x=y+k-1;t=trace['v'];require(2*s*y>t and 2*s*(y-1)<=t-(k+s),'step')
  require(1<=y-1<x<=trace['B'] and t==sum(range(y,x+1))+s*x+1,'attain');cnt['replays']+=1;cnt['marks']+=t
 return cnt

def audit():
 g.tools();cells={};cnt=collections.Counter()
 for i in range(3):
  d=json.load(gzip.open('pl-front'+str(i)+'.gz'));require(d['pin']==pin and d['vers']==g.VERS,'versions')
  require([(r['s'],r['k'])for r in d['data']]==[(s,k)for s in seats()[i::3]for k in range(2,s+1)],'grid')
  for row in d['data']:
   cnt+=cell(row);cells[row['s'],row['k']]=row
  print(i,cnt,flush=True)
 for s,k in [(3,2),(7,2),(20,19),(20,20)]:
  row=cells[s,k];tr=row.get('trace');print(s,k,'none'if not tr else (tr['v'],tr['B'],tr['bottom'],row['tie_relaxed']))
 for k in range(2,20):
  print(k,min((t['v'],t['B'],s)for (s,j),r in cells.items()if j==k and s>k for t in [r['trace']]))
 for probe in range(8):
  r=copy.deepcopy(cells[3,2]);a=r['runs']['attain']
  if probe==0:a['model']['b']+=1
  if probe==1:a['smt']+=' ';a['sha256']=sha(a['smt'].encode())
  if probe==2:a['z3']='unsat'
  if probe==3:r['rows'][0][0]-=1
  if probe==4:r['trace']['B']=11
  if probe==5:r['runs']['other']=a
  if probe==6:r['deletion']['half']=False
  if probe==7:a['model']['x2']=False
  try:cell(r)
  except ValueError:continue
  raise RuntimeError('attack passed '+str(probe))
 print('8 mutated records refused')
if __name__=='__main__':audit()
