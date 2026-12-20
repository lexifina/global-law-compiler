"""Cycle 2. Run in new sibling under same parent."""
import sys,runpy,json,collections,gzip,hashlib
from pathlib import Path as P
sys.path.insert(0,'../../tools')
from fiber_limits1 import theory,alternatives,add,difference,wire,H
from limits1 import run
assert __debug__ and sys.argv[1:] in (['check'],['build'],['input'])
job='proofimp-z3-20261217-1940'
validate=runpy.run_path('../../../../../kit/formal/schema.py')['validate']
def put(path,raw):
 if sys.argv[1]=='check':assert P(path).read_bytes()==raw,path
 else:
  with open(path,'xb') as f:f.write(raw)
def lines(path):return list(map(json.loads,P('../'+path+'.jsonl').read_bytes().splitlines()))
rows=json.load(gzip.open('../sources.json.gz'))['rows'];masks=json.load(gzip.open('../necessity.json.gz'))
manifest=P('../manifest.jsonl').read_bytes();assert H(manifest)=='6cb9f88239c22c6593ebbd5c81fe750c092b2893a42f80c4423a3d8419190a6c'
db=theory()
if sys.argv[1]=='input':put('inverse.smt2',db.data.encode());sys.exit(0)
assert P('inverse.smt2').read_bytes()==db.data.encode() and P('inverse.out').read_bytes()==db.answers()
put('cache.json',wire(dict(normalized=db.db,stream=H(db.data.encode()),output=H(db.answers()),
 compiler=H(P('../../tools/fiber_limits1.py').read_bytes()),solver='1bfaf5bbe81fd0b7800500ee08eef426aaabe18f8b9c4c4c32adffcd72f86cd5',users=len(rows)))+b'\n')

def dump(x):return json.loads(wire(x))
def directed(l,h,z):
 a,b=z;r=dump(dict(mode='either',a=a,b=b));validate('limits',r)
 return (difference(l,h,a,b),difference(l,h,b,a))
def cards(z,k,j):
 clean=(z[j],z[j]);return (z,clean) if k==0 else (clean,z)
def witness(l,h,a,b):
 # 16 endpoint lock masks reinterpreted with singleton identities preserved.
 # Each surviving literal now anchors the whole corresponding side. No equality between sides assumed.
 base=[[a,a],[b,b]];others=[];bs=bool(a!=b)
 for side in range(2):
  u,v=[a,b];y=([b,a][side] if bs else (l if l!=a else h));
  if side==0:u=y
  else:v=y
  assert any(run(l,h,u,u,v,v))!=bs
  others.append([u,u,v,v])
 return others

def inverse(i,s,p,q,r,m):
 assert i==m['original_id']==s['id']==p['id']==q['id']==r['id']
 assert q==s['quality'] and m['points']==q['points'] and m['gates']=={k:q[k] for k in ('verified','failed')}
 assert q['version']=='v3' and q['q']==m['before_q']==m['after_q']==0 and not m['excellent_before'] and not m['excellent_after']
 assert m['status']=='retired' and m['new_id'] is None and {'L014','L017'}<=set(m['remaining']) and m['remaining']==q['remaining']
 assert p['key']==m['plain_key'] and m['review_sha']==H(wire(r)+b'\n') and len(r['defects'])==19
 assert s['cc']==m['cc']=='za' and q['family']=='kit:limits' and s['unit']==m['unit']
 l,h,a,aa,b,bb=p['args'];assert [l,h]==s['domain'] and a==aa and b==bb and l<a<h and l<b<h
 ns=[s['rules'],s['twin']['rules']];z=tuple(tuple(tuple(map(tuple,t[u])) for u in 'ab') for t in ns)
 for t in ns:validate('limits',t);assert t['mode']=='either'
 for pair in z:
  for side in pair:assert len(side)==1 and l<=side[0][0]==side[0][1]<=h
 j,=[d for d in range(2) if z[0][d]==z[1][d]];k=int(a==b)
 assert z[0]==(((a,a),),((b,b),)) and z[1-k][0]==z[1-k][1]
 x,y=[u[0][0] for u in z[k]]
 opts,need,free=alternatives(l,h,x,y)
 assert z==cards(opts[0],k,j)
 tables=[directed(l,h,u) for u in z];assert dump(tables)==[p['result'],p['historical_twin']]
 for pair in opts:
  assert all(len(side)==1 for side in pair)
  assert [directed(l,h,u) for u in cards(pair,k,j)]==tables
 # Challenge every omitted negative membership probe with a schema-valid addition.
 for e in free:
  candidate=add(opts[0],e);assert candidate!=opts[0]
  assert directed(l,h,candidate)==tables[k]
  assert not any(directed(l,h,cards(candidate,k,j)[1-k]))
 # One synthetic clean, common alteration, single-side alteration & original/twin exchange.
 e=free[0];both=add(opts[0],e);one=(both[0],opts[0][1]);changed=cards(one,k,j)
 assert [directed(l,h,u) for u in changed]!=tables
 for tag,test in [('clean',z),('common',cards(both,k,j)),('one',changed),('exchange',z[::-1])]:
  key=H(wire([i,tag]));assert key not in deck
  deck[key]=[key,l,h,z,test];labels[key]=[i,tag,tag!='clean',tag in ('one','exchange')]
 # Compare mask interpretations with the actual prior witnesses.
 past=masks[p['key']];moves=witness(l,h,a,b);minimal=[5,6,9,10];changed=[];outside=[]
 for mask in range(16):
  forced=bool(mask&3 and mask&12);d=past['tests'][str(mask)]
  legacy=[*d['outcomes'].values()]+([d['changed_table']] if d['changed_table'] is not None else [])
  outside.extend([mask,t] for t in legacy if t[0]!=t[1] or t[2]!=t[3])
  if forced!=(len(d['outcomes'])==1):changed.append(mask)
  if not forced:
   move=moves[int(bool(mask&3))];assert all(move[t]==p['args'][2+t] for t in range(4) if mask&(1<<t))
 cnt.update(dict(ids=1,original_hits=1-k,interval_ambiguous=int(bool(need)),interval_negative_probes=len(need),
   sets_negative_probes=len(free),mask_sign_diff=len(changed),mask_table_diff=8,untied_uses=len(outside),
   one_untied_drops=sum(mask in [7,11,13,14] for mask,_ in outside)))
 cnt['unit:'+s['unit']]+=1;cnt['shared:'+('AB'[j])]+=1
 replay=(f'The unequal answer shows A alone at {x} and B alone at {y}. The other shows no difference. '
         f'With {"AB"[j]} shared, adding {e} everywhere changes no answer. Checking the shared input is absent at {e} exposes it. ')
 if need:replay+=f'Even connected clips can share all integers from {min(x,y)+1} to {max(x,y)-1}; check absence at {need[0]}.'
 else:replay+='The two ticks are adjacent, so connected clips alone leave no hidden common tick.'
 return dict(id=i,split_index=k,shared_index=j,private=[x,y],interval_options=opts,negative_probe=list(need),
   set_free_bits=len(free),omission_example=both,replay=replay,untied_uses=outside,sign_changed_masks=changed,
   tied_minimal_hit_and_table= minimal,change_only_A_or_B=moves)

cnt=collections.Counter();deck={};labels={};notes=[];out=[]
for data in zip(P('../ids').read_text().splitlines(),rows,lines('plain'),lines('official'),lines('reviews'),lines('manifest'),strict=True):
 note=inverse(*data);notes.append(note)
 out.append(dict(data[-1],prior_manifest=H(manifest),cycle=2,reviewer=job,angles=data[-2]['angles'],
   cycle2_review=H(wire(note)),change='Reaffirm plain limits1. Added paired inversion and tied literal tests; no new rule or credit.'))
assert cnt['ids']==391
cnt.update(states=alternatives.cache_info().currsize,solver_checks=len(db.db),panel=len(deck))
put('deck.gz',gzip.compress(b''.join(wire(deck[t])+b'\n' for t in sorted(deck)),mtime=0))
put('key.json',wire(labels)+b'\n');put('evidence.jsonl',b''.join(wire(note)+b'\n' for note in notes))
put('counts.json',wire(cnt)+b'\n');put('manifest.jsonl',b''.join(wire(m)+b'\n' for m in out));print(cnt)
