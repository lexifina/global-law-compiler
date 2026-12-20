"""proofimp-z3-20261217-0710. Diagnostic only."""
from pathlib import Path as P
import json,sys,collections,copy
import power_fold1 as fold
assert __debug__
H=fold.H
enc=lambda o:json.dumps(o,sort_keys=True,separators=(',',':'),ensure_ascii=False)
def rows(file):return list(map(json.loads,P('../'+file+'.jsonl').read_bytes().splitlines()))
def emit(file,obj):
 raw=(''.join(enc(o)+'\n' for o in obj) if file.endswith('jsonl') else enc(obj)+'\n').encode()
 if sys.argv[1:]==['create']:
  with P(file).open('xb') as f:f.write(raw)
 else:assert sys.argv[1:]==['check'] and P(file).read_bytes()==raw,file

def shape(r):
 # Canonicalize by label incidence, not number of grants. Preserve multiplicities.
 keys={a['actor'] for seq in r.values() for a in seq}
 return sorted(sorted((name,*row['when']) for name,seq in r.items() for row in seq if row['actor']==k) for k in keys)

def at(z):
 q=z['record']['question'];r=q['rules']
 return dict(seal=z['record']['id'],inputs=enc([q['domain'],r]),shape=enc(shape(r)),attack=z['attack']['hash'])

def compare(z):
 i=z['original_id'];out={}
 for k,v in at(z).items():
  g=index[k][v]; others=[j for j in g if j!=i]
  out[k]=dict(key=v if k in ['seal','attack'] else H(v.encode()),size=len(g),other=others[0] if others else None)
 return out

def explain(z,q,c,k):
 r=q['rules'];w=q['twin']['rules'];one=r['acts'][1]['actor'];hit=c['slots'][1]
 assert q['scope'] in z['audit_claim'] and str(hit) in z['audit_actual']
 assert z['audit_actual']==f"Some hit: {hit} only on supplied {q['unit']} domain; no proof two clauses govern that case."
 if k=='packet':
  assert hit and 'Only supplied labels' in q['scope'] and 'not a finding of legal conflict' in q['scope']
  assert w['grants'][-1]['actor']==one
  return 'Claim expressly limited to inventory; no legal entailment. Twin supplies the absent label.'
 assert 'no delegation' in q['scope'] and '1 unaffiliated private association' in q['scope']
 if hit:
  assert one=='private association'
  return 'Only direct grant under stipulated conditions. Cannot infer absence of legal authority.'
 assert q['scope'].endswith('plant: both acts attributed to grantee') and one==r['grants'][0]['actor']
 # Take the preamble instead of its explicit final override. Outcome must flip.
 alt=copy.deepcopy(r);alt['acts'][1]['actor']='private association'
 assert alt==w and fold.apply(alt)==[False,True]
 return 'Plant overrides scope preamble at slot 1. Taking preamble literally gives the twin, a hit instead of silence.'

def verify_inputs(z,c,m,v):
 i=z['original_id'];q=z['record']['question'];a=z['attack'];f=z['lift'];anchors=z['anchors'];k=anchors['kind']
 assert i==m['original_id']==c['original_id']==v['id'] and v==m['official_unchanged']
 assert v['version']=='v3' and m['gates']=={n:v[n] for n in ['verified','failed']} and m['points']==v['points']
 assert v['q']==m['q_before']==m['q_after']==0 and not v['excellent'] and m['disposition']=='retired_plain'
 assert q['domain']==[0,1] and q['template']=='power' and json.loads(z['audit_statement'])==[q['domain'],q['rules']]
 r=q['rules'];w=q['twin']['rules'];base=fold.apply(r);twin=fold.apply(w)
 assert base==c['slots'] and twin==c['twin_slots'] and base[1]!=twin[1] and not base[0] and not twin[0]
 # Drop all fields except rules, then check both expected labels and each reversed label.
 predicted=fold.apply(json.loads(enc(r)));targets=q['decided'];assert [d['x'] for d in targets]==[0,1]
 assert all(type(d['hit'])==bool for d in targets) and [d['hit'] for d in targets]==predicted
 for x in range(2):
  corrupt=copy.deepcopy(targets);corrupt[x]['hit']=not corrupt[x]['hit'];assert [d['hit'] for d in corrupt]!=predicted
 # Show label renaming is invisible; national subject swaps checked separately.
 rename=copy.deepcopy(r); names={p['actor'] for seq in r.values() for p in seq}
 for seq in rename.values():
  for p in seq:p['actor']='renamed '+p['actor']
 assert rename!=r and shape(rename)==shape(r) and fold.apply(rename)==base
 hit=base[1]; ans='sat' if hit else 'unsat';assert ans==f['fixed']==a['goal']==z['route']['query']
 assert f['box']==a['box']==f['query_only']=='sat' and c['background']==dict(schema_valid=True,domain=[0,1],x=0)
 assert a['erased_opposite']==a['erased']=='sat' and f['erased_axis']==f['erased']==['sat','sat']
 assert set(f['drop'])==set(f['facts'])==set(c['base_fields'])
 core=set(f['core']); assert core==(set() if hit else {'acts0','acts1','grants0','grants0_from','grants0_to'})
 effect=lambda effect:sorted(j for j,u in c['base_fields'].items() if u['effect']==effect)
 if not hit:
  assert core==set(effect('global'))=={j for j,h in f['drop'].items() if h=='sat'}
  assert len(effect('stable'))==4
 else:assert set(f['drop'].values())=={'sat'}
 stable=effect('stable');assert stable
 extra=sorted(j for j,p in c['base']['drops'].items() if p['schema'] and p['change']=='none')
 return stable,extra,effect,names,rename,predicted,core

def inspect(z,c,m,v):
 stable,extra,effect,names,rename,predicted,core=verify_inputs(z,c,m,v)
 i=z['original_id'];q=z['record']['question'];a=z['attack'];f=z['lift'];anchors=z['anchors'];k=anchors['kind']
 r=q['rules'];base=c['slots'];twin=c['twin_slots'];hit=base[1]
 marks=anchors.get('marks',{});assert bool(marks)==(k=='national')
 assert c['swapped_fails'] and c['controls']['swapped_rejected']
 if k=='national':
  assert topics[i]['same_answer'] and topics[i]['topic']!=topics[i]['changed'];other=topics[i]['other_id']
  assert byid[other]['record']['question']['rules']==r
 else:other=None
 d={
 'L001':dict(limit=explain(z,q,c,k),actual=z['audit_actual']),
 'L002':dict(by_construction='slot 0 covered',slot1_variable_under_edit=effect('global')),
 'L003':'Sign and both tables packaged together. No independent oracle attested.',
 'L004':dict(withheld_decided=predicted,reversed_point_labels_rejected=2,historical_derivation='unknown'),
 'L005':'Feasible software domain includes 0. No inference of legal feasibility.',
 'L006':dict(check_only='membership supplied',key=r['acts'][1]['actor'],inventory=sorted(g['actor'] for g in r['grants'])),
 'L007':dict(meaning_not_tested='label rename preserves answer; subject absent from audit statement',rename=H(enc(rename).encode()),subject_swap=other),
 'L008':dict(input='two slots and supplied actors, no legal derivation',distinct_labels=len(names),scalar_locks=len(f['facts'])),
 'L009':compare(z),
 'L010':dict(local_use=m['plain_check_id'],external='not assessed'),
 'L011':dict(global_flip=True,base=base,twin=twin,swapped_rejected=True),
 'L012':dict(lift_box=f['box'],attack_box=a['box'],witness=0),
 'L013':dict(lift_core=sorted(core),assessment='not applicable: SAT' if hit else 'locked core; releasing each member admits a hit'),
 'L014':'Shared prepared table; independent implementation does not clear this defect.',
 'L015':dict(software='fixed in lift',legal='not bound',reason=anchors['reason']),
 'L016':dict(stable_scalar_edits=stable,valid_row_removals_preserving_slots=extra,release_sat_but_stable=[j for j in stable if f['drop'][j]=='sat']),
 'L017':dict(reduction='one set lookup after slot 0; no residual search',official_prior=z['route']['prior_L017']),
 'L018':dict(status='literal diagnostics only' if marks else 'unlocated packet pair',slices={n:y['slice'] for n,y in marks.items()}),
 'L019':dict(both_signs_possible=f['erased'],axis=f['erased_axis'],attack=[a['erased'],a['erased_opposite']],query_only=f['query_only'])}
 assert set(d)==codes
 return dict(original_id=i,status='complete',disposition=m['disposition'],assessment=d,official_row=H(enc(v).encode()),manifest_row=H(enc(m).encode()))
assert H(P('../manifest.jsonl').read_bytes())=='3ce2f1856682480c18cbb3f794923e6d6a5549013eae66512ebfeb3c31fd4451'
assert H(P('../SHA256SUMS').read_bytes())=='655827920cef7b56398022a94b92e710cf19cfce8aa3660cbfcf68b2685ad0de'
codes=set(json.loads(P('../defects.json').read_bytes()));assert codes=={f'L{j:03}' for j in range(1,20)}
cache=fold.checked(); Z=rows('sources');byid={z['original_id']:z for z in Z};topics={s['original_id']:s for s in rows('subjects')}
assert list(byid)==P('../ids').read_text().splitlines() and len(byid)==202
index=collections.defaultdict(lambda:collections.defaultdict(list));cc=collections.defaultdict(collections.Counter)
for z in Z:
 for k,v in at(z).items():index[k][v].append(z['original_id'])
review=[];docs=[];acts=collections.defaultdict(list)
for z,c,m,v in zip(Z,rows('cards'),rows('manifest'),rows('quality'),strict=True):
 row=inspect(z,c,m,v);review.append(row);q=z['record']['question'];country=q['doc']['cc'];cc[country][z['anchors']['kind']]+=1
 cc[country][z['route']['query']]+=1
 for role in ['doc','second']:
  t=q[role]
  if t is None:assert role=='second';continue
  assert t['cc']==country and t['part']==z['anchors']['kind']
  doc=dict(original_id=z['original_id'],role=role,status='complete',scope='retirement review only',binding=row['assessment']['L018']['status'],**t)
  docs.append(doc);acts[country,t['act_id']].append(doc)
assert len(docs)==388 and len(acts)==249 and len(cc)==15 and len({r['sha'] for r in docs})==171
actlist=[dict(cc=k,act_id=a,status='complete',scope='retirement review only',roles=len(R),units=sorted({r['unit'] for r in R}),provisions=sorted({r['prov_id'] for r in R}),kind=R[0]['part']) for (k,a),R in sorted(acts.items())]
for k,counts in cc.items():
 counts['act_ids']=sum(a['cc']==k for a in actlist);counts['roles']=sum(r['cc']==k for r in docs)
counts={k:len(g) for k,g in index.items()};assert counts==dict(seal=142,inputs=40,shape=4,attack=2)
hashes={h:dict(receipts=len(ids),goals=sorted({byid[i]['attack']['goal'] for i in ids}),seals=len({byid[i]['record']['id'] for i in ids}),typed_inputs=len({at(byid[i])['inputs'] for i in ids})) for h,ids in index['attack'].items()}
assert all(len(r['goals'])==1 for r in hashes.values())
summary=dict(status='complete',items=len(review),assessments=len(review)*len(codes),identities=counts,attack_hashes=hashes,
 countries={k:dict(status='complete',**v) for k,v in cc.items()},answer_label_mutations_rejected=2*len(review),
 duplicates_with_peer={k:sum(len(r) for r in groups.values() if len(r)>1) for k,groups in index.items()},
 fold_cases=len(cache['queries']),fold_answers=collections.Counter(v['answer'] for v in cache['queries'].values()),
 consumers=dict(question_pairs=len(review),base_and_twin_tables=len(review)*2),
 unsat_plant_preamble_changes=sum(x['unsat'] for x in cc.values()),valid_silent_removals=sum(len(r['assessment']['L016']['valid_row_removals_preserving_slots']) for r in review))
print(enc(summary))
for file,obj in [('review.jsonl',review),('source-status.jsonl',docs),('act-status.jsonl',actlist),('cache.json',cache),('summary.json',summary)]:emit(file,obj)
