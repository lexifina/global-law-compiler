"""Lower bound relaxation. d is a decision, k=prefix count. Closed QF_LIA.
Once noWait and symmetry put A on day d, order of future events starts with B.
Take the first A after d. p B's before it (p>=1). Count remaining days after it.
"""
from ca_fork import *

def cut(n,w,h,name):
 v=z.Ints('d k b p r a L U');obj=Pair(v);d,k,b,p,r,a,L,U=v
 D=dict(visible=b>d+h,pair=b<d+w,counts=k<n,prefix=d>=k,firstB=p>=1,firstA=r>=b+p-1,lastB=a>=r+w,
        tail=L>=a+n-k-1+n-p,disjoint=U>=2*n)
 # r is last B before first A-tail, b first B, L horizon, U union
 if name=='cover':obj.run('cover',list(D.values()),'unsat')
 else:
  L0=2*n+2*w-3;cs=list(D.values());obj.run('earlier',cs+[L<L0],'unsat');obj.run('fewer',cs+[U<2*n],'unsat')
  obj.run('bound',cs+[L==L0,U==2*n],'sat');print('earlier',obj.deletions(D,[L<L0]))
  # prove redundancy by stronger lower relaxed system; raw k<n and p>=1 not arithmetic dependencies
  E={k:v for k,v in D.items()if k not in {'pair','counts','firstB','disjoint'}};obj.run('core',list(E.values())+[L<L0],'unsat')
  alpha=Pair(v);print('arithmetic',alpha.deletions(E,[L<L0]));save(alpha,'arith')
  obj.run('noDisjoint',cs[:-1]+[U<2*n],'sat')
 save(obj,name)

def save(o,s):
 f=Path('ca-'+s+'.gz');o.save(str(f),n=n,w=w);f.with_suffix('.gz.new').rename(f)

def full():
 obj,D,rows,d=setup(n,w,w-2);p=n-1;R=2*n+2*w-3
 A=[*range(1,n),R];B=list(range(n+w-2,2*n+w-2))
 C=A;E=B[1:]+[R];cols=A+B+C+E;word=dict(zip(map(str,obj.x),[p,*cols],strict=True))
 check(read(word,n,w,w-2)==(R,2*n),'attain')
 for key in ['first','tight','late','extend','weak','alternate']:
  m=word.copy();H=w-2;W=w;N=n
  if key=='first':m['y0']=B[0]
  if key=='late':m['y'+str(n-1)]=R+w
  if key=='extend':W+=1
  if key=='weak':W-=1
  if key=='alternate':H+=1
  try:read(m,N,W,H)
  except ValueError:check(key!='tight','truth')
  else:check(key=='tight','attack '+key)
  print(key,'ok')
 cs=list(D.values());pin=[i==word[str(i)]for i in obj.x];m=obj.run('achieve',cs+pin,'sat');check(m==word,'witness')
 for lab,mutation in [('overlap',{'y0':B[0]}),('late',{'y'+str(n-1):R+w})]:
  given=word|mutation;obj.run(lab,cs+[i==given[str(i)]for i in obj.x],'unsat')
 save(obj,'achieve')
if __name__=='__main__':cut(n,w,w-2,'lower');cut(n,w,w-1,'cover');full()
