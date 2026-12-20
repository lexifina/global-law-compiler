# Independent rebuild of global question. Free values AND categorical choices. Keep row counts, question mode and integer universe; external axis released separately.
from pathlib import Path as P
import collections,gzip,json,time,sys,hashlib
import z3 as z,cvc5
from formal.solver import compile_rules
assert z.get_version_string()=='4.15.4' and cvc5.__version__=='1.5.0'
base=P('proofs/register');x=z.Int('axis');A,O,N=z.And,z.Or,z.Not

def lift(q):
 facts={};struct=[];t=q['template'];r=q['rules'];l,h=q['domain'];domain=A(x>=l,x<=h);labels=[]
 def slot(k,n):
  if type(n)==str:
   if n not in labels:labels.append(n)
   n=labels.index(n)
  v=z.Bool('v_'+k) if type(n)==bool else z.Int('v_'+k);facts[k]=v==n;return v
 def cell(k,p):
  a,b=[slot(k+s,n) for s,n in zip(['_from','_to'],p)];struct.append(a<=b);return A(a<=x,x<=b)
 def union(k,ps):return O(*[cell(k+str(j),p)for j,p in enumerate(ps)])
 if t=='bands' or t=='impossible':
  vals=[z.If(cell('row'+str(i),p),1,0)for i,p in enumerate(r['rows'])];g=z.Sum(vals)!=1 if t=='bands' else z.Sum(vals)==len(vals)
 if t in ['limits','countries']:
  a,b=[union(s,r[s])for s in 'ab'];g={'either':a!=b,'a_only':A(a,N(b)),'both':A(a,b),'neither':N(O(a,b))}[r['mode']]
 if t=='clocks':
  def clock(k):
   c=r[k];s,e,n=[slot(k+i,c[i]) for i in ['start','excluded_hours','amount']];d=slot(k+'days',c['period']=='day');inc=slot(k+'first',c['include_first']);struct.extend([n>=0,e>=0]);end=z.If(d,24*(s/24+n+z.If(inc,0,1))-1,s+n);return A(s<=x,x<=end+e)
  g=clock('a')!=clock('b')
 if t=='power':
  def actors(k):return [(slot(k+str(j),u['actor']),cell(k+str(j),u['when']))for j,u in enumerate(r[k])]
  acts=actors('acts');grants=actors('grants');g=O(*[A(w,N(O(*[A(b==a,rw)for b,rw in grants]))) for a,w in acts])
 if t=='outcomes':
  cand=[(cell('case'+str(j),u['when']),slot('effect'+str(j),u['answer']),slot('rank'+str(j),u['rank'][0]) if u['rank'] else z.IntVal(0)) for j,u in enumerate(r['rows'])];assert len(r['order'])<=1
  g=O(*[A(w,v,i!=j,h==k,*[z.Implies(d,h>=m)for d,_,m in cand]) for w,i,h in cand for v,j,k in cand])
 if t=='circle':
  short=[]
  for j,u in enumerate(r['steps']):
   y,n=[union(k+str(j)+'_',u[k])for k in ('yes','no')];flip=slot('flip'+str(j),u['otherwise']=='invert');short.append((y,n,flip))
  def ok(a):
   b=z.BoolVal(a)
   for y,n,f in short:b=O(y,A(N(n),f!=b))
   return b==a
  g=ok(True)==ok(False)
 if t=='chain':
  ids=['live','dead','unknown',*r['nodes']];cur=z.IntVal(-1);edges={}
  def ref(k,name):
   v=slot(k,ids.index(name));struct.extend([v>=0,v<len(ids)]);return v
  for j,u in enumerate(r['entries']):cur=z.If(cell('entry'+str(j),u['when']),ref('to'+str(j),u['to']),cur)
  # require one entry at this point in the erased and original shape
  struct.append(cur>=0)
  for j,(k,v)in enumerate(r['nodes'].items(),3):edges[j]=ref('edge'+str(j),v)
  for _ in edges:
   nxt=cur
   for j,v in edges.items():nxt=z.If(cur==j,v,nxt)
   cur=nxt
  g=O(cur==1,cur>=3)
 return domain,struct,facts,g

def second(g,d):
 s=z.Solver();s.add(d,z.substitute(g,(z.Or(),z.BoolVal(False)),(z.And(),z.BoolVal(True))));prog='(set-logic ALL)\n'+s.sexpr().replace('(or)','false').replace('(and)','true')+'\n(check-sat)';tm=cvc5.TermManager();solver=cvc5.Solver(tm);solver.setOption('tlimit-per','1500');p=cvc5.InputParser(solver);p.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6,prog,'held');out=[]
 while True:
  try:c=p.nextCommand()
  except:print(prog[:660]);raise
  if c.isNull():break
  r=c.invoke(solver,p.getSymbolManager()).strip()
  if r:out.append(r)
 return out[-1]

def test(q):
 t=q['template'];d,st,f,g=lift(q);p=compile_rules(t,q['rules'],x)['eligible' if t=='impossible'else 'hit'];s=z.Solver();s.set(timeout=1200);s.add(*st);s.add(*[z.Implies(z.Bool(k),v)for k,v in f.items()]);flags=[z.Bool(k)for k in f];ans={}
 def ask(*u):return str(s.check(*u))
 # Track contested rule separately from the fixed fact rows.
 ans['box']=ask(*flags,d);ans['query_only']=ask(g);ans['erased']=[ask(d,m) for m in (g,N(g))];ans['erased_axis']=[ask(m) for m in (g,N(g))];ans['point_xor']=ask(d,*flags,g!=p);ans['fixed']=ask(d,g,*flags);ans['w']=s.model().eval(x,model_completion=True).as_long() if ans['fixed']=='sat'else None
 ans['core']=[str(k)for k in s.unsat_core()if str(k)in f] if ans['fixed']=='unsat' else []
 ans['drop']={k:ask(d,g,*(z.Bool(j)for j in f if j!=k))for k in f};ans['facts']={k:str(v)for k,v in f.items()};ans['second']=second(g,A(d,*st,*f.values())) if t=='chain' else second(p,d)
 # Actual value reimposed by an independent but implied conjunction must not reverse a result
 ans['plus']=ask(d,g,*flags,A(*f.values()));ans['ok']=ans['box']=='sat'and ans['point_xor']=='unsat'and ans['fixed']==ans['second']==ans['plus']and ans['fixed'] in ('sat','unsat');return ans
if __name__=='__main__':
 cache={};stats=collections.Counter();start=time.process_time()
 with gzip.open(base/'lift.gz','wt')as out:
  for i,((ps,r),a)in enumerate(zip(map(json.loads,gzip.open(base/'records.gz')),map(json.loads,gzip.open(base/'boxes.gz')),strict=True)):
   q=r['question'];k=json.dumps([q['template'],q['domain'],q['rules']],sort_keys=True);fresh=k not in cache
   if fresh:cache[k]=test(q)
   h=cache[k];ok=h['ok']and a['both']==h['fixed'];stats[ok,h['fixed'],*h['erased']]+=1;print(json.dumps(dict(receipt=r['receipt'],fresh=fresh,passed=ok,**h)),file=out)
   if not i%1500: print(i,len(cache),stats,round(time.process_time()-start,3),flush=True)
 print(len(cache),stats,time.process_time()-start)
