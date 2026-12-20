from ie_plain import *
# verify the second anchor, permit no unbound base
w,single=[q for r,q in anchors if '177' in q or 'additional subscription vote' in q]
check(w.startswith('5. Each member') and 'one additional subscription vote for each share of the additional capital subscribed' in w,'supplement')
base=int(re.fullmatch('No additional membership votes \\(apart from the ([1-9][0-9]*) membership votes .*',single)[1]);check(base==177,'base')

def make(rows,names='ABCDIO'):
 # Do not trust reported totals. Allocate one share to each entry after the first.
 out={}
 for i in names:
  n,t=rows['n'+i],rows['s'+i]
  check(type(n)==type(t)==int and 0<=n<=t and (n>0 or t==0),'data')
  if n:out[i,0]=t-n+1
  for j in range(1,n):out[i,j]=1
 return out

def score(U,S):
 from fractions import Fraction as F
 v=sum(U[i]+base for i in S);s=sum(U[i]for i in S)
 V=sum(U.values())+base*len(U);T=sum(U.values())
 return v,V,s,T,F(v,V)>=F(2,3),F(s,T)>=F(55,100)
def trace(m):
 U=make(m);A,B,C,D=groups=[set(k for k in U if k[0]in mask) for mask in ('IAC','IBD','IAB','ICD')]
 check(all(int(i in A)+int(i in B)==int(i in C)+int(i in D)for i in U),'trace')
 scores=[score(U,q)for q in groups];check([all(r[-2:])for r in scores]==[True,True,False,False],'expected')
 check({r[-2:]for r in scores[2:]}=={(False,True),(True,False)},'split');return len(U),sum(U.values()),scores

def plants():
 for a,b in [('not less','less'),('than','than or equal to'),('Governors','Governor'),('in favour','against'),('total voting','exercised voting'),('two-thirds','three-fifths'),('percent','per mille'),('subscribed','issued'),('immediately','conditionally'),('representing','or representing'),('shall','may'),('55','55.1')]:
  try:parse(s.replace(a,b))
  except ValueError:pass
  else:raise ValueError('plant '+a)
 flipped=0
 for p in (1,10,33,54,56,66,80,99):
  x,y=parse(s.replace('55',str(p)));check(x==v and y==(p,100),'flip')
  for a in (54,55):flipped+=int((100*a>=p*100)!=(a>=55))
  check((max(55,p)-1>=55)!=(max(55,p)-1>=p),'outcome')
 for prefix in ('Ą','\t','л','\n',' ','.','1','十'):
  t=prefix+text;check(parse(t[t.index(s):][:len(s)])==(v,h),'stable')
 # one exact equality in each direction in the stress class
 for n,m,y,a in [(3,3,2,2),(4,20,3,11)]:
  U=make(dict(nA=y,sA=a,nB=n-y,sB=m-a),'AB');i,j,k,t,V,H=score(U,[x for x in U if x[0]=='A']);check(V and H and ((3*i==2*j,100*k==55*t)==(n==3,n==4)),'ties')
 print('12 reject 8 changed percentage 8 stable 2 boundaries')
if __name__=='__main__':plants()
