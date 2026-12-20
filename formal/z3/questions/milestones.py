import json,re
from pathlib import Path
P=Path('validation');data=json.loads((P/'by_group.json').read_text());a={}
for k,m in dict(labels='Read each label twice. Test numbers only, not the level.',skipped='Read the printed numbers twice, in order.',doubled='Check two ways of splitting the same words at spaces.',omission='Compare word lists. The second text is an unedited control, not proof of what was meant.',locator='Compare an express article number with a label. The law being cited still needs checking.',figures='Read a printed number and its words separately.',calendar='Read the day, month and year in two ways. Check under the modern calendar.',bands='Read Portuguese population brackets twice, making the first and last people counted explicit.').items():
 z=data[k];langs=[x.split('|')[1] for x in data if x.startswith(k+'|') and x.count('|')==1 and x.split('|')[1] not in ('edited','unaltered')]
 a[k]=dict(how=m,accuracy=f"{z['correct']} of {z['n']}",languages=len(langs),status='working' if k not in ('omission','locator','bands') else 'partial')
Path('translation.json').write_text(json.dumps(a,indent=1))
statements='''
join_exact|Opposite rules must meet on one possible event.|Join on person, act, trigger, place, day, unit and object, not just topic.
robust_lead|A result under all permitted readings must have a witness.|Do not accept an empty list of readings.
finite_readings|Checking a complete list works if each check gives the right answer.|Ask who certified that the list was complete.
missing_fact|If two identical extracts allow opposite answers, the extract cannot decide.|Ask for the fact that tells the cases apart.
flat|Separate grounds that each block a rule can be grouped.|Check simple exclusions in one pass.
return_exception|An exception to an exception can restore the rule.|Keep the nesting when there is a way back in.
tie_criterion|When ranks settle priority, look for an opposite at the top rank only.|Check two best ranks instead of all pairs.
left_shift|A missed whole number can move left to a boundary.|Return a small witness instead of scanning the population.
gap_cuts|It suffices to check the first value and each last value plus one.|Restrict the question to a short list.
miss_spec|Outside a closed band means strictly below or strictly above.|Keep both endpoints in the band.
gap_verified|The boundary test finds a gap exactly when one exists.|Let a proof checker verify small tables.
greatest_lower|One interval starts last in a nonempty finite list.|Keep one witness rather than every lower limit.
helly1|If every pair of intervals meets, they all meet.|Two intervals can explain a failed joint requirement.
not_halfplanes|Three conditions in two dimensions can fail together when every pair works.|Do not split a coupled question into pairs.
part_pair|Two groups on separate facts can combine their answers.|Split only after recording all shared facts.
component_core|A failure among independent groups lies in one group.|Stop after the first impossible group.
inconsistent_subset|More requirements cannot repair an impossible set of requirements.|Verify a short reason for failure, not all the surrounding text.
path_sound|Time differences add along a chain.|Check a sequence of deadline steps.
negative_cycle|Deadlines that give a negative time around a loop cannot all hold.|Use a loop as evidence instead of trusting the solver.
complements|Flipping the input of a chain of copies and reversals flips its output.|One starting value tells us the other.
ring|A closed chain of copies and reversals has either two answers or none.|Count reversals, not all assignments.
anchor|A known starting answer determines a chain.|Separate anchored chains from circles.
least_closed|Rules that preserve additions have a least closed answer.|Use forward propagation only for such rules.
duplicate_spec|Testing whether a number appears later catches exactly the repeated labels.|Check repeat results with a proved test.
adjacent_spec|A neighbouring pair test examines exactly the adjacent positions.|Do not compare distant words for a doubled word.
jump_spec|A jump means there is a whole number strictly in between.|Descending numbers are a different question.
doubled_spec|The repeat test is exact for neighbouring equal words.|Check the exact word stream, without guessing grammar.
omission_spec|The deletion test succeeds exactly when one word can be removed.|Do not equate any difference with an omission.
compare_spec|Unequal values cannot both be the same value.|Test exact numbers only after aligning what they describe.
calendar_spec|The date test rejects exactly the dates outside the stated calendar rules.|Reject impossible days, not unfamiliar date styles.
'''.strip();out=[]
for f in sorted(Path('Juris').glob('*.lean')):
 for name in re.findall(r'^theorem (\w+)',f.read_text(),re.M):
  z=[s.split('|') for s in statements.splitlines() if s.startswith(name+'|')]
  if z:
   _,what,why=z[0];out.append(dict(name=name,plain=what,why_it_matters=why,file=str(f)))
assert len(out)==len(statements.splitlines());Path('theorems.json').write_text(json.dumps(out,indent=1))
Path('open.json').write_text(json.dumps(['Translation scores count exact fields on short excerpts, including changes we made. A refusal counts against the score. The language count is how many we tried.','We tested 17 language labels together. The population bands come from one table. The word tests use copies, not a second authentic edition.','A blind reader checked 64 questions and 16 wrong controls. The proof checker then confirmed 33 clear results and 31 planted signals. This is not a test for legal errors.','No field count yet. Zero does not mean the law is free of errors.','The limits are first failures on particular generated questions. Other shapes can fail much earlier.'],indent=1))
