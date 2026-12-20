"""Offline admission diagnostics only: one pre-existing FSM §105(1) x §707(1)
ordered-time projection. Reject provenance drift. No admissions here.
"""
from testdates import twin,raw,asks,extract,Engine,cvc_check,AND,NOT,OR,digest,dump
from pathlib import Path
import z3, json,hashlib,re,itertools,datetime

def sha(b):return hashlib.sha256(b).hexdigest()

def direct():
 src=Path('review6/fm.json').read_bytes();eyes=Path('review6/fm.txt').read_bytes()
 assert sha(src)=='d33c53b9bdfeb2b0d2795a0f32b496eb1fd2c6d2c5158cc11bcf9d73efc7c66a'
 assert sha(eyes)=='f4c85a99dde732c2ec411777fb73342eb64f5e9a45dd2765296bd5b80d8b5fac'
 p=extract(raw); q=list(asks(p))[3];tags={}
 def save(k,s,b,start,end):
  text=b[start:end];assert s.words.encode()==b[s.start:s.end] and s.start<=start<end<=s.end
  u=eyes.index(b)+start;assert eyes.count(b)==1 and eyes[u:u+len(text)]==text
  tags[k]=dict(provision=s.clause,span=[start,end],at_reader=[u,u+len(text)],slice=text.decode(),clause_sha=sha(b),sha=sha(text))
 for k,r in zip(['clock','adjustment','advance'],q.rules):
  s=p.rules[r].source;b=p.text[s.clause].encode();save(k,s,b,s.start,s.end)
 for i,k,patt in [(q.test[0][1][2],'lag',rb'occur\s+(\d+)\s+days after receipt of notification'),(q.test[2][1][2],'notice',rb'Not less than (\d+) days prior to an election')]:
  a=p.atoms[i];s=a.source;b=p.text[s.clause].encode();m,=re.finditer(patt,s.words.encode());assert int(m[1])==(a.value if k=='lag' else -a.value.constant)
  for suffix,g in [('',0),('_number',1)]:save(k+suffix,s,b,s.start+m.start(g),s.start+m.end(g))
 return dict(src=sha(src),reader=sha(eyes),references=tags)

def oracle(lag,lead):
 # No production calendar code. For each weekday the best conceivable
 # qualifying task date is receipt itself: all later dates reduce the lead.
 for i in range(7):
  r=datetime.date(2024,12,30)+datetime.timedelta(days=i)
  d=r+datetime.timedelta(days=lag)
  if d.weekday()>=5:
   while d.weekday()!=1:d+=datetime.timedelta(days=1)
  yield (r.isoweekday(),(d-r).days,(d-r).days-lead)

def case(a,detail=False):
 p=extract(a); engine=Engine(p);q=list(asks(p))[3]
 assert q.kind=='special:presidency:707.1'
 n=p.atoms[q.test[0][1][2]].value;lead=-p.atoms[q.test[2][1][2]].value.constant
 table=list(oracle(n,lead)); feasible=any(t>=0 for _,_,t in table)
 expect='sat' if feasible else 'unsat'
 out=dict(clock=n,advance=lead,oracle=table,predicted=expect)
 z=engine.answer(q);assert z['verdict']=='UNKNOWN' and z['positive']['result']==expect
 bg=[p.bg[j][:2]for j in z['background_indices']];assert len(bg)==2
 def test(name,clauses,predicted):
  f=[e for _,e in clauses];c=cvc_check(p,f);z=engine.check((),clauses)
  assert z['result']==c==predicted
  z.pop('us');z.update(cvc=c,expected=predicted)
  if detail:out[name]=z
 test('held_projection',bg+q.test,expect)
 if not detail:return dict(out,observed=z['positive']['result'],cvc=expect)
 # Move stipulations (statuses, not temporal facts) to background;
 # exact signed integer domain for the three dates. No day zero assumption
 # in background. Retain exactly the four original temporal constraints.
 t=q.test
 scenario=bg+[(t[i][0]+' invoked',t[i][1][1])for i in [0,2]]
 temporal=[(l,e[2] if i in [0,2]else e)for i,(l,e)in enumerate(t)]
 test('bg',scenario,'sat');test('clock_set',scenario+temporal,expect)
 test('neg',scenario+[('at least one constraint fails',NOT(AND(*(e for _,e in temporal))))],'sat')
 test('breach',scenario+temporal[:2]+temporal[3:]+[('lead missed',NOT(temporal[2][1]))],'sat')
 for j in range(4):
  test('without_'+str(j),scenario+temporal[:j]+temporal[j+1:],'sat')
 for j,(l,e) in enumerate(temporal):test('alone_'+str(j),scenario+[(l,e)],'sat')
 # Reconstitute SMT with stable variable names, independent mod rule
 # not specialised to the clock (essential for meaningful deletions).
 axes={}
 for v,name in [('receipt weekday','w'),('actual election','d'),('day initially','n'),(' — ','t'),('notification received','route'),('applies','applies')]:
  x,=[x for x in p.vars(q.f) if v in x.measure];axes[name]=x
 out['axes']={k:v.key()for k,v in axes.items()}
 out['premises']=[l for l,_ in scenario+temporal]
 sy={k:(z3.Bool if x.unit=='bool' else z3.Int)(k) for k,x in axes.items()}
 def translate(e):return z3.substitute(engine.expr(e),*[(engine.z[v],sy[k])for k,v in axes.items()])
 w,N,d,t=[sy[k]for k in ['w','n','d','t']];dow=(w+N)%7
 fresh=[w>=1,w<=7,sy['route'],sy['applies'],N==n,d==N+z3.If(dow==6,3,z3.If(dow==0,2,0)),t+lead<=d,t>=0]
 base=[translate(e) for _,e in scenario+temporal]
 a1,a2=[z3.And(*lst)for lst in [fresh,base]]
 s=z3.SolverFor('QF_LIA');s.set(timeout=400);s.add(a1!=a2);assert str(s.check())=='unsat'
 out.update(compiled=[e.sexpr()for e in base],general=[e.sexpr()for e in fresh])
 # The specialised weekend map may not describe interventions on N.
 # Delete against the *general* calendar too, keep concrete models.
 out['generic_deletions']=[]
 for j in range(4,8):
  s=z3.SolverFor('QF_LIA');s.add(*[y if i!=j else z3.Not(y)for i,y in enumerate(fresh)])
  assert str(s.check())=='sat';m=s.model();out['generic_deletions'].append({k:str(m.eval(v)) for k,v in sy.items()})
 return out

def main():
 r=direct();r['results']=case(raw,True)
 # Pre-registered here for the next re-run: threshold max +3, attained Friday
 # at current lag. Clean advance=53. Plant advance=54. No new family.
 def edit(x,y):return twin({1:[x,20,50,20],19:[y,30]})
 r['clean']=case(edit(50,53),True);r['fault']=case(edit(50,54),True)
 r['tests']=[case(edit(x,y))for x,y in itertools.chain(((n,60)for n in range(45,69) if n!=50),((50,n)for n in range(40,66) if n!=60))]
 assert len(r['tests'])==48
 print(dump(r))
if __name__=='__main__':main()
