from pathlib import Path
import json,re
b=Path('proofs/register')
hand={x['id']:x for x in map(json.loads,open(b/'hand.jsonl'))}
prov=json.load(open(b/"provenance.json"))
ctr=json.load(open(b/'counter.json'))
K={'limits':'integer closed intervals, mode distinguishes XOR from simultaneous thresholds','bands':'closed integer cells; gaps/overlaps vs count exactly one, no priority clause','clocks':'fixed start/excluded hours/day conversion, no external calendar','outcomes':'first differing rank; unresolved ties; labels and order supplied','countries':'countries encoded as integer sets; same mode test as limits','chain':'last active entry then bounded map walk; preselected links','circle':'yes before no before copy or flip; supplied stages','power':'string actor plus fixed time windows, grants supplied','impossible':'conjunction of all restrictions (NOT the pointwise hit in blind gloss); empty means signal'}
def compose(r,d):
 i=r['id']; f=r['family']; pre,_,t=f.partition(':');codes=r['codes'].split();c=dict(guard='Open: dates, priority, scope, units, exclusions and shared event not independently established.',reading='Supplied',binding='No source-level core',probe='See evidence',countable=False)
 if r['kind']=='Lean':
  path=d['path'];n=d['name'];a=d['attacks'];w='No explicit proposition premise'
  if n.startswith('q_'):
   g=prov[n];d['lineage']=g;f0=g['folder'];c.update(reading='Embedded tuple, not text',graph=('bridge.controls → type, operands + position → cert_more.py → sign by position; Juris operates on those operands' if f0=='Control' else 'held → '+f0+' → '+g['extract']+' vs '+g['second']+' → reader receipt → lock → '+g['route']+' → checked sign; terms and sign share extraction'))
   if f0=='Control':codes+=['L003'];r.update(claim='Check the expected sign of a generated control, not a routed case.',actual='Input and expected sign generated together. Sign agrees with separate calculation; no passage is tested.')
   else:r['actual']+=(' Deliberate edit.' if g['edited'] else ' Unedited.');r['actual']+=' Independent receipt, lock, operand sequence and route-sign replay; reader identity not authenticated.'
  elif a['hyp']:
   w=('Witness'if 'Juris/'in path else 'CaseBirth' if 'Birth'in path else 'CaseRelay' if 'Relay'in path else 'CaseBulk' if 'Replay'in path else 'CaseSeats' if 'Seats'in path else 'CaseKit' if n!='checked' else 'generated q_*')+' (representative application on projection; not an applicability finding)'
   if n=='replay_spec':w+='; separate sides only: proves incompatibility, not a live conjunction';codes+=['L005']
   if n=='exact_criterion':codes+=['L016'];r.update(repair='See Simpler.lean simpler_criterion without roster uniqueness.')
   if n=='checked':codes+=['L006']
  if a.get('grounding'):
   g=a['grounding'];w='Ground.lean '+str(g['lines'])+' '+g['kind']+'; '+g['reading'];c.update(graph='Held spans in evidence.attacks.grounding → selected projection (ground.py) → Lean application. No proof of legal context.')
  d['necessity']={k:ctr.get(n+'.'+k,'dependent index or redundant; check CaseKit/Simpler')for k in a['hyp']};r['evidence']=json.dumps(d,ensure_ascii=False)
  c.update(instance=w,binding='Structural; no word-level conclusion',probe='StrictDrop: one binder at a time; see attacks.explicit' if a.get('explicit') else 'No binder countertest' ,profile='simp/rfl/decide alone'if d['simple']else 'term')
  c.setdefault('graph',path+' → elaborated proof → kernel; no independent reading of embedded data')
 elif pre=='kit':
  a=d['attack'];q=d['record']['question'];h=d['provenance'];c.update(graph='document hash ['+h['src']+'] → supplied rules → {solver.py,replay.py,worked points,twin} → record; common rules',subject='One x: '+q['unit']+'; identity and day fixed externally',direction='signal if '+a['direction'],reading=K[t],box=a['box'],goal=a['goal'],result=a['both'],binding='core over row names, NOT text clauses',probe='Each core assumption omitted where recorded; numeric endpoints relaxed, structural graph retained; monotonicity inside fixed formula only',erased=a['erased'],same=a['erased']==a['both'],orders=a['orders'],source=h['permitted_source_hash'])
  y=d['lift'];c.update(binding='core names encode slots, not clauses; graph and types still assumptions',probe='Each number, rank, effect, edge, flag and actor name unlocked separately then together; strengthened with entailed facts. Not independent act facts.',same_if_all_values_freed=y['fixed']==y['erased'][0],both_signs_if_all_values_freed=y['erased']==['sat','sat'],second=y['second'],second_query='fixed independently encoded graph'if t=='chain'else 'kit formula with empty connectives normalized',core=y['core'],jointly_supported=y['fixed']=='unsat'and 'sat'not in y['drop'].values())
  if t=='chain'and a['erased']=='unsat':c.update(note='Unlocking endpoints alone still impossible. Unlocking graph labels too permits both outcomes.')
 elif pre=='detect':
  c.update(graph='passage → detect reader → x,y → Z3 → expected Lean example; parallel Nat evaluation uses same pair',direction='flag if unsat',box=d['box'],result=d['answer'],subject='Two fixed natural numbers',erased=d['erased'],same=d['erased']==d['answer']);codes+=['L004']
 elif pre=='single':
  A=d['attacks'];c.update(graph='deck/control → row terms → {single.py Z3, Python, Lean certificates}; shared conversion',direction='signal if '+','.join(a['polarity'] for a in A)+'; combined per operation',subject='Tuple shared; symbol list under search',box='sat (empty)',goal=[a['goal_only'] for a in A],result=[a['status']for a in A],orders=max(a['orders']for a in A),erased=[a['erased']for a in A],same=all(a['erased'][0]==a['status']for a in A))
 elif r['grade']=='benchmark':c.update(graph='synthetic or graph workload → timing',direction='Exclude as law evidence',result='returned' if d['rc']==0 else 'unknown')
 else:
  c.update(graph=d['file']+' → literals and constraints → solver → stored labels; no independent text mapping',subject='search variables: '+str(d.get('free','see formula'))+'; all others fixed or local',box=d['box'],result=d['r'],goal=d['goal'],erased=d['erased'],same=d['r']==d['erased'],orders=d.get('orders'),direction='sat = joint example, unsat = no assignment; see label (legal sign not assumed)',probe='omit each assertion; loosen repeated numerals consistently, retain Booleans'if 'free'in d else 'remove fixed assignment; repetitions and other inputs retained')
  if '(assert true)' in d['formula']:codes+=['L002','L006'];r.update(actual='Asserts true after the supplied switches. A local control, not a finding.',repair='Exclude the control from discoveries.')
  if pre=='nation'and t in ('N1','N2','N3','N4'):codes+=['L017']
  if f in ('w01:equal','w07:distinct'):codes+=['L017']
  if f=='w01:replay':r['actual']+=' Reader cutoff 30/31 is not the printed November 1.';codes+=['L001']
  if f=='w06:real':r['actual']+=' Actual test pins x=l and checks (x>=l and x<h) or (x<=l and x>h).'
  if pre=='nation'and t=='X1':c.update(reading='Free initial truth value copied through both paths; no factual binding')
  if 'false)'in d['formula'] and ' false))'in d['formula']and '(and 'in d['formula']:c.update(switch='Inspect hardcoded false in conjunction; switch is chosen, not inferred')
  h=hand[i];assert h['observed']==h['predicted']==d['r']
  d['direction_review']=h;r['evidence']=json.dumps(d,ensure_ascii=False)
  c.update(direction='SAT = possible in scenario: '+h['sat_means'],direction_basis='Formula and named example where linked; not a blind forecast',links=len(h['references']))
  if f in ('nation:F2','nation:F3'):
   c.update(switch='Eligible or charged branch is a truth literal; not derived from conditions');codes+=['L006']
   r.update(actual=h['sat_means'],repair='Retain as a reader decision, not a solver discovery. Model the coverage and exceptions separately.')
  if f=='nation:N5':r.update(actual=h['sat_means'])
 if 'double' in d:
  y=d['double'];c.update(second=[k['second']for k in y],binding='core over individual number or truth-value occurrences; not text or edges',core=[k['core']for k in y],both_signs_if_all_values_freed=all(k['erased']==['sat','sat']for k in y),partial_insensitive=d.get('partial_insensitive',False),same_if_all_values_freed=all(k['status']==k['erased'][0]for k in y),slot_caution='Unlocks all constants independently including structural ones, retains relation, symbol identity, edges and operator choices. Does NOT erase the law.')
  if any(k['status']=='unsat'and not k['core']for k in y):
   codes+=['L013','L019'];c.update(note='No literal needed. Edges/operators may themselves be evidence: require a named clause test.')
   if pre=='intl' and 'twin'in d['label']:
    codes+=['L002'];r.update(actual='This negative control is contradictory no matter how the switches are set.',repair='Test a different live clause, not a statement and its denial.')
   if pre=='first' and t=='Z6':c.update(note='Requires special and excludes special by a negated alternative. Independent of both numeric cutoffs.')
   if f=='nation:X1':c.update(note='Two copies of one input cannot differ. The paths, not a source value, supply the constraint.')
  if f=='nation:X1':codes+=['L015'];r.update(repair='Leave as shape experiment; no claim the unconstrained initial state occurs in a real case.')
 if 'routing' in d:c.update(threshold43=any(x['orders']>=43 for x in d['routing']),attempt=[x['attempt']for x in d['routing']])
 r.update(codes=' '.join(sorted(set(codes))),composition=json.dumps(c,ensure_ascii=False))
