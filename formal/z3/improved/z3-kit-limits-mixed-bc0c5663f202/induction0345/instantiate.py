"""proofimp-z3-20261217-0345 | Concrete consumers and twin controls."""
from pathlib import Path as P
import sys,json,gzip,collections as C,csv,io
assert __debug__
sys.path.insert(0,str(P('../../tools').resolve()))
import union_limits1 as U,paired_union1 as B
read=lambda name:list(map(json.loads,P('../'+name+'.jsonl').read_bytes().splitlines()))
records=json.load(gzip.open('../sources.json.gz'))['rows']
cache=json.load(open('cache.json'));proofs={r['label']:r['answer'] for r in cache['answers'].values()}
assert len(proofs)==25 and list(proofs.values()).count('unsat')==15
# SAT stress cases drop-sort and bridge-one-hole admit malformed cells in the relaxed theory.
# Reproduce both failures on valid cells without treating malformed intervals as legal inputs.
for inputs,incorrect,x in [(((2,2),(0,0)),((2,2),),0),(((0,0),(2,2)),((0,2),),1)]:
 (a,b),(c,d)=inputs
 assert a<=b and c<=d
 assert ((a>c and b>=c-1) or (a<=c and b==c-2))
 assert incorrect==((a,max(b,d)),)
 assert U.at(x,U.merge(inputs))==U.at(x,inputs)!=U.at(x,incorrect)
# Ordered-domain controls for the other four computational changes.
assert U.difference(0,1,[(0,0)],[])==((0,0),) and not 0>0
assert not U.difference(0,3,[(0,0)],[(0,0),(2,2)]) and U.difference(0,3,[(0,0)],[(2,2)])==((0,0),)
assert not U.compute(0,1,'a_only',(),((0,0),)) and U.compute(0,1,'either',(),((0,0),))==((0,0),)
assert B.sweep(['t',0,0,['a_only',[[0,0]],[]],['a_only',[],[]],[]])==0 and (int(0<=0)-int(0<=0))==0
# Linked induction prefix checks. Expand finite sets as a separate oracle.
def points(cells):return {x for a,b in cells for x in range(a,b+1)}
counts=C.Counter()
def prefixes(l,h,A,D):
 box=set(range(l,h+1))
 for side in [A,D]:
  orig=set();prev=tuple()
  for a,b in sorted(side):
   assert a<=b;orig.update(range(a,b+1));prev=U.merge((*prev,(a,b)))
   assert points(prev)==orig and all(t+1<u for (_,t),(u,_) in zip(prev,prev[1:]))
   counts['merge_prefix']+=1
  assert prev==U.merge(side)
 target=points(A)&box
 cells=U.difference(l,h,A,[]);assert points(cells)==target;counts['clip_base']+=1
 for u,v in U.merge(D):
  cells=tuple(part for a,b in cells for part in U.run(l,h,a,b,u,v)[0]);target-=set(range(u,v+1))
  assert points(cells)==target;counts['subtract_prefix']+=1
 assert cells==U.difference(l,h,A,D)
 return target
b=io.StringIO();w=csv.writer(b,delimiter='\t',lineterminator='\n')
w.writerow('id cc unit mode merge_prefix clip_base subtract_prefix original_size twin_size first_delta gate_points_status controls_status induction_status disposition'.split())
ids=set()
for rec,plain,off,m in zip(records,read('plain'),read('official'),read('manifest'),strict=True):
 uid=rec['id'];assert uid==plain['id']==off['id']==m['original_id'] and uid not in ids;ids.add(uid)
 assert (m['points'],m['gates'])==(off['points'],{k:off[k] for k in ('verified','failed')}) and m['status']=='retired'
 question=rec['question'];assert all(rec[k]==question[k] for k in ['domain','rules','twin'])
 l,h=question['domain'];assert l<=h
 old=counts.copy();sets=[];rules=[]
 for kind,rule in [('result',question['rules']),('twin',question['twin']['rules'])]:
  mode,A,D=U.pack(rule);target=prefixes(l,h,A,D)
  if mode=='either':target|=prefixes(l,h,D,A)
  ans=U.compute(l,h,mode,A,D)
  assert list(map(list,ans))==plain[kind] and points(ans)==target
  assert (not target and not ans) or ans[0][0]==min(target)
  sets.append(target);rules.append(B.rules(rule))
 assert bool(sets[0])!=bool(sets[1]);delta=min(sets[0]^sets[1])
 assert B.sweep([uid,l,h,*rules,[]])==delta
 probe=plain['controls'];point=probe['removed']
 assert probe['observed']==probe['predicted']==[[],[[point,point]],[]]
 d=counts-old
 w.writerow([uid,m['cc'],m['unit'],rules[0][0],d['merge_prefix'],d['clip_base'],d['subtract_prefix'],*map(len,sets),delta,'complete','complete','complete','retired'])
assert len(ids)==271
p=P('instances.tsv')
if sys.argv[1]=='stage':
 with p.open('xb') as f:f.write(b.getvalue().encode())
assert p.read_bytes()==b.getvalue().encode()
print('Projections',len(ids),'base/twin pairs and six valid-domain controls;',dict(counts))
