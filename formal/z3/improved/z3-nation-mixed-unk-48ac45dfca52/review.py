"""Diagnostic retirement analysis. Format adapted from first:H7 review.py."""
from inputs import *
job='proofimp-z3-20261217-1800'
why={
 'F1':('DE','Binary interval; only 1 can exceed 0 and none can exceed 1. No rule for resolving priority.'),
 'F2':('US-AZ','At the pinned zero, feasibility is the final Boolean literal. The answer was supplied.'),
 'F3':('US-GA','515 lies in the nonempty range below 725; the final Boolean supplies feasibility.'),
 'M1':('ES Alicante','Only 75001 can pass the expanded integer cap; compare endpoints, not applicability.'),
 'M2':('JP Kyoto','The strict floor changes; only the interval (50000,100000] separates. No overlap rule tested.'),
 'N5':('US','Both nonempty; x=3 alone separates 3..10 from 4..10. A SAT-only test misses this change.'),
 'N6':('ES','A strict internal event needs room below the latest decision. Grid replay is not general (see grid.json). No original corpus span.'),
 'T1':('CO','A margin 1 suffices to reach 37; substituting 0 caps at 36. No provenance for a permissible margin.'),
 'X1':('IE','One shared input forces both outputs equal. Separate cycles allow two unequal outputs and disconnect x. No independent basis for either graph.')}
for j,cc in enumerate(('EE','SI','CZ','SK'),1):why['N'+str(j)]=(cc,'XOR of threshold cuts is nonempty exactly when their fixed endpoints differ. No independent texts compared.')

def reason(s,p):
 if not s['deck'].startswith('hours:'):return why[s['deck']]
 cap=p['slots'][-1]['value'];return s['deck'].split(':')[1].upper(),f'Only {int(cap)+1} can pass the raised ceiling and exceed {cap}. No start, exception or counting rule.'

def review(s,q,p):
 k=p['id'];cc,details=reason(s,p);cuts=[u['atom'] for u in p['edits'] if u['added'] is None];dup=p['aliases']
 variants=[y for x in p['slots'] for y in x['edited']];vis=sum(y['difference']!=None for y in variants)
 detail=details+' '+p['words']
 change=f'{vis}/{len(variants)} literal changes distinguishable' if variants else 'No literals. Delete each graph edge instead.'
 reason0='No independent input reading; base addresses do not bind constants, conditions or altered forms. '+detail
 tests={
 'faithfulness':('block','Challenge supplied premises, boundary, erasure and witness against identified text',reason0),
 'reuse':('block','Search exact ID in direct6 and typed trees modulo order and renaming here','direct6.gz#'+k+' already decides the whole query. Other matching IDs: '+str(dup)),
 'generality':('changes needed','Remove each conjunct and search all signed regions',f'{len(p["masks"])} patterns, {len(p["cores"])} minimal conflicts. Dropping these adds no inputs: {cuts}; lawful domain unknown.'),
 'robustness':('changes needed','Reverse, negate, release occurrence, swap twin',change+f'; reversal stable; twin flips feasibility: {p["flip"]}. No independent legal control.'),
 'scope':('block','Test boundary disagreement as an error detector',details+' Producer regression only.')}
 loc='evidence.jsonl#'+k
 angles={name:dict(scope=k,reviewer=job,verdict=v,attempt=t,result=r,evidence=loc)for name,(v,t,r)in tests.items()}
 diagnostic=[
 'Only syntax feasibility replayed, no legal inference.',details,
 'No independent rule comparator.', 'Rebuilt answers without labels; expected legal output unknown.',
 'Fact subset SAT; not a lawful-background certificate.',details if s['deck'] in ('F2','F3') else 'No independently specified factual premises.',
 'No legal definition validated.',change,'Other matching typed assertions: '+str(dup), 'Plain diagnostic only.',
 'Swap flips existence: '+str(p['flip']), 'Fact indices '+str(p['facts'])+' jointly SAT.',
 'Archived slot core '+str([u['slot'] for u in p['slots'] if u['in_cached_core']])+' (empty also on SAT).',
 'Same producer source.', 'Input binding unverified; check graph dependencies.' if s['deck']=='X1' else 'No independent factual binding.',
 'No enlargement on dropping: '+str(cuts), details if 'L017' in q['original'] else 'Direct reductions suffice.',
 'No direct independent law match; overlay not admission.', 'Archived double erasure: '+str(p['cached_erased'])+'; see free_all.']
 assert len(diagnostic)==19
 return dict(original_id=k,new_id=None,action='retire',destination='plain regression only',why=reason0,country=cc,deck=s['deck'],
  change='Replace repeated solver queries with reusable signed masks, slot tests and twin separation.'+(' Stress-test integer time sampling.' if s['deck']=='N6' else ''),
  before=q,after=q,q_before=q['q'],q_after=q['q'],gates=dict(failed=q['failed'],verified=q['verified']),points=q['points'],
  original_codes=q['original'],source='sources.jsonl#'+k,evidence=loc,angles=angles,
  diagnostic_only={f'L{i:03}':x for i,x in enumerate(diagnostic,1)})
