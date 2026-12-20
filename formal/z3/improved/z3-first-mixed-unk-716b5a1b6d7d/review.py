"""Adversarial retirement notes. Not an independent gate review."""
job='proofimp-z3-20261217-0900'

def review(k,s,q,p):
 kind=s['kind'];u=p['unit'];w=u['separation'];a=p['analysis'];z=p['cached'];b=p['contrast'];point=p['control'];dup=p['same_typed_assertion'];cuts=[i['clause']for i in a['edits'] if i['drop_adds']==None]
 detail=f"{kind}; {len(a['masks'])} truth patterns; {len(a['cores'])} minimal conflicts."
 if point:detail+=f" Fixed {point['point']} returns the supplied indices {point['indices']} after signs removed."
 if b:detail+=f" Paired with {b['base']}: status {'changes' if b['flip'] else 'unchanged'}; {b['qualification']}."
 if k=='first:Z4:Z4:2':detail+=' The fact equalities alone require old to be both 400 and 600.'
 if k=='first:Z6:Z6:3':detail+=' The disjunction must be false but special must be true; no numeric edit suffices.'
 if p['erasure_disagrees']:detail+=' Tied erasure hides a single-occurrence repair.'
 reason='One producer reading; SMT byte locations are not independent law spans. '+detail
 status='no unit separation found' if not w else ('same SAT status but different accepted inputs' if u['sat_before']==u['sat_after'] else 'unit change flips status')
 outcome='not a separately specified legal target'
 tests={
 'faithfulness':('block','Check origin, polarity, facts alone, both literal erasures',reason),
 'reuse':('block','Compare typed assertions and replay direct6.gz against source','direct6 already decides this query; other identical typed trees: '+str(dup)),
 'generality':('changes needed','Drop every clause; partition before fixing point values',f'No new inputs on removing {cuts}; source-domain completeness unknown.'),
 'robustness':('changes needed','Reverse clauses, negate singly, perturb numeric occurrence','Reversal preserves masks; '+status+'; no independent clean twin.'),
 'scope':('block','Compare stated role with executable decision',kind+' tests the producer predicate, '+outcome)}
 loc='evidence.jsonl#'+k
 angles={name:dict(scope=k,reviewer=job,verdict=v,attempt=t,result=r,evidence=loc)for name,(v,t,r)in tests.items()}
 codes=[
 'Only formula feasibility in scope; refuse legal extrapolation.',
 'Supplied branch signs removed for plain evaluation.' if point else 'Clause masks do not validate how tests were constructed.',
 'No separate comparator reading.', 'No independent expected output.',
 'Fact subset '+z['box']+'; this is not a lawful-background test.',
 'Fixed signs encode predictions.' if point else 'No independently identified legal premises.',
 'Definitions not validated against law.', 'Producer numerals only; see occurrence releases.',
 'Other identical typed assertions: '+str(dup), 'Only plain regression use demonstrated.',
 ('Variant status flip='+str(b['flip'])) if b else 'No credited legal twin.',
 'Registered fact mask: '+z['box'], 'Locked occurrence core '+str(z['slot_core'])+' (empty also on SAT).',
 'Same reading; retained.', 'No independent input binding.',
 'Clauses removable with unchanged solution set: '+str(cuts),
 'Plain finite-cell reduction suffices for this syntax.', 'No direct law byte comparison; retained.',
 'Erasure tied/split: '+z['tied']+'/'+z['split']]
 assert len(codes)==19
 return dict(original_id=k,new_id=None,action='retire',destination='plain regression only',why=reason,
  change='Replace repeated solver calls with shared exact masks, conflict repairs, occurrence witnesses and paired controls.',
  before=q,after=q,q_before=q['q'],q_after=q['q'],gates=dict(failed=q['failed'],verified=q['verified']),points=q['points'],
  original_codes=q['original'],source='sources.jsonl#'+k,evidence=loc,angles=angles,
  diagnostic_only={f'L{i:03}':x for i,x in enumerate(codes,1)})
