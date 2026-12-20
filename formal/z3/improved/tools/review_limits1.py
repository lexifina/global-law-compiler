"""Run from a new limits group. See REVIEW.md."""
import json, gzip, sys, os, collections as C, itertools as I, subprocess as sp
from functools import lru_cache
from limits1 import H,run,verify,parse,Path as P
assert __debug__
def enc(x):return json.dumps(x,sort_keys=True,separators=(',',':'))
def payload(x):return (enc(x)+'\n').encode()
def save(p,b):
 p=P(p)
 if p.exists():assert p.read_bytes()==b,p
 else:
  assert sys.argv[1]=='stage',p
  with p.open('xb') as f:f.write(b)
base=P('../../..'); ids=P('ids').read_text().splitlines(); g=P.cwd().name
assert g.endswith(H(P('ids').read_bytes())[:12]) and ids==sorted(set(ids)) and ids
assert len(sys.argv)==2 and sys.argv[1] in ('stage','check')
solver='1bfaf5bbe81fd0b7800500ee08eef426aaabe18f8b9c4c4c32adffcd72f86cd5'
cache=[]
for k in range(2):
 smt,tests,names=verify(k); out=P(f'{k}.out').read_bytes()
 assert P(f'{k}.smt2').read_bytes()==smt
 cache.append(dict(encoding=H(P('../tools/limits1.py').read_bytes()),z3_4_15_4=solver,stream=H(smt),receipt=H(out),predictions=tests,answers=parse(out,k)))
assert {x[0]:x[1] for x in cache[0]['predictions']}==dict(cache[1]['predictions'])
save('solver-cache.json',payload(cache))

def read():
 import pyarrow as pa,pyarrow.parquet as pq
 pa.set_cpu_count(1);pa.set_io_thread_count(1)
 pins={p:H((base/p).read_bytes()) for p in ['STANDARD.md','standard/lookup.py','register/lift.py','../kit/formal/solver.py']}
 def table(p):
  b=(base/p).read_bytes()
  if p.startswith('register'):pins[p]=H(b)
  rows=pq.read_table(pa.BufferReader(b),filters=[('id','in',ids)],use_threads=False).to_pylist();assert len(rows)==len(ids)
  return {r['id']:r for r in rows}
 reg=table('register/audit.parquet'); qual=table('quality.parquet');out=[]
 assert pins['register/audit.parquet']=='366c25f91bb490fd7a4708a920ddcd52c443080a935e29ba0527bfa805e1b541'
 lookup=sp.check_output([sys.executable,'-B',base/'standard/lookup.py'],input=P('ids').read_bytes()); save('official.jsonl',lookup)
 assert [json.loads(s) for s in lookup.splitlines()]==[qual[i] for i in ids]
 for i in ids:
  row=reg[i];q=qual[i];ev=json.loads(row['evidence']); rec=ev['record']; ask=rec['question']; old=ev['attack'];lift=ev['lift'];pr=ev['provenance']
  assert i=='kit:'+rec['receipt'] and all(z['receipt']==rec['receipt'] for z in [old,lift,pr]);assert row['family']==q['family']=='kit:limits'
  assert q['kind']=='z3' and q['version']=='v3' and q['q']==0 and not q['excellent'] and q['diagnostic']=='plain'
  assert sorted(row['codes'].split())==q['original'] and q['remaining']==['L014','L017']
  assert ask['template']=='limits' and ask['doc']['cc']=='za'; assert json.loads(row['statement'])==[ask['domain'],ask['rules']]
  out.append(dict(id=i,record_hash=H(enc(row).encode()),quality=q,cc='za',unit=ask['unit'],domain=ask['domain'],rules=ask['rules'],claim_type=ask['hit'],
    twin=ask['twin'],worked=[[x['x'],x['hit']] for x in ask['decided']],provenance=pr,lift=lift,
    attack={k:old[k] for k in 'both goal box global_hit replay opposite example erased erased_opposite drops twin'.split()}))
 save('sources.json.gz',gzip.compress(payload(dict(pins=pins,rows=out)),mtime=0));return out
rows=read()

def unpack(r):
 assert sorted(r)==['a','b','mode'] and r['mode']=='either'
 a,b=r['a'],r['b'];assert len(a)==len(b)==1 and len(a[0])==len(b[0])==2
 assert a[0][0]==a[0][1] and b[0][0]==b[0][1]
 return (*a[0],*b[0])
def hit(z):return any(z)
def points(z):return {x for seq in z for a,b in seq for x in range(a,b+1)}
@lru_cache(None)
def directed(*z):return run(*z)
# Check the actual slot-release space, not just the old SAT label. Bit order low to high.
slots=['a0_from','a0_to','b0_from','b0_to']
@lru_cache(None)
def analyse(l,h,a,b,c,d):
 z=(a,b,c,d); base=directed(l,h,*z); value=hit(base); choices=sorted({l,h,a,c});alltests={}
 for mask in range(16):
  got={}; diff=None
  for r in I.product(*[[x] if mask>>j&1 else choices for j,x in enumerate(z)]):
   if r[0]>r[1] or r[2]>r[3]:continue
   state=directed(l,h,*r)
   got.setdefault(str(int(hit(state))),r)
   if diff==None and base!=state:diff=r
  assert str(int(value)) in got and (diff==None)==(mask==15)
  assert ('1' in got)==(mask!=15 or value)
  # Equal clips require a common start and end respecting all retained interior endpoints.
  lo={z[j] for j in (0,2) if mask>>j&1};hi={z[j] for j in (1,3) if mask>>j&1}
  assert ('0' in got)==(len(lo)<=1 and len(hi)<=1 and max(lo or [l])<=min(hi or [h]))
  alltests[mask]=dict(outcomes=got,changed_table=diff)
 def stable(m):return len(alltests[m]['outcomes'])==1
 minimal=[m for m in range(16) if stable(m) and all(not stable(m^(1<<j)) for j in range(4) if m>>j&1)]
 assert minimal
 return dict(tests=alltests,minimal_hit_masks=minimal,minimal_table_masks=[15])

def controls(l,h,a,b,c,d):
 # Synthetic controls predicted from distinct coordinates, not from any historical twin.
 clean=(a,a,a,a);fault=(a,a,l,l);other=(a,a,h,h)
 assert l<a<h
 expected=[set(),{a,l},{a,h}]; result=[directed(l,h,*r) for r in (clean,fault,other)]
 assert [points(z) for z in result]==expected
 assert result[1]==(((a,a),),((l,l),)) and result[2]==(((a,a),),((h,h),))
 return dict(clean=clean,planted=fault,hidden=other,predictions=[sorted(s) for s in expected],observed=result,
  prose=f'Both sides mark {a}: no difference. Move B to {l}: only A marks {a}, only B marks {l}. Moving B instead to {h} changes the points but not the yes/no answer.')

def test(row):
 l,h=row['domain'];z=unpack(row['rules']);a,b,c,d=z;assert l<a<h and l<c<h
 twin=row['twin'];t=unpack(twin['rules']); x=twin['x'];assert l<=x<=h
 r=directed(l,h,*z);v=hit(r);w=directed(l,h,*t);y=hit(w)
 assert (a!=c)==v!=y and ((x in points(w))!=(x in points(r)))
 assert all(l<=u<=h and (u in points(r))==f for u,f in row['worked'])
 assert all(directed(l,h,*p[2:],*p[:2])==res[::-1] for p,res in [(z,r),(t,w)])
 # Explicit direction and opposite-polarity witnesses, including after value and domain erasures.
 assert l not in points(r) and directed(l,h,a,a,l,l) and l in points(directed(l,h,a,a,l,l))
 assert not hit(directed(l,h,a,a,a,a))
 assert r==directed(l-1,h+1,*z)==directed(min(a,c),max(a,c),*z)
 assert directed(l,l,*z)==((),())
 hist=row['attack'];lift=row['lift'];prov=row['provenance']; label='sat' if v else 'unsat'
 assert prov['global_twin']==y and prov['global_same']==False and hist['twin'] and hist['replay']
 assert hist['both']==hist['goal']==lift['fixed']==lift['second']==lift['plus']==label and row['quality']['query']==[label]
 assert hist['global_hit']==v and hist['opposite']==hist['box']==lift['box']=='sat' and lift['point_xor']=='unsat'
 assert lift['erased']==lift['erased_axis']==[hist['erased'],hist['erased_opposite']]==['sat','sat']
 assert lift['drop']==dict.fromkeys(slots,'sat') and hist['drops']==dict.fromkeys(['rule_a_0','rule_b_0'],'sat')
 assert sorted(lift['core'])==([] if v else slots)
 for m in (hist['example'],lift['w']):assert (m in points(r)) if v else (m is None)
 key=H(payload((l,h,*z))); sensitivity=analyse(l,h,*z); control=controls(l,h,*z)
 assert all('1' in sensitivity['tests'][m]['outcomes'] for m in [3,12,7,11,13,14])
 prose=(f'A marks {a}, B marks {c}. Both are inside [{l},{h}]. '+('Each is accepted by its own side alone.' if v else 'Every integer is marked by both or neither.'))
 return dict(id=row['id'],key=key,args=[l,h,*z],background=[l,h,*z,l],opposite=l,result=r,hit=v,plain=prose,
   historical_twin=w,twin_at=x,twin_flip=v!=y,synthetic=control,erased_at_l={'hit':[a,a,l,l],'miss':[a,a,a,a]},
   axis_released='All marked points already inside; expanding to Z leaves the point sets unchanged.',minimal_hit_masks=sensitivity['minimal_hit_masks'])
records=[test(row) for row in rows]; info=directed.cache_info()._asdict(); bykey={};bucket=C.defaultdict(list)
for r in records:
 bykey[r['key']]=analyse(*r['args']);bucket[r['key']].append(r['id'])
assert len(bykey)==len(set(tuple(r['args']) for r in records))
# No dropping controls on input errors
for z in [(1,0,0,0,0,0),(0,0,1,0,0,0),(0,1,1,1,2,1),(0,1,1,1,0,True)]:
 try:run(*z)
 except ValueError:continue
 raise AssertionError
save('necessity.json.gz',gzip.compress(payload(bykey),mtime=0))
save('plain.jsonl',b''.join(map(payload,records)))
print('checked',len(records),'distinct',len(bucket),'cached',info)

# Distinct-arguments peers, and a structural representative by relative order.
reps={};audit=[];manifest=[];stats=C.Counter()
for row,r in zip(rows,records):
 i=row['id'];assert i==r['id']; q=row['quality']; key=r['key']; peers=bucket[key]; l,h,a,b,c,d=r['args'];v=r['hit']
 peer=next((p for p in peers if p!=i),None)
 if peer:stats['with_exact_peer']+=1
 if i!=peers[0]:stats['repeat']+=1
 reps.setdefault(v,i)
 prov=row['provenance'];read=[prov['src'],prov.get('second')]
 codes=[
 'Narrow marking question only. No alignment, applicability or legal disagreement established.',
 'No inherent polarity: erasure controls in plain. Values still determine result.',
 'Two evaluations test code only; not independent legal interpretations.',
 'Computed from input pair, not decided labels. Upstream selection not cleared.',
 'Joint integer assignment in plain.background; no legal feasibility claim.',
 'No literal goal assumed; fixed marks carry the whole comparison.',
 'Interval definition exercised including both directions, not any legal definition.',
 'Supplied marks and axis; no independently derived constants.',
 'Same singleton form; exact peer '+(peer or 'none in group')+'.',
 'No established downstream proof use; this is a calculation.',
 'Supplied twin flips at x and globally. Hidden synthetic move shows global insensitivity.',
 'Joint background possible, historical L012 verified.',
 ('SAT; no inconsistent core.' if v else 'Goal plus all four endpoint locks minimal for UNSAT on fixed domain.'),
 'Blocked: no admitted independent reading pair.',
 'Do not use supplied axes, marks or pairing as legal facts.',
 'All endpoints needed for directed table. Minimal masks preserving hit: '+str(r['minimal_hit_masks'])+'. Axis surplus for existential hit here.',
 'Blocked: singleton comparison in supplied domain.',
 'Historical tags '+enc(read)+'; no renewed byte verification. See original codes.',
 'After erasure, equal marks give no difference; moving B to lower bound gives one. Both probes feasible also over Z.' ]
 audit.append(dict(id=i,reviewer='proofimp-z3-20261217-0135',evidence=key,scope='historical calculation, no legal admission',
   defects={f'L{k:03}':y for k,y in enumerate(codes,1)},exact_peer=peer,form_representative=reps[v],
   angles=dict(faithfulness='block',reuse='block',generality='block',robustness='changes needed',scope='block'),detail='REVIEW.md'))
 stats['hits']+=v;stats['marked_points']+=len(points(r['result']));stats['domain_points']+=h-l+1
 stats['twin_flips']+=r['twin_flip'];stats['L018_original']+='L018' in q['original'];stats['unit:'+row['unit']]+=1
 for m in [7,11,13,14,3,12]:
  what='single' if m>3 and m!=12 else 'side'
  entry=bykey[key]['tests'][m];stats[what+'_probes']+=1;stats[what+'_hit_sensitive']+=len(entry['outcomes'])>1
  stats[what+'_table_sensitive']+=entry['changed_table']!=None
 manifest.append(dict(original_id=i,new_id=None,group=g,cc='za',unit=row['unit'],original_codes=q['original'],remaining=q['remaining'],
   before_q=q['q'],after_q=q['q'],excellent_before=q['excellent'],excellent_after=False,scoring='v3 official incumbent unchanged; no eligible replacement',
   gates={'failed':q['failed'],'verified':q['verified']},points=q['points'],status='retired',change='plain directed integer differences via limits1',
   why='L017: comparison of supplied singletons; L014: no independently admitted readings',plain_key=key,record_hash=row['record_hash'],
   score_sha=H(payload(q)),review_sha=H(payload(audit[-1])),plain_sha=H(payload(r))))
save('reviews.jsonl',b''.join(map(payload,audit)))
save('counts.json',payload(dict(items=len(ids),stats=dict(stats),distinct=len(bucket),program=info)))
save('manifest.stage' if sys.argv[1]=='stage' else 'manifest.jsonl',b''.join(map(payload,manifest)))
print(dict(stats))
