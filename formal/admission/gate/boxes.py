from source import *
import z3 as z,cvc5
if z.get_version_string()!='4.15.4' or cvc5.__version__!='1.5.0':raise RuntimeError('solver versions')
# Formula independent of the reader's month table, ordinal algorithm and direct comparison.
def formula(op):
 tag=op[0]
 if tag==2:
  # only inner bounds needed after checking domain; equivalence separately proved by fastPair
  b,c=z.Ints('leftEnd rightStart');vals=op[2:4];vs=[b,c]
  bounds=[b>0,c>0];target=z.Or(c<=b,c-b>1)
 else:
  y,m,d,w=z.Ints('year month day weekday');vs=[y,m,d];vals=op[1:]
  bounds=[y>=1600,y<=2199,m>=1,m<=12,d>=1,d<=32]
  leap=z.Or(y%400==0,z.And(y%4==0,y%100!=0))
  cap=z.If(m==2,z.If(leap,29,28),z.If(z.Or(*[m==v for v in (4,6,9,11)]),30,31))
  target=d>cap
  if tag==11:
   vs.append(w);bounds.extend([w>=0,w<=6,d<=cap]);p=y-1
   offset=z.Sum([z.If(m==j,n,0)for j,n in enumerate([0,31,59,90,120,151,181,212,243,273,304,334],1)])
   target=w!=(365*p+p/4-p/100+p/400+offset+z.If(z.And(leap,m>2),1,0)+d-1)%7
 bindings={str(v):v==n for v,n in zip(vs,vals,strict=True)}
 return vs,bounds,bindings,target

def program(op):
 vs,b,B,q=formula(op)
 lines=['(set-logic QF_LIA)']+['(declare-const '+str(v)+' Int)'for v in vs]
 lines+=['(assert '+x.sexpr()+')'for x in b]
 # order: background, sometimes alert, sometimes no alert. Instance label is resolved to byte slice in card.
 lines+=['(assert (! '+x.sexpr()+' :named print_'+k+'))'for k,x in B.items()]
 lines+=['(check-sat)','(push 1)','(assert '+q.sexpr()+')','(check-sat)','(pop 1)','(assert (not '+q.sexpr()+'))','(check-sat)']
 return '\n'.join(lines)+'\n'

def other(s):
 tm=cvc5.TermManager();solver=cvc5.Solver(tm);solver.setOption('tlimit-per','1200');solver.setOption('incremental','true')
 p=cvc5.InputParser(solver);p.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6,s,'input');out=[]
 while True:
  cmd=p.nextCommand()
  if cmd.isNull():break
  r=cmd.invoke(solver,p.getSymbolManager()).strip()
  if r:out.append(r)
 return out

def test(op,expected):
 vs,b,B,q=formula(op);seen=[]
 def check(clauses,goal=None):
  s=z.SolverFor('QF_LIA');s.set(timeout=1200);s.add(*b)
  for k,x in clauses.items():s.assert_and_track(x,'print_'+k)
  if goal is not None:s.assert_and_track(goal,'test')
  r=str(s.check());assert r in ('sat','unsat'),'UNKNOWN'
  return dict(result=r,witness={str(v):s.model().eval(v,model_completion=True).as_long()for v in vs} if r=='sat' else {},core=[str(n)for n in s.unsat_core()]if r=='unsat'else [])
 goal=q if expected else z.Not(q);neg=z.Not(goal)
 base=check(B);positive=check(B,goal);negative=check(B,neg)
 assert base['result']==positive['result']=='sat' and negative['result']=='unsat','L021'
 assert 'test'in negative['core'] and len(negative['core'])>1,'L013'
 assert check({},goal)['result']==check({},neg)['result']=='sat','L002'
 # true fact implied by byte bindings must not change answers; proper subset may only weaken
 drops={k:check({n:x for n,x in B.items() if n!=k},neg) for k in B}
 need=['leftEnd','rightStart'] if op[0]==2 else ['weekday' if op[0]==11 else 'day']
 assert all(drops[k]['result']=='sat'for k in need),'L006'
 fact=z.Sum(vs)==sum(base['witness'].values());strong=dict(B,checksum=fact)
 assert [check(strong,g)['result']for g in (goal,neg)]==['sat','unsat'],'L012'
 c=other(program(op));assert c==(['sat','sat','unsat'] if expected else ['sat','unsat','sat']),'L020'
 assert positive['witness']==base['witness'],'L011'
 assert set(negative['core'])<={'test'}|{'print_'+k for k in B},'L013'
 return dict(background=base,example=positive,opposite=negative,drop=drops,second=c)
