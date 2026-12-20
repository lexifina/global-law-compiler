# proofimp-z3-20261217-1140
import gzip,subprocess,pyarrow as pa,pyarrow.parquet as pq
from itertools import combinations
from panel import *
if not __debug__:raise RuntimeError('optimized python')
pa.set_cpu_count(1);pa.set_io_thread_count(1)
root=P('../../..');reg=root/'register';rep=root/'repair'
sys.path.insert(0,str(rep));import route4 as R
job='proofimp-z3-20261217-1140'
assert sys.argv[1:] in (['stage'],['check'],['test'])
save=sys.argv[1]=='stage'
if save:
 assert not P('manifest.jsonl').exists() and (P('../../LOCKS')/P.cwd().name).read_text().strip()==job+' 2026-12-17T11:40:52Z'
Q=R.Q
record=lambda x:H(wire(x))
lines=lambda rows:b''.join(wire(r)+b'\n' for r in rows)
def index(stream,required=True):
 out={}
 for x in stream:
  i=x['id']
  if i in ids:
   assert i not in out;out[i]=x
 assert not required or set(out)==set(ids)
 return out

def sources():
 def tab(name):return index(pq.read_table(reg/(name+'.parquet'),filters=[('id','in',ids)],use_threads=False).to_pylist())
 def gz(name,required=True):return index(map(json.loads,gzip.open(rep/(name+'.gz'))),required)
 audit=tab('audit');tier=tab('tiers');u=gz('route4');y=gz('direct6',False)
 wave=index(json.load(open(rep/'wave5.json')))
 for i in ids:yield dict(id=i,row=audit[i],tier=tier[i],route=u[i],direct=y.get(i),basis=wave[i])

def formula(f,v,s):
 names=[f'p__{j}' for j in range(len(v))];pins=[f'(= {a} {b})' for a,b in zip(names,v)]
 if f=='next':goal=[f'(= p__0 {s})']+[f'(= (- {b} {a}) 1)' for a,b in zip(names,names[1:])]
 else:goal=['(distinct '+' '.join(names)+')']
 return '(and '+' '.join(pins+goal)+')'

def evaluate(f,v,s):
 # Reuse the existing strict statement evaluator, independently check with edges/pairs.
 N,D=failures([x-s for x in v]);b=not (N if f=='next' else D)
 t=formula(f,v,s);args=[v,s] if f=='next' else v
 assert R.fixed('w07:'+f,t)==(b,b,args)
 return b,t,args

def check_basis(d,w,args,status):
 assert (w['args'],w['query'])==(args,status)
 if 'refs' not in w:
  assert w['reason']=='not staged';return 'not staged'
 ref,=w['refs'];sp,=w['spans'];assert ref['sha']==d['sha']
 assert [p['value'] for p in sp]==d['held']
 for p,t in zip(sp,d['tokens'].split(),strict=True):
  assert p['sha']==H(t.encode()) and p['end']-p['start']==len(t.encode())
  assert ref['start']<=p['start']<p['end']<=ref['end']
 j=next(j for j in range(len(sp)-1) if sp[j]['value']==sp[j+1]['value'])
 assert [p['start'] for p in sp[j:j+2]]==d['offsets']
 assert d['equals_observed'] and w['controlled_slot']==d['position']-1 and w['scenario']==w['id'].split(':')[-1]
 return 'printed metadata' if w['scenario']=='held' else 'synthetic on printed basis'

def deletions(f,v,s,e,b):
 n=len(v);I=set(range(n));allpins=I|{n}
 def feasible(J):
  vals=[v[j] for j in J if j<n]
  return n not in J or (all(v[j]==s+j for j in J if j<n) if f=='next' else len(vals)==len(set(vals)))
 assert feasible(allpins)==b and feasible(I) and feasible({n})
 drops=[Q(feasible(allpins-{j})) for j in range(n+1)]
 assert e['drops']==drops and e['box']==e['goal']==e['erased']=='sat'
 core={int(x.removeprefix('row')) for x in e['core']}
 assert core<=allpins and (not core if b else n in core and not feasible(core))
 mins=all(feasible(core-{j}) for j in core) if core else None
 # Separately erase each *numerical literal*, not a whole expression: unrestricted Int.
 # An erased step may absorb any discrepancy; with one free pin and fixed steps
 # its only possible successful value is dictated by the origin.
 a,=e['double'];assert a['erased']==['sat','sat']
 N,D=failures([x-s for x in v]);lit=drops[:n]
 if f=='next':lit=lit+[Q(not (N-{f'N{j}'})) for j in range(n)]
 assert a['drop']==lit,(e['id'],f,a['drop'],lit)
 return dict(pin_and_goal=drops,literals=lit,core=sorted(core),core_minimal=mins,
             dispensable_pins=[j for j in range(n) if drops[j]==Q(b)],
             free_but_change=[j for j in range(n) if drops[j]!=Q(b)])
def review(src,q):
 i=src['id'];r=src['row'];t=src['tier'];u=src['route'];y=src['direct']
 assert q['evidence']==record([record([r,t]),u,y]),i
 assert q['version']=='v3' and not q['excellent'] and q['q']==0 and q['diagnostic']=='plain'
 _,f,k,label=i.split(':');d=controls[int(k)];e=json.loads(r['evidence']);v=d[label];s=d['clean'][0];n=len(v)
 assert e['reader']==d and e['id']==k+':'+label and e['label']==label and e['family']==r['family']==q['family']=='w07:'+f
 assert e['file']=='waves/w07/replay.py' and H((root/'..'/e['file']).read_bytes())==e['sha']
 assert all(type(x)is int for x in v) and d['clean']==list(range(s,s+n))
 assert [j+1 for j in range(n) if d['one_change'][j]!=d['clean'][j]]==[d['position']]
 assert d['equals_observed']==(d['one_change']==d['held'])
 b,st,args=evaluate(f,v,s);assert st==' '.join(r['statement'].split())
 assert u==dict(R.wave(r),prior_L017='L017' in r['codes'].split())
 assert q['query']==[Q(b)] and b==(label=='clean')
 try:R.fixed('w07:'+f,st.replace('p__0','p__90',1))
 except R.Reject:pass
 else:raise AssertionError('variable rename accepted')
 basis=check_basis(d,src['basis'],args,Q(b));detail=deletions(f,v,s,e,b)
 N,D=failures([x-s for x in v]);assert (not N)==(not D)==all(a!=z for a,z in zip(v,v[1:]))
 clean=d['clean'];bad=[s]*n
 for x,goal in [(clean,True),(bad,False),(d['one_change'],False),(d['held'],False)]:assert evaluate(f,x,s)[0]==goal
 flips=[]
 for j in range(n):
  w=v.copy();w[j]=v[(j+1)%n] if b else (s+j if f=='next' else max(v)+1)
  if evaluate(f,w,s)[0]!=b:flips.append(dict(j=j,to=w[j]))
 assert [a['j'] for a in flips]==(list(range(n)) if b else detail['free_but_change'])
 replay='The list matches the run from %d.'%s if f=='next' else 'All entries differ.'
 if not b:
  j=next(j for j,x in enumerate(v) if v.count(x)>1);h=v.index(v[j],j+1)
  replay=f'Entries {j+1} and {h+1} both read {v[j]}.'
  if f=='next':
   m=next(j for j,x in enumerate(v) if x!=s+j);replay+=f' Entry {m+1} is {v[m]}, not {s+m} as the run from {s} requires.'
 detail.update(id=i,values=v,anchor=s if f=='next' else None,query=Q(b),basis=basis,explanation=replay,
               opposite_witnesses=flips,erase_pass=clean,erase_fail=bad,swap_goal=Q(b),adjacent_only=Q(b),
               failed_guards=sorted(N if f=='next' else D),one_change_is_held=d['equals_observed'],
               isolates=sorted(hits([x-s for x in v])))
 man=dict(original_id=i,new_id=None,status='retired_plain',quality_version=q['version'],points=q['points'],
          gates={k:q[k] for k in ['failed','verified','strength','remaining']},original_codes=q['original'],
          Q_before=q['q'],Q_after=q['q'],excellent_before=q['excellent'],excellent_after=q['excellent'],
          evidence=q['evidence'],review='REVIEW.md',diagnostic='plain.jsonl#'+i,
          change='Retire; reuse repair/route4.py:fixed on the statement. No new scored ID.',
          why=('Pinned Int array: '+('compare with range' if f=='next' else 'compare set size')+
               '; predicate swap survives this triple. '+basis+'; membership, boundaries and governing rule not independently established.'))
 return detail,man

def main():
 scores=subprocess.check_output([sys.executable,'-B',root/'standard/lookup.py'],input=P('ids').read_bytes())
 assert scores==P('official.jsonl').read_bytes();qs=index(map(json.loads,scores.splitlines()))
 assert P.cwd().name.endswith(H(P('ids').read_bytes())[:12])
 src=list(sources());details,manifest=zip(*(review(row,qs[row['id']])for row in src))
 results,batch=panel();answers=P('panel.out').read_text().splitlines()
 assert answers==[r['expect'] for r in batch.db.values()]
 cache=[dict(key=h,status=a,users=r['users'])for (h,r),a in zip(batch.db.items(),answers,strict=True)]
 for z in results:
  for t in z['tests']:
   v=[a+z['n']+1 for a in t['values']]
   for f in ['next','distinct']:assert evaluate(f,v,z['n']+1)[0]==t[f+'_ok']
 for f in ['next','distinct']:
  G=[d for d in details if d['id'].split(':')[1]==f];neg=[d for d in G if d['query']=='unsat']
  print(f,len(G),'negative',len(neg),'nonminimal cores',sum(not d['core_minimal']for d in neg),'pins (redundant/total on negatives)',sum(len(d['dispensable_pins'])for d in neg),sum(len(d['values'])for d in neg),'single-edit flips',sum(len(d['opposite_witnesses']) for d in G))
 print('basis',dict(collections.Counter(d['basis'] for d in details)),'aliases',sum(d['equals_observed'] for d in controls.values()),'windows',len(controls))
 print('answers',dict(collections.Counter(answers)),'extra',sum(a['minimum']for a in results),'entries',len(manifest))
 if sys.argv[1]=='test':return
 payload=wire(dict(rows=[dict(x,quality=qs[x['id']],cc='UNK') for x in src]))+b'\n'
 if save:put('sources.json.gz',gzip.compress(payload,mtime=0),True)
 assert gzip.decompress(P('sources.json.gz').read_bytes())==payload
 put('cache.jsonl',lines(cache),save);put('plain.jsonl',lines(details),save)
 put('manifest.stage' if save else 'manifest.jsonl',lines(manifest),save)
if __name__=='__main__':main()
