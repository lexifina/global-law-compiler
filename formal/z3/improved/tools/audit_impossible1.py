"""Internal diagnostics only; invoke stage or check from group directory."""
from impossible1 import H,Z3,meet,replay,verify
from pathlib import Path as P
import collections as C,sys,json,gzip,subprocess as sp,itertools as I
from functools import lru_cache
assert __debug__ and sys.argv[1:] in (['stage'],['check']);stage=sys.argv[1]=='stage'
actor=P('reviewer').read_text().strip();base=P('../../..');batch=json.loads(P('batch.json').read_bytes());ids=batch['ids']
assert len(ids)==len(set(ids))==batch['items']
assert batch['group']==P.cwd().name and batch['group'].endswith(H(('\n'.join(ids)+'\n').encode())[:12])
if stage:assert (P('../../LOCKS')/(batch['group']+'.lock')).read_text().split()[0]==actor
codes=json.loads(P('codes.json').read_bytes());assert sorted(codes)==[f'L{i:03}' for i in range(1,20)]
def enc(z):return json.dumps(z,sort_keys=True,separators=(',',':'))
def data(z):return (enc(z)+'\n').encode()
def save(name,b):
 p=P(name)
 if p.exists():assert p.read_bytes()==b,name
 else:
  assert stage,name
  with p.open('xb') as f:f.write(b)
def write(name,rows):save(name,b''.join(map(data,rows)))
streams=[]
for k in (0,1):
 smt,preds,names=verify(k);assert smt==P(f'{k}.smt2').read_bytes();out=P(f'{k}.out').read_bytes()
 streams.append(dict(smt_sha256=H(smt),out_sha256=H(out),z3=Z3,predictions=preds,replay=replay(k,out)))
assert dict(streams[0]['predictions'])==dict(streams[1]['predictions']);save('cache.json',data(streams))
# independent enumeration of the plain implementation over all boxes and ordered pairs on a small signed grid
pairs=list(I.combinations_with_replacement(range(-2,3),2));grid=0
for dom,A,B in I.product(pairs,repeat=3):
 pts=lambda p:set(range(p[0],p[1]+1))
 m=meet(*dom,*A,*B);assert (pts(m) if m else set())==pts(dom)&pts(A)&pts(B);grid+=1
for bad in [(True,2,1,1,1,1),(2,1,1,1,1,1),(0,1,1,0,1,1),(0,1,1,1,1,0)]:
 try:meet(*bad)
 except ValueError:continue
 raise AssertionError(bad)

def load():
 import pyarrow as pa,pyarrow.parquet as pq
 pa.set_cpu_count(1);pa.set_io_thread_count(1)
 lookup=sp.check_output([sys.executable,'-B',base/'standard/lookup.py'],input=('\n'.join(ids)+'\n').encode());save('official.jsonl',lookup)
 pins={k:H((base/k).read_bytes()) for k in ['STANDARD.md','standard/lookup.py','standard/q3.py','register/lift.py','../kit/formal/solver.py','improved/z3/tools/limits1.py','improved/z3/tools/impossible1.py']}
 def read(k):
  b=(base/(k+'.parquet')).read_bytes();pins[k]=H(b);assert pins[k]==batch['files'][k] if k in batch['files'] else True
  r=pq.read_table(pa.BufferReader(b),filters=[('id','in',ids)],use_threads=False).to_pylist();assert len(r)==len(ids)
  return {x['id']:x for x in r}
 rows=[];a=read('register/audit');t=read('register/tiers')
 def route(name):
  path=base/'repair'/(name+'.gz');b=path.read_bytes();pins[name]=H(b);wanted=set(ids)
  return {r['id']:r for r in map(json.loads,gzip.decompress(b).splitlines()) if r['id'] in wanted}
 ra,rb=route('route4'),route('direct6')
 for i,q in zip(ids,map(json.loads,lookup.splitlines()),strict=True):
  row=a[i];ev=json.loads(row['evidence']);rec=ev['record'];u=rec['question'];b=ev['attack'];v=ev['provenance'];y=ev['lift']
  assert q['id']==i=='kit:'+rec['receipt'] and all(z['receipt']==rec['receipt'] for z in [b,v,y]);assert row['family']==q['family']=='kit:impossible'
  assert q['kind']=='z3' and q['version']=='v3' and not q['excellent'] and q['q']==0 and q['diagnostic']=='plain'
  raw=H(enc([row,t[i]]).encode());assert ra[i]['statement_sha']==H(row['statement'].encode()) and ra[i]['reported']==b['global_hit']
  assert H(enc([raw,ra[i],rb.get(i)]).encode())==q['evidence'] and q['remaining']==['L014'] and all(not p for p in q['points'].values())
  assert u['template']=='impossible' and json.loads(row['statement'])==[u['domain'],u['rules']]
  def ref(z):return {k:z.get(k) for k in ['cc','act_id','prov_id','lang','sha','start','end']} if z else None
  rows.append(dict(id=i,doc=ref(u['doc']),second=ref(u['second']),unit=u['unit'],domain=u['domain'],rules=u['rules'],claim=u['hit'],twin=u['twin'],worked=[[x['x'],x['hit']] for x in u['decided']],quality=q,provenance=v,lift=y,attack={k:b[k] for k in 'both box opposite erased erased_opposite drops global_hit twin'.split()}))
 save('sources.json.gz',gzip.compress(data(dict(rows=rows,pins=pins)),mtime=0));return rows
rows=load();cnt=C.Counter();units=C.Counter();countries=C.Counter();prov=C.Counter();kinds=C.Counter()
# endpoint mask order box.lo,box.hi,A.lo,A.hi,B.lo,B.hi; bit set = release.
# In each row require lo<=hi, even when one equality is removed. To realize the largest possible
# feasible set put free lows/highs at global min/max of the six literals. Outside that span the
# clipped support can extend further only when ALL corresponding bounds are free.
slots='box_from box_to row0_from row0_to row1_from row1_to'.split()
@lru_cache(None)
def masks(z):
 m=meet(*z);out=[];minimal=[]
 for mask in range(64):
  v=tuple((min(z) if j%2==0 else max(z)) if mask>>j&1 else x for j,x in enumerate(z));s=meet(*v)
  if s:assert all(v[j]<=s[0]<=v[j+1] for j in (0,2,4))
  else:
   assert not m
   if all(mask>>j&1 or meet(*(v[:j]+((min(z) if j%2==0 else max(z)),)+v[j+1:])) for j in range(6)):
    minimal.append([slots[j] for j in range(6) if not mask>>j&1])
  out.append(s)
 return out,minimal

def flatten(d,r):
 assert list(r)==['rows'] and len(r['rows'])==2
 l,h=d;(a,b),(c,e)=r['rows'];assert l<=a<=b<=h and l<=c<=e<=h
 return l,h,a,b,c,e

def sat(x):return 'sat' if x else 'unsat'
def yes(x,z):return all(z[j]<=x<=z[j+1] for j in [0,2,4])
def witness_delta(z,w):
 for x in sorted(set(z+w)):
  if yes(x,z)!=yes(x,w):return x
 assert meet(*z)==meet(*w)
def blindspot(z,anchors):
 # A one-endpoint typo preserving box, well-formed rows, global eligibility and all anchor labels.
 for j in range(2,6):
  for dx in [-1,1]:
   x=z[j]+dx;v=z[:j]+(x,)+z[j+1:]
   if not (v[0]<=v[2]<=v[3]<=v[1] and v[0]<=v[4]<=v[5]<=v[1]):continue
   if bool(meet(*v))!=bool(meet(*z)) or any(yes(y,v)!=yes(y,z) for y in anchors):continue
   y=witness_delta(z,v)
   if y is not None:return dict(slot=slots[j],value=x,witness=y,before=yes(y,z),after=yes(y,v))

def probe(r,z,t):
 l,h,a,b,c,d=z;m=meet(*z);n=meet(*t);u=r['twin']['x'];v=r['provenance'];y=r['lift'];old=r['attack']
 assert l<=u<=h and yes(u,z)!=yes(u,t) and bool(m)!=bool(n) and old['twin']
 assert (not m)==old['global_hit'] and (not n)==v['global_twin'] and not v['global_same']
 assert sat(m)==old['both']==y['fixed']==y['second'] and r['quality']['query']==[sat(m)]
 assert y['point_xor']=='unsat' and y['box']==old['box']=='sat' and y['erased']==y['erased_axis']==['sat','sat']
 assert old['erased']==old['erased_opposite']==old['opposite']=='sat'
 if m:assert yes(y['w'],z)
 assert all(l<=x<=h and (not yes(x,z))==hit for x,hit in r['worked'])
 assert meet(l,h,c,d,a,b)==m
 pos,neg=(z,t) if m else (t,z);s,e=meet(*pos);assert s<=u<=e and yes(s,pos) and not yes(s,neg)
 miss=next(x for x in (l,h) if not yes(x,z));assert l<h
 # Erase all endpoints for both polarities; point l succeeds with two copies of box,
 # fails and indeed becomes globally impossible with disjoint singleton rows.
 assert yes(l,(l,h,l,h,l,h)) and not meet(l,h,l,l,h,h)
 if m:cnt['eligible']+=1;cnt['wrong_sign_false_alarm']+=1
 else:cnt['empty']+=1
 cnt['twin_exchange']+=1;cnt['closed_singleton' if s==e else 'multi']+=1
 assert not (e<s) # strict comparison drops a singleton, retains wider intersections
 if s<e:assert yes(e,pos) and yes(s,pos)
 f,cores=masks(z);g,cores2=masks(t);assert f[0]==m and g[0]==n
 assert {slots[j]:sat(f[1<<j]) for j in range(2,6)}==y['drop']
 assert {f'rule_rows_{i}':sat(f[12<<(2*i)]) for i in (0,1)}==old['drops']
 assert all(f[b] and g[b] for b in (12,48))
 core=(cores2 if m else cores);assert len(core)==1 and len(core[0])==2
 surplus=[]
 if not m:
  assert set(core[0])<=set(y['core'])<=set(slots[2:]);surplus=sorted(set(y['core'])-set(core[0]))
  cnt['nonminimal_held_core']+=int(bool(surplus))
  for k in surplus:assert y['drop'][k]=='unsat' and not f[1<<slots.index(k)]
 # Relaxing an equality never turns SAT to UNSAT. Distinguish new points from changes of global answer.
 changes=[slots[j] for j in range(2,6) if f[1<<j]!=m and bool(f[1<<j])==bool(m)]
 cnt['hidden_single_releases']+=len(changes)
 attack=blindspot(z,[x for x,b in r['worked']]+[u]);cnt['hidden_typos']+=int(attack is not None)
 failpositive=(max(l,a,c)>min(h,b,d));assert failpositive==(m is None)
 words=f'The box admits {l}. '+(f'{m[0]} meets both rows, yet {miss} fails at least one; finding a failure cannot certify emptiness.' if m else f'The largest lower bound {max(a,c)} exceeds the smallest upper bound {min(b,d)}; no integer works.')
 # The global bad mutant uses OR instead of AND; one row alone works even for the disjoint case.
 assert not meet(*neg) and neg[0]<=neg[2]<=neg[3]<=neg[1] and not yes(neg[2],neg)
 return dict(background=l,intersection=m,twin=n,signal=not m,swap_witness=u,outside_witness=miss,
  empty_side='twin' if m else 'original',empty_core=core[0],held_surplus=surplus,union_fault_at=neg[2],clean_witness=s,
  strict_overlap_lost_all=s==e,strict_upper_loses=e,hidden_releases=changes,typo=attack,replay=words)

def key(z):return H(data(z))
plain=[];manifest=[];scope=['original_id\tcc\tunit\tstatus\tresult\tquery\tprogram_key'];aliases=C.defaultdict(list)
for r in rows:
 z=flatten(r['domain'],r['rules']);t=flatten(r['domain'],r['twin']['rules']);aliases[key(z)].append(r['id']);r['zt']=z,t
for r in rows:
 z,t=r['zt'];p=probe(r,z,t);i=r['id'];cc=r['doc']['cc'];v=r['provenance'];q=r['quality'];sig=key(z)
 peer=next((x for x in aliases[sig] if x!=i),None);units[r['unit']]+=1;countries[cc]+=1;prov[v['src']+'/'+v['second']]+=1;kinds[r['claim']]+=1
 plain.append(dict(id=i,program_key=sig,twin_key=key(t),**p))
 scope.append('\t'.join([i,cc,r['unit'],'complete','retired_plain',sat(p['intersection']),sig]))
 manifest.append(dict(original_id=i,new_id=None,status='retired_plain',reviewer=actor,closest_numeric_peer=peer,source=q['evidence'],
  quality_version=q['version'],Q_before=q['q'],Q_after=q['q'],excellent_before=False,excellent_after=False,gates=dict(failed=q['failed'],verified=q['verified'],remaining=q['remaining'],strength=q['strength']),points=q['points'],
  score_basis='official original unchanged; no replacement submitted',diagnostic=H(data(plain[-1])),angles='REVIEW.md',
  change='Replace solver use by impossible1.meet and test emptiness, not existence of a failing point.',
  why='Closed interval intersection is exact in plain code. Same supplied reading; no independent alignment of bounds and scope. '+v['src']+'/'+v['second']))
write('plain.jsonl',plain);save('scope.tsv',('\n'.join(scope)+'\n').encode())
programs={key(z):dict(z=z,spans=masks(z)[0],minimal_conflicts=masks(z)[1]) for r in rows for z in r['zt']}
save('masks.json.gz',gzip.compress(data(programs),mtime=0))
counts=dict(items=len(rows),units=units,countries=countries,provenance=prov,kinds=kinds,counts=cnt,original_keys=len(aliases),keys_with_twins=len(programs),grid=grid,with_peer=sum(len(v) for v in aliases.values() if len(v)>1))
save('counts.json',data(counts));print(enc(counts))
write('manifest.stage' if stage else 'manifest.jsonl',manifest)
