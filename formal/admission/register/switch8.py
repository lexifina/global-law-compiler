'''Independent PT projection attacks. No producer-imported helpers. Recheck an unresolved joint projection via arithmetic consequence certificates.'''
import json,hashlib,gzip,collections as C,time,sys,os,cvc5,z3,re
from pathlib import Path as P
ROOT=P('proofs/register').resolve();os.chdir('compose');H=lambda b:hashlib.sha256(b).hexdigest()
def frozen(f,h):
 b=P(f).read_bytes();assert H(b)==h;return b
log=[]
def dual(tag,f,want,clock=4000):
 z=z3.SolverFor('QF_LIA');z.set(timeout=clock);z.from_string(f);a=str(z.check());sv=cvc5.Solver(cvc5.TermManager());sv.setOption('tlimit-per',str(clock));u=cvc5.InputParser(sv);u.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6,f,'audit')
 while True:
  c=u.nextCommand()
  if c.isNull():break
  assert not c.invoke(sv,u.getSymbolManager()).startswith('(error')
 b=str(sv.checkSat());print(tag,a,b,want,flush=True);log.append([tag,H(f.encode()),a,b,want]);assert want in (a,b) and {a,b}<={want,'unknown'}
import itertools
cases=json.loads(frozen('switch.json','b40639ba2f9793462af9ef521766e61b4fa7fc644cf2374cae67b1cdb802eeb2'));marg=[]
for n,d in enumerate(cases):
 r=d['rows'];q=d['projection'];t=q['steps'];h=q['header'];f=q['assertions'];l=len(r);m=C.Counter()
 assert len(set(tuple(v[:-1]) for v in r))==l
 for v in r:
  for i,j in itertools.combinations(range(4),2):m[i,j,v[i],v[j]]+=v[-1]
 marg.append(m);assert t['positive']['result']==('unsat'if n else 'sat')
 for k,u in t.items():
  s=h+''.join('(assert '+f[x]+')\n'for x in u['terms']);assert H(s.encode())==u['sha256'];dual((n,k),s,u['result'],7000)
  if u['result']=='sat':
   for w in 'zc':
    model=u[w]['model'];assert len(model)==l*2
    a=z3.SolverFor('QF_LIA');a.from_string(s)
    for j,v in enumerate(model):a.add(z3.Int(('alternate_' if j>=l else 'principal_')+str(j%l))==v)
    assert a.check()==z3.sat
    if k!='positive':continue
    p=model[:l];A=model[l:];assert all(0<=x and 0<=y and x+y<=row[-1]for row,x,y in zip(r,p,A));assert sum(p)==72 and sum(A)<=7
    def count(i,v,x):return sum(y for row,y in zip(r,x)if row[i]==v)
    stock=[x[-1]for x in r];tot=[x+y for x,y in zip(p,A)]
    for i in [0,2]:
     cells={v:(count(i,v,p),count(i,v,stock)) for v in {x[i]for x in r}}
     print(w,cells)
     for a,b in cells.values():
      for c,d in cells.values():assert b*(c+1)>=a*d
    for v in {x[1]for x in r}-{None}:assert count(1,v,tot)>0
    assert count(0,'Açores',tot)==count(0,'Madeira',tot) and min(count(3,v,tot) for v in 'FM')*100>=40*sum(tot)
assert len(marg[0])==146 and marg[0]==marg[1];(ROOT/'switch8.json').write_text(json.dumps(log));print('done')
