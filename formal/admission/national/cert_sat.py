"""Verify a local proof-producing closure translation, no statutory text or scoring."""
from dual import Pair, z, require, json, gzip, Path
from cert_read import verify

def check(n,b):
 I=range(n)
 def sym(prefix):return [z.Int(prefix+str(i))for i in I]
 a,o,x,r=map(sym,'aoxr');w=[sym('w'+str(i)+'_')for i in I]
 gross=[a[i]+o[i]+sum(w[i]) for i in I]
 p=Pair(a+o+x+r+sum(w,[]));dom=[];base=[]
 for i in I:
  dom.extend([a[i]>=0,o[i]>=0,w[i][i]==0,gross[i]>0,*[v>=0 for v in w[i]]]);base.extend([x[i]>=0,x[i]<=1,r[i]>=0,r[i]<n])
 def trigger(i,mask,plant='ok'):
  score=0 if plant=='fixed' else a[i]
  for j in I:
   if plant=='lost' and j==0:continue
   score=score+z.If(mask[j],w[i][j],0)
  return 2*score>=gross[i]+(plant!='tie')
 # Opposite-polarity bits start set iff b=0. n synchronous stages.
 rounds=[[z.BoolVal(b==0)]*n]
 for _ in I:rounds.append([trigger(i,rounds[-1]) for i in I])
 final=rounds[-1];bad=z.Or(*[final[i]!=(x[i]==1)for i in I]);full=[m==1 for m in x]
 def cert(plant='ok'):
  uses=[]
  for i in I:
   earlier=[]
   for j in I:
    lt=r[j]<r[i]
    if plant=='equal':lt=r[j]<=r[i]
    if plant=='reverse':lt=r[j]>r[i]
    if plant=='equation':lt=z.BoolVal(True)
    earlier.append(z.If(lt,full[j],z.BoolVal(b==0)))
   hit=trigger(i,earlier,plant);miss=trigger(i,full,plant)
   if b==0:hit=z.Not(hit);miss=z.Not(miss)
   uses.append(z.If(x[i]==b,hit,z.BoolVal(True) if plant=='unguarded' else z.Not(miss)))
  return uses
 # Canonical bounded rank, default zero if no change
 ranks=[];des=[]
 for i in I:
  k=z.IntVal(0)
  for j in reversed(I):k=z.If(rounds[j+1][i]==z.BoolVal(b==1),j,k)
  ranks.append(r[i]==k);des.append(x[i]==z.If(final[i],1,0))
 p.run('exists',dom+ranks+des+base+cert(),'sat')
 p.run('too_wide',dom+base+cert()+[bad],'unsat')
 p.run('too_narrow',dom+ranks+des+[z.Not(z.And(*(base+cert())))],'unsat')
 for plant in ['equal','equation','unguarded','tie','fixed','lost','reverse']:
  # Reversing rank orientation bijects bounded ranks; sound but may reject canonical cases.
  test='unsat' if plant=='reverse' or n==1 and plant in ['equal','equation','lost'] else 'sat'
  p.run(plant,dom+base+cert(plant)+[bad],test)
  if plant in ['reverse','lost','fixed','tie','unguarded']:
   expect='unsat' if plant=='unguarded' or n==1 and plant in ['lost','reverse'] else 'sat'
   p.run('reject_'+plant,dom+ranks+des+base+[z.Not(z.And(*cert(plant)))],expect)
 for label,record in p.out.items():
  if 'model'in record:verify(n,b,label,record['model'])
 f='cert'+str(n)+str(b)+'.gz';p.save(f,n=n,b=b);Path(f+'.new').rename(f)
if __name__=='__main__':
 for n in [1,2,3]:
  for b in range(2):print(n,b,flush=True);check(n,b)
