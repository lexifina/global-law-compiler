"""Literal quotient allocation and initial contrasts only. No simultaneous processing rule."""
from fractions import Fraction as F
from pl_bind import check,sha,json,pathlib,load,sites
pin='6866355f91e747d260fa174df120fbd9f19d0e1e2165f04d17866c1924c848a7'

def seats():
 a=load();b=pathlib.Path('pl-fields').read_bytes();check(sha(b)==pin,'field ledger');fs=json.loads(b)
 for n,u in a.items():
  t=u['text'];p=fs[str(n)];check(p['source']==u['source'] and p['text']==t,'identity')
  for rec,(role,v,l,r,i,j) in zip(p['fields'],sites(n,t),strict=True):
   check(rec==dict(role=role,value=v,start=l,end=r,bytes=[i,j],sha256=sha(t.encode()[i:j]),path='exploratory'),'binding')
 f=lambda n:[row['value']for row in fs[str(n)]['fields']]
 totals=[{'dwunastu':12,'szesnastu':16,'dwudziestu':20}[s.split()[-1]]for s in f(50)[1:]]
 low=int(f(53)[1].split()[-2]);check('mniej niż' in f(53)[1] and 'jeden lub więcej' in f(53)[0],'envelope')
 check('1, 2, 3 itd.' in f(68)[1] and 'największych' in f(68)[2] and 'kolejna względna większość' in f(68)[5],'award')
 check('przekracza połowę' in f(69)[1] and 'mniejszą' in f(69)[4] and 'najmniejszą' in f(69)[4]and 'ogólnej sumy ważnych głosów' in f(69)[7],'entrant')
 return sorted(set(totals)|{s for m in totals for s in range(low,m-low+1)})

def ballot(s,rows):
 check(len(rows)>1 and all(all(type(i)==int and i>=0 for i in r) for r in rows),'marks')
 marks={(i,j):v for i,r in enumerate(rows) for j,v in enumerate(r)}
 total=sum(marks.values());b=max(max(marks.values()),(total+s-1)//s);out=[[]for _ in range(b)];start=0
 for k,v in marks.items():
  for i in range(v):out[(i+start)%b].append(k)
  start+=v
 check(all(len(set(a))==len(a) and 1<=len(a)<=s for a in out),'votes')
 # full column recount, not just total
 re=dict.fromkeys(marks,0)
 for a in out:
  for k in a:re[k]+=1
 check(re==marks,'recount');return out

def read(s,rows,*,weak=False,equal=False,party=False,last=False):
 B=ballot(s,rows);v=sum(map(len,B));totals=list(map(sum,rows));q=sorted(((F(t,d),i)for i,t in enumerate(totals)for d in range(1,s+1)),reverse=True)
 check(q[s-1][0]>q[s][0],'draw');a=[i for _,i in q[:s]];winners=[];others={};lasts=[]
 for i,row in enumerate(rows):
  m=a.count(i);t=sorted(row,reverse=True)
  if m:
   check(m<=len(t) and t[m-1]>0 and (m==len(t)or t[m-1]>t[m]),'unresolved')
   winners+=t[:m];lasts.append(t[m-1]);continue
  for j,p in enumerate(row):
   test=totals[i] if party else p;h=q[s-1][0]/2 if last else F(v,s*2)
   if (test>=h if weak else test>h):others[i,j]=p
 lower=lambda p:sum(1 for x in winners if x<p or equal and x==p)
 hits={k:t for k,t in others.items()if lower(t)==1}
 return dict(s=s,v=v,B=len(B),totals=totals,awards=[a.count(i)for i in range(len(rows))],bottom=min(lasts),quota=str(F(v,s*2)),passed=sorted(others.values()),levels=sorted(set(hits.values())))
