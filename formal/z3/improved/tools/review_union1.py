"""v3 kit:limits union review. Run in group."""
from pathlib import Path
from hashlib import sha256
from union_limits1 import *
assert __debug__
# Reuse pinned read-only projection and cache intake. Replace the ZA singleton scope.
p=Path('../tools/review_limits1.py');assert sha256(p.read_bytes()).hexdigest()=='075cb0a59735e10e2b2518599c82695c6bcacdcf5db4ff69de97cb219de76594'
s=p.read_text().split('def unpack')[0]
for old,new in [('ids==sorted(set(ids))','len(ids)==len(set(ids))'),("q['remaining']==['L014','L017']","q['remaining']==['L014']"),("ask['doc']['cc']=='za'","ask['doc']['cc']"),("quality=q,cc='za'","quality=q,cc=ask['doc']['cc'],question=ask")]:
 assert s.count(old)==1;s=s.replace(old,new)
exec(compile(s,str(p)+'[union]','exec'))
actor=P('reviewer').read_text().strip();assert actor.startswith('proofimp-z3-')
n=C.Counter();bykey={};seen={};plain=[];reviews=[];manifest=[];keys=[]

def controls(l,h,mode,A,B,result,twin):
 # Both modes: use the supplied globally negative case for clean; puncture at first A point.
 _,X,Y=twin if result else (mode,A,B); assert not compute(l,h,mode,X,Y)
 x=merge(X)[0][0];assert l<=x<=h and at(x,Y)
 bad=tuple((s,e)for u,v in Y for s,e in [(u,min(v,x-1)),(max(x+1,u),v)] if s<=e)
 stable=tuple(reversed(Y))+Y[:1];expected=[(),((x,x),),()]
 got=[compute(l,h,mode,X,z)for z in [Y,bad,stable]];assert got==expected
 return dict(clean=[X,Y],removed=x,wrong_B=bad,stable_B=stable,predicted=expected,observed=got)

def paragraph(q,l,h,A,B,result,twin):
 # Predict from shape before consulting labels: does even the allowed range leak them?
 k=len(B);assert B==tuple((i,i)for i in range(1,k+1)) and l==1 and h in (k+1,k+2)
 assert len(A)==1 and A[0][0]==A[0][1];pred=h==k+2
 swap=compute(l,h,*twin);assert pred==bool(result) and pred!=bool(swap)
 assert [v['x'] for v in q['decided']]==[1,2] and all(not at(x,swap) for x in [1,2])
 # Eliminate leakage: cross both maxima with both requests, preserve listed cells.
 assert twin[2]==B
 ok,bad=(twin[1],A) if pred else (A,twin[1]);assert bad==((k+1,k+1),)
 cross=[]
 for end,request in product([k+1,k+2],[ok,bad]):
  answer=compute(1,end,'a_only',request,B);expected=() if request==ok else bad
  assert answer==expected
  cross.append(dict(max=end,request=request,prediction=end==k+2,actual=answer))
 return dict(length_only=pred,same_shape_opposite=swap,cross=cross)

def check(row):
 q=row['question'];i=row['id'];l,h=row['domain'];m,A,B=pack(q['rules']);t=pack(q['twin']['rules']);profile=(l,h,m,A,B)
 assert l<h and t[0]==m and A and B
 original=compute(*profile);twin=compute(l,h,*t);x=q['twin']['x']; assert bool(original)!=bool(twin) and at(x,original)!=at(x,twin)
 assert all(l<=v<=h and at(v,original)==b for v,b in row['worked'])
 assert compute(l,h,m,A[::-1],B[::-1])==original
 a=row['attack'];f=row['lift'];names=slots(A,B);assert f['facts']=={k:f'v_{k} == {v}' for k,v in names.items()}
 sign='sat' if original else 'unsat';assert f['fixed']==f['plus']==f['second']==a['both']==a['goal']==sign
 assert f['passed'] and f['point_xor']=='unsat' and a['box']==f['box']==a['erased']==a['erased_opposite']==a['opposite']=='sat'
 assert a['global_hit']==bool(original) and a['replay'] and a['twin'] and f['erased']==f['erased_axis']==['sat','sat']
 assert (at(f['w'],original) if original else f['w'] is None)
 assert set(f['core'])<=set(names)
 key=H(payload(profile));ck=H(payload([profile,sorted(f['core'])]));test=challenge(*profile,tuple(sorted(f['core'])))
 assert bykey.setdefault(ck,test)==test
 assert f['drop']=={k:('sat' if original or v else 'unsat') for k,v in test['drops'].items()}
 support=test['minimum_by_deletion'];redundant=[k for k,v in test['drops'].items() if v is None]
 n['redundant_endpoints']+=len(redundant);n['endpoints']+=len(names);n['some_redundancy']+=bool(redundant)
 if support is not None:
  delta=len(f['core'])-len(support);n['trimmed']+=delta>0;n['excess_literals']+=delta
 n[sign]+=1;n[q['unit']]+=1
 other='either' if m=='a_only' else 'a_only';alt=compute(l,h,other,A,B)
 n['same_sign_other_mode']+=bool(original)==bool(alt);n['different_points_same_sign']+=bool(original)==bool(alt) and original!=alt
 n['twin_passes_all_probes']+=all(at(v,twin)==b for v,b in row['worked'])
 leak=paragraph(q,l,h,A,B,original,t) if m=='a_only' else None
 w=(original or twin)[0][0];aa,bb=(A,B) if original else t[1:];role='original' if original else 'historical twin'
 explanation=f'In the {role}, {w} belongs to '+('A but not B' if at(w,aa) else 'B but not A')+f' within {l}..{h}; no point qualifies in the other case.'
 return dict(id=i,key=key,challenge=ck,result=original,twin=twin,other_mode=alt,background=[l,A,B],redundant=redundant,
  replay=explanation,paragraph=leak,controls=controls(*profile,original,t))

for row in rows:plain.append(check(row))
print(n,'profiles',compute.cache_info(),challenge.cache_info())

def make_review(row,r,near):
 q=row['question'];i=row['id'];m=q['rules']['mode'];leak=bool(r['paragraph'])
 assert leak==('L018' in row['quality']['original']) and (row['provenance']['src']=='unlocated')==leak
 assert not row['provenance']['global_same'] and bool(r['twin'])==row['provenance']['global_twin']
 assert (row['attack']['example'] is None if not r['result'] else at(row['attack']['example'],r['result']))
 failures='No independent reconstruction of '+('requested and visible labels' if leak else 'bounds, allowed values or applicability')
 d=['Numerical result only; scope, priority and currency not validated.',
 'Opposite global signs constructed; range/list shape predicts answer.' if leak else 'Opposite global signs constructed.',
 'Worked labels not credited as independent.', 'No blind evidence chain established.',
 'Joint ordered cells and in-box point saved.', 'Box and list length leak global answer on originals.' if leak else 'No direct premise supplies a verdict; values are given.',
 'No trace from print to every operand.', 'Plain operation on given endpoints.',
 'Same numerical program: '+near if near else 'First of this exact group profile; not a novelty claim.',
 'No independent downstream use credited.', 'Global twin flips; probes miss it.' if leak else 'Global and probe difference.',
 'SAT background with locks.', 'SAT; no core.' if r['result'] else 'Locked support shrunk by deletion; see challenge.',
 failures, 'Numeric facts fixed, legal meaning not established.',
 f"{len(r['redundant'])} individual releases preserve every point; see drops.",
 'Singleton membership in list.' if leak else 'Finite set difference; not asserting singleton L017.',
 'Original L018; unlocated in register, v3 remaining L014.' if leak else 'Register match is not dual reading.',
 'Both labels with all values erased on original axis.']
 assert len(d)==19
 angles={
 'faithfulness':['block','Reconstruct '+m+' from supplied cells, switch mode and compare historical twin. '+failures,'other_mode'],
 'reuse':['block','In-group domain, mode and ordered cells; closest exact ID or null: '+str(near)+'. Replaced as calculation by union_limits1.compute using limits1.run.','key'],
 'generality':['block','Release each endpoint, erase all, trim support. '+d[15]+' Direct finite program suffices.','challenge'],
 'robustness':['block' if leak else 'changes needed','Reverse cells, duplicate and puncture clean coverage. '+d[10]+' No independent text controls.','controls'],
 'scope':['block',('Missing reference: same two probe outcomes after opposite request.' if leak else 'Limit discrepancy: supplied sets alone do not establish what the texts allow.'),'replay']}
 return dict(id=i,reviewer=actor,scope='Hostile screen of original kit question, not admission or review of replacement',defects={f'L{k:03d}':v for k,v in enumerate(d,1)},angles=angles,plain_sha=H(payload(r)),replacement='plain:union_limits1.compute',same_numeric_profile=near)

for row,r in zip(rows,plain):
 i=row['id'];key=r['key'];q=row['quality']; review=make_review(row,r,seen.get(key));seen.setdefault(key,i);reviews.append(review)
 sec=row['question']['second'] or {};assert all(v in [0,None]for v in q['points'].values())
 manifest.append(dict(group=g,original_id=i,new_id=None,status='retired',before_q=q['q'],after_q=q['q'],excellent_before=False,excellent_after=False,scoring='official v3 unchanged; no new proof',gates={k:q[k]for k in ['failed','verified']},points=q['points'],original_codes=q['original'],remaining=q['remaining'],cc=row['cc'],second_cc=sec.get('cc'),unit=row['unit'],record_hash=row['record_hash'],plain_key=key,plain_sha=review['plain_sha'],score_sha=H(payload(q)),review_sha=H(payload(review)),change='Replace repeated solver call by interval union difference and save deletion witnesses.',why='L014; supplied '+('paragraph membership; twin invisible to both probes; label leakage' if r['paragraph'] else 'interval sets; no independently bound equivalence or feasibility problem')))

def stream(xs):return b''.join(map(payload,xs))
for name,obj in [('plain',plain),('reviews',reviews)]:save(name+'.jsonl',stream(obj))
save('challenges.json.gz',gzip.compress(payload(bykey),mtime=0));save('counts.json',payload(dict(n,ids=len(rows),profiles=len(seen),program=compute.cache_info()._asdict(),release=challenge.cache_info()._asdict())))
new=stream(manifest);dest=P('manifest.jsonl');tmp=P('candidate.jsonl')
if sys.argv[1]=='stage':
 assert not dest.exists();save(tmp,new)
else:assert sys.argv[1]=='check' and (dest if dest.exists() else tmp).read_bytes()==new
