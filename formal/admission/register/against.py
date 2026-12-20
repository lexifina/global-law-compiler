# Independent of compose code: read their trace, check slice, both polarities,
# second encoding, drop conjuncts, replace threshold constants, inspect source reach.
import z3 as z,json,gzip,collections,sys,re,hashlib,operator
from pathlib import Path as P
assert z.get_version_string()=='4.15.4'
C=collections.Counter();name=sys.argv[1];dest=P('proofs/register')/(name+'.gz');src=P(sys.argv[2]);J=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'));ops={'=':operator.eq,'>':operator.gt,'<':operator.lt,'>=':operator.ge,'<=':operator.le}
def key(v):return J([v[k]for k in ['subject','measure','unit','when','frame']])
def trial(d,a,idx):
 q=a['question'];clauses=d['clauses'];atoms=d['atoms'];V={};E={};seen=set();er=False
 def var(v):
  k=key(v)
  if k not in V:V[k]=(z.Bool if v['unit']=='bool'else z.Int)('s'+str(len(V)))
  return V[k]
 def term(e):
  if isinstance(e,bool):return z.BoolVal(e)
  if isinstance(e,list):return dict(iff=operator.eq,**{'and':z.And,'or':z.Or,'not':z.Not})[e[0]](*map(term,e[1:]))
  t=atoms[e];n=t['value'];s=t['source'];seen.add(e);assert s['end']-s['start']==len(s['words'].encode())
  if isinstance(n,dict):n=var(n) if 'terms' not in n else n['constant']+sum(w*var(v) for w,v in n['terms'])
  elif er and t['kind']!='domain' and type(n)==int:n=E.setdefault(e,z.Int('n'+e))
  return ops[t['op']](var(t['var']),n)
 bg=[d['component'][str(i)][:2]for i in a['background_indices']];test=q['test'];b=[term(e)for k,e in bg];t=[term(e)for k,e in test];qvars=set(V);s=z.SolverFor('QF_LIA');s.set(timeout=300)
 def check(fs):return str(s.check(*fs))
 pos=z.And(*t);neg=z.Not(pos);r=a['positive']['result'];n=a['negative']['result'];have=[check(f)for f in [b,b+t,b+[neg]]];assert have==['sat',r,n],have
 for k,fs in [('slice',b),('positive',b+t),('negative',b+[neg])]:
  if a[k]['result']=='sat':assert check(fs+[v==a[k]['values'][i]for i,v in V.items()if i in a[k]['values']])=='sat'
  else:
   core=set(a[k]['core']);assert k=='positive' and check([f for (label,_),f in zip(bg+test,b+t) if label in core])=='unsat'
 drops={l:check([*b,*t][:i]+[*b,*t][i+1:]) for i,(l,_)in enumerate(bg+test)}if r=='unsat'else{}
 ctrl=[check(b+[term(e)]) for k,e in q['controls']];er=True;repl=check([term(e)for k,e in bg+test]);openq=bool(a['unresolved']);assert not a['hit'] or not openq
 hidden=sum('other defining conditions' in k for k in V);direct=not a['variables'];num=sum(1 for i in seen if atoms[i]['kind']=='number');scope={k:clauses[k]for k in set(atoms[i]['source']['clause']for i in seen)}
 direction={'entailment':'unsat','split':'unsat','turnout':'unsat','forbidden':'unsat','cross':'unsat','impossible':'unsat','definition':'unsat','swallowed':'unsat','shadow':'unsat','gap':'sat','duties':'sat'}[q['kind']];assert q['target']==direction
 rec=dict(id=idx,file=str(src),act=d['meta']['sig'],q=q,slice=bg,atoms={i:{k:v for k,v in atoms[i].items() if k!='source'}|dict(source=[atoms[i]['source'][k]for k in ['clause','start','end']])for i in sorted(seen)},scope=scope,both=have,target=direction,signal=a['signal'],hit=a['hit'],why=a.get('reason'),erased=repl,edits=len(E),drop=drops,unbound=hidden,zero=direct,controls=ctrl,open=openq,comparisons=a['comparisons'],core=a['positive'].get('core',[]))
 C.update(dict(n=1,signal=a['signal'],open=openq,constant=direct,hit=a['hit'],erased_same=repl==r,unbound=hidden>0,literal=num>0,badctrl='unsat'in ctrl,high=a['comparisons']>=43));return rec
with gzip.open(dest.with_suffix('.new'),'wt')as out:
 for j,d in enumerate(map(json.loads,gzip.open(src))):
  assert d['background']['result']=='sat'
  for k,a in enumerate(d['answers']):
   q=a['question'];missing=set(re.findall(r'"(a\d+)"',J(q)))-set(d['atoms'])
   if missing:
    rec=dict(id=[j,k],file=str(src),act=d['meta']['sig'],q=q,missing=sorted(missing),both=['unknown'],unbound=len(missing),target=q['target'],open=True,zero=False)
    C['unreplayable']+=1
   else:rec=trial(d,a,[j,k])
   print(J(rec),file=out)
dest.with_suffix('.new').replace(dest);print(C)
