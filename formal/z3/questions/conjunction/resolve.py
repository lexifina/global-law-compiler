"""Resolve only the frozen common-performance fixture. Every test conditional."""
from freeze import *
import z3, resource,itertools,collections
pin=['978af65afc87d438814480165d28dcaacec784553722bda2f72c471c17ef91bd','be0707cdbed76c9a9c9589239c14a45a3d009fa1f1852979f67edc81f0738650','d6d341a7d2dd78088ab94aaaddf52c0f93b7c237b74341875d97d8e72916b391']
def verify():
 assert __debug__
 t=time.process_time();s=P('before.pin').read_bytes();assert sha(s)=='457ab1a22eb31fc00a46dc1e8868cd06e74877e963e2625c15d1a7563affd65b'
 for line in s.decode().splitlines():
  h,k=line.split();assert h==sha(P(k).read_bytes())
 for k,v in pack().items():assert v==P(k).read_bytes()
 obj=json.loads(P('locks').read_bytes());texts={u['id']:u['text'] for u in read()};roster=set(texts)
 keep={p[k]['id']for p in obj['pairs'] for k in ('left','right')}
 def labels(n):
  b=P(f'r{n}').read_bytes();assert sha(b)==pin[n-37];rows=json.loads(b);table={u['id']:u for u in rows}
  assert len(table)==len(rows) and set(table)==(keep if n==39 else roster)
  for u in rows:
   for w in ([u['words']] if n==39 else u['quotes']):assert w and w in texts[u['id']]
  return table
 a,b,c=map(labels,[37,38,39]);fields=lambda u: tuple(u.get(k) for k in ('code','time','prompt','audience'))
 freq=collections.Counter();correct=set()
 for row in obj['drafts']:
  k=row['id'];fa,fb=fields(a[k]),fields(b[k]);lab=fa[0] if fa==fb else 'split';status='no parse'
  if row['code']=='Y':
   for i,j,s in row['anchors']:assert texts[k][i:j]==s
   if fa==fb==fields(row):correct.add(k);status='match'
   else:status='blocked'
  freq[lab,status]+=1
 passing=correct.intersection(k for k in c if c[k]['ok'] is True)
 print(freq,'translations',len(correct),'approved',sorted(passing),'lock CPU',time.process_time()-t)
 return [p for p in obj['pairs'] if {p[k]['id'] for k in ('left','right')}<=passing]

def fixed(cap,fast,reverse,d,i):
 end=min(cap,d) if fast else cap
 return i<=end if reverse else end<=i

def oracle(cap,fast,reverse,le,ge):
 # Existence of a concrete failing hour, not negation as failure.
 d,i,x=z3.Ints('domestic international delay');s=z3.SolverFor('QF_LIA');s.set(timeout=1000)
 s.add(d>=0,i>=0,x>=0)
 if le:s.add(d<=i)
 if ge:s.add(d>=i)
 a=x<=i;b=z3.And(x<=cap,x<=d if fast else True)
 left,right=(a,b) if reverse else (b,a)
 s.add(left,z3.Not(right));res=s.check()
 if res==z3.unsat:return False,None
 if res==z3.unknown:return None,s.reason_unknown()
 m=s.model();D,I,X=[m.eval(t).as_long() for t in (d,i,x)];assert min(D,I,X)>=0 and (not le or D<=I) and (not ge or D>=I)
 dom=X<=cap and (not fast or X<=D);intl=X<=I
 assert (intl and not dom if reverse else dom and not intl) and not fixed(cap,fast,reverse,D,I)
 return True,dict(dom=D,intl=I,delay=X)

def lean(x):return str(x).lower()
def run(q):
 cap,fast,reverse,le,ge=q
 result=reverse or (cap>0 and not(fast and le));start=time.process_time();value,w=oracle(*q);cpu=time.process_time()-start
 if value is None or value!=result:return dict(answer='unknown',why=w,cpu=cpu)
 assert fixed(cap,fast,reverse,cap,cap)
 return dict(answer='varies' if value else 'always',fails=w,holds=dict(dom=cap,intl=cap),common_hour=0,cpu=cpu)

def emit(q,out):
 obj='⟨'+','.join(map(lean,q))+'⟩';value=out['answer']=='varies'
 yield 'example : Standards.check '+obj+' = '+lean(value)+' := by decide'
 for k,e in [('holds',True),('fails',False)]:
  if w:=out[k]:yield 'example : Standards.compareAt ⟨'+obj+', '+str(w['dom'])+', '+str(w['intl'])+'⟩ = '+lean(e)+' := by decide'
if __name__=='__main__':
 if not __debug__:raise RuntimeError('checks disabled')
 t=time.process_time();approved=verify();deploy=['import Reasons'];logs=[];summary=collections.Counter()
 for p in approved:
  a,b=p['left'],p['right'];assert a['time']=='qualitative' and a['prompt'] and type(b['time'])==int
  assert b['audience']=='C' and a['audience']=='A'
  for r,l,g in itertools.product([False,True],repeat=3):
   q=(b['time'],b['prompt'],r,l,g);row=run(q);ans=row['answer'];summary[(r,l,g,ans)]+=1
   if ans!='unknown':deploy.extend(emit(q,row))
   logs.append(dict(id=b['id'],case=q,**row))
 print('order reverse/le/ge',summary,'kernel tests',len(deploy)-1,'Z3 cpu',sum(o['cpu']for o in logs))
 print('main CPU',time.process_time()-t,'KiB peak',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
 for k,s in [('samples',json.dumps(logs,sort_keys=True)),('Play.lean','\n'.join(deploy)+'\n')]:
  if P(k).exists():
   if k=='samples':
    assert [(x['id'],x['answer'])for x in json.loads(P(k).read_bytes())]==[(x['id'],x['answer'])for x in logs]
   else:assert P(k).read_text()==s
  else:P(k).open('x').write(s)
 t=time.process_time();fails=miss=0
 for q in itertools.product([0,1,2,24,48,10**35],*[([False,True])]*4):
  out=run(q);assert out['answer']!='unknown';cap,fast,r,l,g=q
  # sensitive controls: erase the supplementary speed standard; swap direction
  if fast:fails+=run((cap,False,r,l,g))['answer']!=out['answer']
  miss+=run((cap,fast,not r,l,g))['answer']!=out['answer']
  if cap<3:
   bad=any(not (not (x<=i) or (x<=cap and (not fast or x<=d)) if r else not (x<=cap and (not fast or x<=d)) or x<=i)
      for d,i,x in itertools.product(range(5),repeat=3) if (not l or d<=i) and (not g or d>=i))
   assert bad==(out['answer']=='varies')
 print('96 base cases verified incl 48 vs cube 5^3. controlled changes: erase',fails,'of 48; reverse',miss,'of 96; CPU',time.process_time()-t)
