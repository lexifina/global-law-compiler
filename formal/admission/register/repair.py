"""Owner counters derived from frozen register, not from mutable dashboards."""
from pathlib import Path
import json,collections
import pyarrow.parquet as pq
P=Path('proofs/register'); rows=pq.read_table(P/'audit.parquet',use_threads=False).to_pylist();C=collections.Counter
Z=[r for r in rows if r['kind']=='Z3'];L=[r for r in rows if r['kind']=='Lean'];T=[r for r in rows if r['kind']=='family']
B=[(r,json.loads(r['composition'])) for r in Z]; M=[(r,b)for r,b in B if r['grade']!='benchmark'];Q=[b for r,b in M];K=[b for r,b in M if r['family'].startswith('kit:')]; G=[b for r,b in B if r['grade']=='benchmark']
assert len(M)==9890 and len(G)==239
assert sum(b.get('box','').startswith('sat')for b in Q)==9889
assert all(b['goal']=='sat'for b in K if b['result']=='sat')
assert sum(b['goal']=='unsat'for b in K)==5448
k=len(K);assert k==8766
sub=[x for b in Q for x in (b['result'] if isinstance(b['result'],list)else[b['result']])];assert C(sub)=={'sat':3309,'unsat':6584}
assert sum(not b['both_signs_if_all_values_freed'] for b in Q)==21
c=lambda j:sum(j in r['codes']for r,b in M)
equality=sum('L017'in r['codes']and not r['family'].startswith(('w07:','nation:'))for r,b in M)
assert equality==4923
counters={}
for fam in sorted({r['family'] for r in Z}):
 f=[b for r,b in B if r['family']==fam];g=[r for r,b in B if r['family']==fam];ctr=dict(n=len(f),signs=C(x for b in f for x in (b['result']if isinstance(b['result'],list)else[b['result']])),box=C(str(b.get('box','not captured'))for b in f),partial_same=sum(b.get('same')==True for b in f),two_signs_free=C(str(b.get('both_signs_if_all_values_freed','not captured'))for b in f),codes=C(j for r in g for j in r['codes'].split()),directions=C(b['direction']for b in f));counters[fam]=ctr
(P/'breakdown.json').write_text(json.dumps(counters,indent=1))
composition=dict(questions=len(Z),well_composed=0,trivial_equality=equality,unbound=c('L015'),conclusion_assumed=c('L006'),guard_incomplete=0,wrong_direction=0,
 definition='Well composed means admitted with independent grounding and scope, not simply correct on supplied data. The first zero is a count of approvals. Failure fields are confirmed minima, not counts cleared. Unbound includes two deliberate free-input experiments, not unbound search variables.',
 unresolved_scope=len(M),guard_review='No whole-law guard cleared here. Includes controls and conditional arithmetic where a legal guard need not apply. Zero confirmed missing guards counted in the old set, not in the sister trials.',
 primary_records=len(Q),returned_queries=C(sub),extra_fixed_queries=3,second_solver_agree=len(sub),
 background_possible=9889,background_contradiction=1,box_limit='At record level. Reconstructed separation for scripts, empty box for method race; includes the deliberately incompatible Z4 case. The solver does not certify that the case occurs in life.',
 directions='Recomputed signs on supplied expressions. Of 9,890 records, 8,766 kit, 279 method and 269 detect have operational flag checks. The other 576 match a second manual reading of their scenarios, NOT a blind test of prose or legal conclusions.',
 hand_review=dict(records=576,families=48,linked=356,answer_mismatch=0,sat=345,unsat=231,direct_switches=4,tautologies=3),
 timing_only=C(b['result']for b in G),
 fixed_comparisons=c('L017'),other_comparisons='39 multiset comparisons and 8 threshold equivalents beyond the literal equality group.',
 unchanged_after_partial_erasure=sum(b['same']for b in Q),
 both_signs_possible_after_relaxation=sum(b['both_signs_if_all_values_freed']for b in Q),no_value_needed_for_unsat=c('L013'),
 erasure_limit='Partial relaxes endpoints or facts where possible. SAT cannot become UNSAT by relaxing. The stronger attack seeks the opposite too. It releases fields in the kit; literal occurrences, sometimes structural ones, elsewhere. Edges may stay fixed.',
 kit=dict(n=k,box_possible=k,global_sat=2765,global_unsat=6001,goal_alone_unsat=5448,domain_needed_for_unsat=553,endpoint_release_still_unsat=12,unlock_one_restores_sat=19387,unsat_individual_unlocks=25450,global_twin_same=c('L011'),matched_document_bytes=5256),
 examples=['A pair of different numbers in two single-point sets needs a reader and a comparison, not a search.', 'For two free numbers, the solver can make them equal or different. For three free switches it can invent disjointness. Both shapes were tested separately, not counted as law results.', 'The goal alone cannot be required impossible in an existence test: all 2,765 positive search answers in the kit also have a possible goal without the box.', 'The Z4 incompatible readings are a deliberate negative control. Three E3 questions literally assert true. Four F2/F3 answers reduce to pre-chosen on/off switches with feasible ranges. None establishes a legal result.'])
examples=['A replay tests a chosen month end, not the printed November date.', 'The planned negative calendar test actually declares True. Its following application fails.', 'One producer chooses both the example and its intended sign in Control. Lean still checks the calculation.', 'Detection examples take the expected answer from the solver they accompany.', 'Replay proves two results incompatible on purpose. Do not present them as a feasible joint case.', 'Three E3 questions ask if true holds. Four F2/F3 cases conjoin feasibility and a reader switch.', 'Anchor uniqueness survives hiding which path is followed.', 'The approved rows check the answer on supplied values, not the transcription.', 'The same printed statement recurs in different files. We group by text, not by meaning.', 'No later proof by short name found, not proof of no use.', 'Changing one point can leave a different fault elsewhere. A local twin is not a global twin.', 'Z4 deliberately forces incompatible readings together.', 'A special condition and its denial conflict without any number. Graph edges may still carry evidence elsewhere.', 'Two different programs read the same already prepared interval.', 'Two X1 experiments leave initial switches free. This is fine as a search, not as a fact.', 'The roster test still follows without requiring a list free of duplicates.', 'A comparison of two single points needs no search.', 'Some receipts give a document label but no matching file identified here.', 'A contradiction can survive freeing all numeric inputs. Operators may still matter.']
out=dict(headline='338 named Lean declarations; 193 tests. Of 9,890 non-timing solver records, 4,923 reduce to fixed equality or inequality. Agreement on the inputs is not evidence that anyone read the words correctly.',composition=composition,
 audited=len(L)+len(T),audit_units='Named declarations and question families. The register also gives each saved question or timing record its own row.',
 after_review=dict(lean=C(r['grade']for r in L),z3_families=C(r['grade']for r in T),conditional='110 retained general statements, not yet gate admissions. 153 distinct test signatures, 10 single-law applications on hold. No old admission inferred.'),
 note='Frozen scope plus recovered receipts and experiments. Review flags overlap; some mark good negative controls. Removed means excluded from our evidence set only. Fixed counts require a documented repair of the indexed item. The sister job is a separate moving trial.',
 next=['Bind each chosen number, unit and subject to its source and test the surrounding rules.', 'Replace point comparisons with direct checks. Count unknowns and keep timing experiments separate.', 'Require a supported card, independent input, and a change from text before admitting a claim.'],
 _examples={f'L{i:03d}':v for i,v in enumerate(examples,1)})
(P/'repairs.json').write_text(json.dumps(out,indent=1));print(len(counters),len(M),composition['unchanged_after_partial_erasure'],out['after_review']['lean'])
