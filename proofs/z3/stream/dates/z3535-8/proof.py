# proof-id: pf-a1860d86b346
"""Run python3 proof.py SEED beside prereg/8.md. Requires z3-solver 4.16.0 or later.
Question: existence of the extra §87(2) revision event, not whether a family gets paid.
Overapproximate personal eligibility, elapsed years and amount by permitting every
listed operation at any time. Thus even an already increased disability pension,
a hypothetical pension and a posthumous adjustment are not excluded by dates.
The only closed domain is the acts of addition prescribed by the cited subsection.
"""
import sys,hashlib,pathlib,z3 as z
b=pathlib.Path('prereg/8.md').read_bytes()
assert hashlib.sha256(b).hexdigest()=='5b0738dff5ded149f115730ca8646b8cac5e1f8cefcef068c638af5f0fab006a'
text=b.decode(); seed=int(sys.argv[1]);print('seed',seed,z.get_version_string())
# Registered quotations, one blank line per live subsection; no list in §84.
p84=text.split('laki/2006/395/pykala-084.md')[1].split('\np:')[0].strip().split('\n\n')[1:]
assert len(p84)==5
starts=['Perhe-eläke määrätään','Jos edunjättäjä ei kuollessaan saanut','Perhe-eläkkeen perusteessa ei oteta huomioon','Jos edunjättäjä oli kuollessaan täyttänyt','Jos edunjättäjä oli kuollessaan työkyvyttömyyseläkkeellä']
assert all(p.startswith(s) for p,s in zip(p84,starts))
# All five §84 paragraphs, including both increase branches of (5).
quotes=['eläkkeeseen lisätään edunjättäjän eläkkeellä ollessaan ansaitsema eläke',
'jos hän olisi tullut täyteen työkyvyttömyyseläkkeeseen oikeuttavassa määrin työkyvyttömäksi',
'Perhe-eläkkeen perusteessa ei oteta huomioon 92–94 §:n mukaista edunjättäjän eläkkeen vähennystä.',
'kuolinpäivään mennessä tämän lain mukaan karttunut eläke',
'maksussa olevaan perhe-eläkkeeseen lisätään kertakorotus']
for q,p in zip(quotes,p84):assert q in p,q
assert 'kertakorotus lisätään maksussa olevaan perhe-eläkkeeseen' in p84[4]
assert 'Työntekijän työkyvyttömyyseläkkeeseen lisätään kertakorotus' in text
assert 'perhe-eläkkeen perusteena olevaan työkyvyttömyyseläkkeeseen lisätään 84 §:n 3 momentin mukaisesti kertakorotus' in text
# Event identity: section, subsection, operation, statutory object. The three
# distinct objects are the computation basis, disability pension, family pension.
sec,sub,op,obj=z.Ints('sec sub operation object'); basis,disability,family=range(3)
earned,hypothetical,omit_offset,accrued,increment=range(5)
rows=[(84,1,earned,basis),(84,2,hypothetical,basis),(84,3,omit_offset,basis),
      (84,4,accrued,basis),(84,5,increment,family),(81,1,increment,disability)]
# Even arbitrary events from other sections cannot change what §84 prescribes.
# For the controls, restrict to actual quoted operations, not invented sources.
known=z.Or(*[z.And(sec==s,sub==p,op==a,obj==o) for s,p,a,o in rows])
cited=z.And(sec==84,sub==3); added=op==increment; target=obj==disability
def run(label,claim,expected,domain=known):
 solver=z.Solver(); solver.set(random_seed=seed); solver.add(domain,claim)
 result=solver.check();print(label,result,end=' ');assert result==expected
 print([solver.model().eval(i) for i in (sec,sub,op,obj)] if result==z.sat else '')
run('as_written',z.And(cited,added,target),z.unsat,z.Or(known,sec!=84))
run('object_unrestricted',z.And(cited,added),z.unsat)
run('any_84_paragraph',z.And(sec==84,added,target),z.unsat)
run('ordinal_only_to_5',z.And(sec==84,sub==5,added,target),z.unsat)
run('delete_84_reference',z.And(added,target),z.sat)
run('family_increment_control',z.And(sec==84,added,obj==family),z.sat)
run('paragraph_3_control',z.And(cited,op==omit_offset),z.sat)
