import pyarrow as a, pyarrow.parquet as pq,json,re,hashlib
from pathlib import Path as P
r=P('proofs/register');c=P('compose');rows=[];tests=json.load(open(r/'sign.json'));assert len(tests)==13;twins=json.load(open(r/'twins.json'));assert len(twins)==9
interpret={
 'positive_seats':'3 times 4 evaluates to 12 here. Ground positive control by reduction; not a general law.',
 'subtract_seats':'Negative two times seven evaluates to negative fourteen here. Ground negative control by reduction.', 
 'Term.denotation':'At unit weight the additive interpretation agrees with term evaluation; not independence of the choice of coefficient or source.',
 'total_append':'Concatenating lists of signed slots adds their totals.',
 'Term.linear':'A weighted term sums to its coefficient times the recursive value. Flipping just the recursive or linear scale fails; simultaneous flips now rejected by ground regression checks, not by this theorem.',
 'negative_cut':'For an integer, failure of an upper bound is exactly reaching the next integer. Weakening the cut now fails.', 
'Guard.correct':'Tests on integers, truth switches and missing conditions have the same meaning after lowering. Unknowns use the same completion; products share one interpretation.',
'Rule.correct':'Compilation agrees with the three modes given. A permission means available, not done. A live duty is a requirement plus performance, not merely the existence of a duty.',
'uniqueAnswer':'For one supplied total order, first satisfied condition gives the result. No source of priority or test for conflicting priorities.',
'agree_append':'Agreement on two lists is agreement on their concatenation.',
'Term.locality':'Changing values outside a term’s recorded support does not change its value.',
'Formula.locality':'Changing values outside support does not change satisfaction with the same interpretation of missing conditions.',
'slice':'Can discard a separately satisfiable component with disjoint variables at one fixed completion. Cannot solve under different completions.',
'Bound.compat':'Two bounds met together cannot be marked as clashing.',
'cut_ok':'A true signed comparison satisfies its derived bound. May miss tighter bounds or return no restriction.',
'meet_ok':'Two realized alternatives have a realized combination.',
'Formula.expand_ok':'Truth implies a live alternative; missing conditions can be forgotten. Not the converse.',
'certificate':'Clashes on every alternative suffice for impossibility. Failure to certify does not give a witness.',
'batch_checked':'The nine conjunctions actually supplied cannot hold. 160 pilot entries collapse to eight shapes. The two real links share the ninth. Not 162 errors.'}
for f in [c/'Compose.lean',c/'cert'/'Batch.lean']:
 s=f.read_text();sha=hashlib.sha256(s.encode()).hexdigest();batch='Batch'in str(f);assert sha==(tests[0]['sha'] if not batch else '3512097ec145a60ec10faeafa714618d02a7ebd5c4fe9fce45a1ecf1a5809b81')
 for name,st in re.findall(r'^theorem (\S+) (.*?) := by',s,re.M|re.S):
  if batch!=(name=='batch_checked'):continue
  rows.append(dict(id=str(f)+':'+name,statement=st,reader=interpret[name],blind=False,claim='Batch impossibility' if batch else 'Abstract semantic preservation or support lemma',actual=interpret[name],grade='test' if name.endswith('_seats') else 'supplement',codes='L014' if batch else 'L007'if name in ['Term.denotation','Term.linear']else '',repair='Link activation, identity, scope and direction to distinct readings; test against fixed external scale and unit examples.',evidence=json.dumps(dict(sha=sha,tests=twins if batch else tests,log='batch3.log' if batch else 'sign.log.gz'))))
assert len(rows)==19;pq.write_table(a.Table.from_pylist(rows),r/'composelean.parquet',compression='zstd')
