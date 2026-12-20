from dual import *
import ie_replay as data
from ie_replay import base,v,h
names='ABCDIO';names4=names[:4]
n={i:z.Int('n'+i)for i in names};t={i:z.Int('s'+i)for i in names};V=list(n.values())+list(t.values())
N=sum(n.values());T=sum(t.values());domain=[N>0]
for i in names:
 domain.extend([n[i]>=0,t[i]>=n[i],z.Or(n[i]>0,t[i]==0)])
def win(mask):
 s=sum(t[i]for i in mask);r=sum(n[i]for i in mask)
 return ((s+base*r)*v[1]>=(T+base*N)*v[0],s*h[1]>=T*h[0])
A,B,C,D=map(win,('IAC','IBD','IAB','ICD'))
winBoth=[*A,*B];loss=[z.Not(z.And(*C)),z.Not(z.And(*D))];trade=winBoth+loss

def trial():
 p=Pair(V);r=p.run; d=domain
 r('background',d,'sat');r('no-trade',d+[z.Not(z.And(*trade))],'sat')
 r('one-axis-V',d+[A[0],B[0],z.Not(C[0]),z.Not(D[0])],'unsat')
 r('one-axis-T',d+[A[1],B[1],z.Not(C[1]),z.Not(D[1])],'unsat')
 r('both-fail',d+winBoth+[z.Not(q) for q in (*C,*D)],'unsat')
 r('empty-cell',d+trade+[z.Or(*[n[i]==0 for i in names4])],'unsat')
 r('same-axis',d+trade+[z.Or(*[C[i]==D[i]for i in (0,1)])],'unsat')
 save(p,'twins'); fixed=[]
 for label,m,more in [('size',N,[]),('stock',T,[]),('stock_at_size',T,fixed)]:
  p=Pair(V);a=d+trade+more;lo,opt=p.least(a,m)
  if label=='size':fixed.append(N==lo)
  for k,f in p.out.items():
   if 'model'in f:f['trace']=json.loads(json.dumps(data.trace(f['model'])))
  print(label,lo,opt,data.trace(opt));res={}
  for i in range(len(trade)):
   res[str(i)]=p.run('drop'+str(i),d+more+trade[:i]+trade[i+1:]+[m<lo])is not None
  print('drops',res);save(p,label,lo=lo,drop=res)

def save(p,name,**info):
 fname='ie-'+name+'.gz';require(not Path(fname).exists(),'exists');p.save(fname,**json.loads(json.dumps(info)))
 # traces in runs serialized as lists
 Path(fname+'.new').rename(fname)
if __name__=='__main__':trial()
