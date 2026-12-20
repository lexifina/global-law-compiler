'''Independent model check from frozen full V3 artifacts. No sister code imported; fresh variables, no push/pop.''' 
import gzip,json,hashlib,collections,operator,z3
from pathlib import Path as P
J=lambda x:json.dumps(x,sort_keys=True,separators=(',',':'))
H=lambda x:hashlib.sha256(x).hexdigest();C=P('compose');R=P('proofs/register');cc=collections.Counter();obs=[];m={}
def rows(f):
 f=C/f;m[str(f)]=H(f.read_bytes());return map(json.loads,gzip.open(f))
X=rows('background.jsonl.gz');W=rows('ablate.jsonl.gz');assert list(m.values())==['331eb7a407ee0dcef088917f43537862828753a5785b83f5641db43ebfeb85f3','9d95daf893cc7a3e86456eb69e229e772e225265568ad1f70618efd846f747b4']
def key(v):
 assert len(v)==5;return tuple(v[k]for k in ('subject','measure','unit','when','frame'))
def compute(t):
 if type(t)==bool:return t
 if type(t)==str:
  a=atoms[t];v=a['var'];x=a['value'];p=key(v);used.add(p);l=vals[p]
  if type(x)==dict:
   if 'terms'in x:
    n=x['constant']
    for w,r in x['terms']:u=key(r);used.add(u);n=n+w*vals[u]
   else:u=key(x);used.add(u);n=vals[u]
  else:n=x
  return {'=':operator.eq,'>=':operator.ge,'>':operator.gt,'<=':operator.le,'<':operator.lt}[a['op']](l,n)
 op,*parts=t;r=list(map(compute,parts))
 if op=='iff':assert len(r)==2;return r[0]==r[1]
 if op=='not':assert len(r)==1;return z3.Not(r[0]) if fresh else not r[0]
 return ({'and':z3.And,'or':z3.Or}if fresh else {'and':all,'or':any})[op](r)
def test(fs,answer=None):
 global vals,used,fresh
 used=set();fresh=not answer or answer['result']=='unsat'
 if not fresh:
  assert answer['result']=='sat' and answer['replay'];vals={tuple(json.loads(k)):n for k,n in answer['values'].items()};assert len(vals)==len(answer['values'])
  assert all(type(n)==(bool if p[2]=='bool'else int)for p,n in vals.items());assert all(map(compute,fs)) and used==set(vals);return 'sat'
 vals={key(v):(z3.Bool if v['unit']=='bool'else z3.Int)('z'+str(i))for i,a in enumerate(atoms.values()) for v in [a["var"]]if v};s=z3.Solver();s.set(timeout=2300);s.add(*map(compute,fs));r=str(s.check());assert r in ('sat','unsat')and(not answer or r=='unsat');return r
def ids(f):
 if type(f)==str:return {f}
 if type(f)==bool:return set()
 return set.union(set(),*map(ids,f[1:]))
def clauses(f):return sorted({atoms[x]['source']['clause']for x in ids(f)if atoms[x]['kind']!='domain'})
for i,z in enumerate(x for f in sorted(C.glob('v3/*.proof.gz'))for x in rows(f.relative_to(C))):
 ext=next(X);assert ext['proof_sha256']==H(J(z).encode());atoms=ext['atoms']|z['atoms'];bg={int(k):v for k,v in (ext['rest']|z['component']).items()};assert sorted(bg)==list(range(len(bg)));b={'b'+str(k):v[1]for k,v in bg.items()};cc['orig:sat']+=test(list(b.values()),z['background'])=='sat'
 for j,r in enumerate(z['answers']):
  w=next(W);assert(i,j)==(w['i'],w['j']);q=r['question'];tp={'t'+str(k):f for k,(_,f)in enumerate(q['test'])};tf=['and',*tp.values()];tx={a:f for a,f in b.items() if int(a[1:])in r['background_indices']};allrows=b|tp;unit=tx|tp
  assert w['refs']=={k:clauses(f) for k,f in unit.items()}
  scenario=[k for k,f in unit.items() if any(atoms[a]['kind'].startswith(('scenario','hypothesis'))for a in ids(f))];assert set(scenario)<=set(w['scenarios'])
  tests={'slice':[],'positive':[tf],'negative':[['not',tf]]};tests.update({tag+str(k):[f] for field,tag in [('contrast','contrast'),('controls','live')]for k,(_,f)in enumerate(q[field])})
  for k,t in tests.items():cc['orig:'+test(list(tx.values())+t,r[k])]+=1
  for k,label in enumerate(q['remove']):cc['orig:'+test([v for a,v in tx.items()if bg[int(a[1:])][0]!=label]+[tf],r['without_definition'+str(k)])]+=1
  p=r['positive'];conf=p['result']=='unsat';assert p['result']==w['original'];alone=test([tf]);real=[f for a,f in allrows.items() if a not in w['scenarios']];noHyp=test(real)
  cc['testOnly:'+alone]+=1;cc['noscenario:'+noHyp]+=1;cc['hasScenario']+=bool(w['scenarios']);cc['signal']+=r['signal'];cc['signalScenario']+=bool(r['signal'] and w['scenarios']);cc['hasUnknownAtom']+=any(atoms[t]['kind']=='UNKNOWN'for f in unit.values()for t in ids(f))
  if conf:
   fs=[unit[k]for k in p['core_ids']];assert test(fs)=='unsat' and sorted(set().union(*map(clauses,fs)))==p['support'];cc['core']+=1
  for rec in w['rows']:
   D=set(rec['drop']);assert D<=unit.keys();fs=[f for k,f in allrows.items()if k not in D]
   if rec['flip']:fs.append(['not',['and',*[allrows[k]for k in D]]])
   out=test(fs,rec['z3']);assert out==rec['cvc5'];cc['ablate:'+out]+=1
  obs.append(dict(i=i,j=j,kind=q['kind'],unknown=r['verdict']=='UNKNOWN',signal=r['signal'],status=p['result'],alone=alone,noHyp=noHyp,scenarios=w['scenarios'],unresolved=len(r['unresolved'])))
assert next(X,None)==next(W,None)==None and i==104 and len(obs)==168
print(cc);print([x for x in obs if x['status']=='unsat']);(R/'full46.json').write_text(J(dict(hashes=m,summary=cc,rows=obs)))
