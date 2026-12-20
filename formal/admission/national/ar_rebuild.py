"""Compare two structurally different closed mathematical encodings.
Fix the two opponents by symmetry, not the first-place finishers. Use projections
of the original plan counts as witnesses; re-check mapping separately in Lean.
"""
from dual import *
import itertools

def flip(name):return name.translate(str.maketrans('BC','CB'))
def transpose(w):return {flip(k):v for k,v in w.items()}

def main():
 data=json.load(gzip.open('ar-result.gz'));prof=data['profile'];require(data['minimum']==21,'prior witness')
 # Symbol names are all replaced; integer flow instead of twelve transition counts.
 # One region: shortlist A,C -> A,B. Other by candidate relabeling.
 names='A0 A1 B0 B1 C0 C1 Ax Ay Bx By Cx Cy'.split();x=z.Ints(' '.join(names));p=Pair(x)
 A0,A1,B0,B1,C0,C1,Ax,Ay,Bx,By,Cx,Cy=x
 a=A0+A1;b=B0+B1;c=C0+C1;d=Ax+Ay;e=Bx+By;f=Cx+Cy
 n=a+b+c
 domain=[i>=0 for i in x];q=[Ax>=A0,Ay>=A1,By<=B1,Cy<=C1,
  A0+b==Ax+e,A1+c==Ay+f]
 # ABC BAC BCA make one chain in this order. Raise along it; amount leaving BCA
 # and amount arriving ABC can differ; equal mass + prefix constraints suffice.
 # ACB CAB CBA independently. This handles any strict single-step or double-step.
 r=[b<a,b<c,c!=a, f<d,f<e,d!=e]
 w=[a+B0>c+B1,d+Cx<e+Cy]
 gate=[a<=b+c,b<=a+c,c<=a+b,d<=e+f,e<=d+f,f<=d+e]
 full=[*domain,*q,*r,*w,*gate,a<d,n>=2];short=[*domain,*q,*r[:5],*w]
 def collapse(m):
  cells=['ABC','ACB','BAC','BCA','CAB','CBA'];return [sum(v for k,v in m.items()if k[i:i+3]==s)for i in (0,4) for s in cells]
 def transport(env):
  def chain(s,t,u,l,m,h,k,j,i):
   take=min(l-s,t);require(take>=0 and h<=u,'flow')
   return {j+'_'+i:take,i+'_'+i:s,j+'_'+j:t-take,k+'_'+i:l-s-take,k+'_'+j:m-(t-take),k+'_'+k:h}
  # work over ordinary integers here
  a=[env[k]for k in names];b,c,d,e,f,h,r,s,t,u,v,w=a
  m=chain(b,d,e,r,t,u,'BCA','BAC','ABC')|chain(c,f,h,s,v,w,'CBA','CAB','ACB')
  require(min(m.values())>=0 and collapse(m)==a,'lifting')
  return m
 for j,cs in enumerate([full,short]):
  for i,cond in enumerate([cs,list(reversed(cs))]):
   label=str(j)+str(i)
   p.run(label+'-below',cond+[n<21],'unsat')
   env=p.run(label+'-at',cond+[n==21],'sat');m=transport(env)
   from ar_question import trace
   for candidate in (m,transpose(m)):
    h=trace(candidate);require(h[0]['winner']=='A' and h[1]['winner'] in ('B','C'),'direct check')
 fixed=collapse(prof);p.run('exact',full+[k==v for k,v in zip(x,fixed)],'sat')
 # An actual adverse mutation on a *live* first-round condition. If the two finalists
 # may tie on the first ballot the bound changes. Resolve that branch in the test only.
 mutant=[*domain,*q,*r[:2],*r[3:],*w,*gate,a<d,n>=2,n<21]
 m=transport(p.run('ties',mutant,'sat'));print('ties',collapse(m),m)
 p.save('ar-projection.gz',ties=m)
if __name__=='__main__':main()
