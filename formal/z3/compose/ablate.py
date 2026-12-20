"""Leave-one-row and leave-one-clause experiments on frozen V3.
Contrast tests ablate encoded assertions, not source text. Diagnostic only.
"""
from offline import *

def sources(p,f):
 return sorted({p.atoms[a].source.clause for a in leaves(f) if p.atoms[a].kind!='domain'})

def runone(i,j,p,e,r):
 q=Ask(**r['question']);bs=r['background_indices']
 m={f'b{t}':p.bg[t][:2] for t in bs};m.update({f't{t}':x for t,x in enumerate(q.test)})
 keys=list(m);refs={k:sources(p,f) for k,(l,f) in m.items()};units=[k for k in keys if refs[k]]
 assert all(k.startswith('b') or k in units or m[k][1] is True for k in m)
 ss=sorted(set(sum(list(refs.values()),[])))
 scenarios=[k for k,(l,f) in m.items() if l.startswith('SCENARIO ONLY') or any(p.atoms[a].kind.startswith(('scenario','hypothesis')) for a in leaves(f))]
 original=r['positive']['result'];conflict=original=='unsat';rows=[]
 def call(tag,drop,flip=False):
  # Entire act background, not slice. Identify deletions by ID not label.
  bg=tuple(t for t in e.all if f'b{t}'not in drop)
  ts=[x for t,x in enumerate(q.test) if f't{t}'not in drop]
  if flip:ts.append(('NOT ('+'; '.join(m[k][0]for k in drop)+')',NOT(AND(*(m[k][1]for k in drop)))))
  a=e.check(bg,ts);s=a['result'];assert s in ['sat','unsat']
  c=cvc_check(p,[p.bg[t][1]for t in bg]+[f for l,f in ts]);assert c==s
  rows.append(dict(tag=tag,drop=drop,flip=flip,z3=a,cvc5=c))
  return s
 assert call('original',[])==original
 assert call('noTests',[k for k in units if k.startswith('t')])=='sat'
 def trial(tag,group):return call(tag,group,not conflict)=='sat'
 each={k:trial('row:'+k,[k])for k in units}
 joint={s:trial('clause:'+s,[k for k in units if s in refs[k]])for s in ss}
 hypothetical=trial('scenario',scenarios)if scenarios else None
 minimal=[]
 if conflict:
  # Exhaust all inclusion-minimal conflicts over non-domain rows.
  # Hold the original typing bounds and detached components fixed.
  assert len(units)<=9
  for n in range(1,len(units)+1):
   for subset in itertools.combinations(units,n):
    if any(set(t).issubset(subset) for t in minimal):continue
    if call('subset',[k for k in units if k not in subset])=='unsat':minimal.append(subset)
  assert minimal and {k for k,v in each.items() if v}==set.intersection(*(set(t)for t in minimal))
 family=q.kind.split(':')[0]
 return dict(i=i,j=j,kind=q.kind,family=family,signal=r['signal'],original=original,rows=rows,refs=refs,scenarios=scenarios,scenario=hypothetical,each=each,joint=joint,minimal=minimal)

def recount(Z):
 agg=Counter();cells=Counter();calls=Counter();sigs=Counter();bykind=Counter()
 for z in Z:
  a=z['each'];b=z['joint'];n=sum(a.values());h=sum(b.values());tg=z['family'];k=z['kind']
  trials=z['rows'];agg.update(questions=1,clauses=len(b),independent=h,necessary=n,units=len(a),joint2=h>=2,allrows=n==len(a),allclauses=h==len(b),multiSource=any(len(v)>1 for v in z['refs'].values()))
  bykind[tg,h>=2]+=1;calls.update(t['cvc5']for t in trials)
  if z['signal']:
   sigs.update(questions=1,clauses=len(b),units=len(a),independent=h,necessary=n,joint2=h>=2,allrows=n==len(a),allclauses=h==len(b))
   print(z['i'],k,str(n)+'/'+str(len(a)),str(h)+'/'+str(len(b)), 'multi',sum(len(v)>1 for v in z['refs'].values()),'scen',z['scenario'],'redundant',[k for k,v in a.items()if not v],'MUS',z['minimal'])
 print(agg,sigs,calls);print(bykind)
 assert agg['questions']==168 and sigs['questions']==16

def checks():
 for i,z,d in records():
  p=hydrate(d);e=Engine(p)
  for j,r in enumerate(d['questions']):yield runone(i,j,p,e,r)
if __name__=='__main__':
 if sys.argv[1:]==['--run']:
  with gzip.open('ablate.jsonl.gz','xt',compresslevel=6)as f:
   for z in checks():f.write(dump(z)+'\n')
 with gzip.open('ablate.jsonl.gz','rt')as f:recount(map(json.loads,f))
