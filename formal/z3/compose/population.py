"""Population strength. One full slate; integer multiplicities of exchangeable persons.
This checker is a conditional exercise only; see population.md for scope limitations.
"""
from islands import read,PATH,H
from electorate import make
import z3,cvc5,time,json
from collections import Counter
assert __debug__
controls={'min':{**dict.fromkeys(range(20,40),'sat'),**dict.fromkeys(range(41,51),'unsat')},
 'trigger':{**dict.fromkeys(range(5,20),'unsat'),**dict.fromkeys(range(39,45),'sat'),38:'unsat'},
 'frac':dict(quinto='sat',sexto='sat',sétimo='sat',oitavo='sat',nono='sat',vigésimo='unsat')}
links={'seats':['assembly','allocation'],'regions':['allocation','territory'],'fields':['allocation'],
 'allFields':['allocation'],'everyLocal':['origins','territory','islands'],'atLeastOne':['origins'],
 'equal':['origins'],'ratio':['balance'],'limit':['extras','assembly']}
All=lambda fs:z3.And(list(fs))

def build(d,rows,mode='base'):
 v=d['values'];n=v['seats'];R=d['names'];a,b=R[-2:]
 assert mode in ('base','joint','principalsEqual','principalBalance','noWaiver','manifest','noExtras','noIsles','principalsLocal','unlinked','quotaBoth')
 assert all(len(t)==5 and t[0] in R and t[1] in (['island-'+str(i) for i in range(1,10)] if t[0]==b else [None] if t[0]==a else d['districts'][R.index(t[0])]) and t[3] in 'FM' and type(t[4]) is int and t[4]>0 for t in rows)
 assert len(set(t[:-1] for t in rows))==len(rows)
 I=list(range(len(rows)));total=sum(r[4] for r in rows)
 P=[z3.Int('principal_'+str(i)) for i in I];A=[z3.Int('alternate_'+str(i)) for i in I];C=[p+h for p,h in zip(P,A)]
 bg={};law={};W=[r[4] for r in rows]
 bg['stock']=All(z3.And(0<=P[i],0<=A[i],C[i]<=W[i])for i in I)
 def groups(*axes):
  g={}
  for i,r in enumerate(rows):g.setdefault(tuple(r[j] for j in axes),[]).append(i)
  return g
 reg=groups(0);loc=groups(0,1);field=groups(2);sex=groups(3)
 assert set(reg)=={(r,)for r in R} and set(sex)=={('F',),('M',)}
 for j,h in enumerate(d['districts']):assert {k[1]for k in loc if k[0]==R[j]}==set(h)
 def sums(U,g):return {k:sum(U[i] for i in h) for k,h in g.items()}
 def dh(U,g):
  w=sums(W,g);x=sums(U,g)
  # smallest selected W_i/x_i >= largest unselected W_j/(x_j+1); x_i=0 vacuous.
  return All(w[i]*(x[j]+1)>=w[j]*x[i]for i in g for j in g if i!=j)
 law['seats']=sum(P)==n
 if mode!='unlinked':law['regions']=dh(P,reg)
 if mode=='joint':law['fields']=dh(P,groups(0,2))
 elif mode!='unlinked':law['fields']=dh(P,field)
 law['allFields']=All(x>=1 for x in sums(C,field).values())
 local=sums(P if mode=='principalsLocal' else C,loc)
 law['everyLocal']=All(x>=1 for (r,l),x in local.items() if l and (r!=b or mode!='noIsles'))
 law['atLeastOne']=All(sums(C,reg)[r,]>=1 for r in [a,b])
 by=sums(P if mode=='principalsEqual' else C,reg);law['equal']=by[a,]==by[b,]
 def balance(U):return All(100*x>=v['min']*sum(U)for x in sums(U,sex).values())
 exc=min(sums(W,sex).values())*100<v['trigger']*total
 law['ratio']=z3.Or(exc and mode!='noWaiver',mode=='manifest',balance(P if mode=='principalBalance' else C))
 if mode=='quotaBoth':law['ratio']=z3.And(law['ratio'],z3.Or(exc,balance(P),sum(P)==0))
 law['limit']=sum(A)*v['frac']<=n
 if mode=='noExtras':bg['noExtras']=sum(A)==0
 return bg,law,P+A

# Verification of each SAT assignment by sorting exact highest averages, no solver expressions.
from fractions import Fraction

def replay(d,rows,mode,model):
 v=d['values'];n=v['seats'];R=d['names'];a,b=R[-2:];N=len(rows)
 p=model[:N];q=model[N:];c=[i+j for i,j in zip(p,q)];w=[r[-1]for r in rows]
 assert len(model)==2*N and all(type(i) is int and type(j)is int and i>=0 and j>=0 and i+j<=u for i,j,u in zip(p,q,w))
 assert mode!='noExtras' or not sum(q)
 def add(U,axis):
  t=Counter()
  for row,num in zip(rows,U):t[tuple(row[i] for i in axis)]+=num
  return t
 def dh(axis):
  x=add(p,axis);W=add(w,axis)
  # At a tie choose selected marginal first. Compare with whole top-K distribution.
  top=sorted(((Fraction(m,j),j<=x[g],g) for g,m in W.items()for j in range(1,sum(p)+1)),reverse=True)[:sum(p)]
  return Counter(g for _,_,g in top)==x
 def roll(U,i):return {k[0]:x for k,x in add(U,[i]).items()}
 def balance(U):return 100*min(roll(U,3).values())>=v['min']*sum(U)
 cr=roll(c,0);pr=roll(p,0);eq=pr if mode=='principalsEqual' else cr
 good={'seats':sum(p)==n,'regions':dh([0]),'fields':dh([0,2] if mode=='joint' else [2]),
  'allFields':min(roll(c,2).values())>=1,'everyLocal':all(x>0 for (r,l),x in add(p if mode=='principalsLocal' else c,[0,1]).items() if l and (mode!='noIsles' or r!=b)),
  'atLeastOne':min(cr[a],cr[b])>=1,'equal':eq[a]==eq[b], 'limit':sum(q)<=n//v['frac'],
  'ratio':(min(Fraction(u,sum(w)) for u in roll(w,3).values())<Fraction(v['trigger'],100) and mode!='noWaiver') or mode=='manifest' or (balance(p if mode=='principalBalance' else c) and (mode!='quotaBoth' or balance(p)))}
 if mode=='unlinked':del good['regions'],good['fields']
 return dict(principals=sum(p),alternates=sum(q),p_region=pr,c_region=cr,p_field=roll(p,2),p_sex=roll(p,3),c_sex=roll(c,3),violates=[k for k,x in good.items()if not x])

def second(smt,termNames):
 tm=cvc5.TermManager();s=cvc5.Solver(tm);s.setOption('tlimit-per','3500');s.setOption('produce-models','true')
 parser=cvc5.InputParser(s);parser.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6,smt,'frozen');sm=parser.getSymbolManager()
 while True:
  cmd=parser.nextCommand()
  if cmd.isNull():break
  assert not cmd.invoke(s,sm)
 t=time.perf_counter();res=str(s.checkSat());out={'result':res,'ms':round((time.perf_counter()-t)*1000,2)}
 if res=='sat':
  by={str(x):x for x in sm.getDeclaredTerms()}
  out['model']=[s.getValue(by[k]).getIntegerValue()for k in termNames]
 return out

def ask(d,rows,mode='base',full=True):
 bg,law,xs=build(d,rows,mode);v=list(map(str,xs));steps={};pos=list(law)
 def check(name,subset=None,neg=False):
  subset=pos if subset is None else subset
  terms=[law[k]for k in subset];m={'not':z3.Not(All(terms))} if neg else {k:law[k]for k in subset}
  body={**bg,**m}
  # Same SMT-LIB byte string in both. Source names are stored alongside in order.
  smt=header+''.join('(assert '+f.sexpr()+')\n' for f in body.values());s=z3.SolverFor('QF_LIA');s.set(timeout=3500);s.from_string(smt)
  t=time.perf_counter();res=str(s.check());z={'result':res,'ms':round((time.perf_counter()-t)*1000,2)}
  if res=='sat':
   model=s.model();z['model']=[model.eval(x,model_completion=True).as_long()for x in xs]
  c=second(smt,v)
  for out in [z,c]:
   if out['result']=='sat':
    rec=replay(d,rows,mode,out['model']);out['story']=rec
    assert bool(set(subset)&set(rec['violates']))==neg,(name,subset,neg,rec)
  status=res if c['result']==res else 'unknown'
  steps[name]=dict(terms=list(body),sha256=H(smt.encode()),z=z,c=c,result=status)
  return status
 header='(set-logic QF_LIA)\n'+''.join(f'(declare-fun {x} () Int)\n' for x in v)
 out=dict(values=d['values'],input=d['record'],mode=mode,steps=steps)
 if full:out.update(header=header,assertions={k:f.sexpr()for k,f in {**bg,**law,'not':z3.Not(All(law.values()))}.items()})
 check('background',[]);res=check('positive');check('negative',neg=True)
 if full and res=='unsat':
  core=pos[:]
  for k in pos:
   less=[i for i in pos if k!=i];without=check('-'+k,less)
   if without=='sat':continue
   if core!=pos:
    less=[i for i in core if k!=i];without=check('shrink-'+k,less)
   if without=='unsat':core=less
  out['core']=core;check('core',core)
  out['core_minimal']=all(steps['-'+k]['result']=='sat' or steps.get('shrink-'+k,{}).get('result')=='sat' for k in core)
 out['decided']=all(i['result'] in ('sat','unsat')for i in steps.values())
 return out

if __name__=='__main__':
 import sys
 try:d=read(json.load(open(sys.argv[1] if len(sys.argv)>1 else PATH)))
 except (ValueError,AssertionError,KeyError,TypeError,IndexError) as e:
  print(json.dumps(dict(verdict='UNKNOWN',problem=str(e))));sys.exit(2)
 rows=make(d);print(json.dumps(dict(question='Full slate for given hypothetical population?',verdict='UNKNOWN',source=d,links=links,rows=rows,projection=ask(d,rows)),ensure_ascii=False))
