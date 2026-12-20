"""Pre-specify wrong substitutions on the checker side. Pick the first
actual pair to refute each. Predictions from direct Python properties only.
Unlike a tactic failure, prove the negation of the altered proposition."""
from certify import *
def wrong(k,a,b):
 # drop head of the stream; swap direction; respect order and multiplicity;
 # ignore alignment; conflate local with global; off by one; first edge only
 return [b[0] not in a[1:],not set(b)>=set(a),a!=b,set(a)!=set(b),
         any(x==y for x,y in zip(a,a[1:])),len(set(a))!=len(a),
         any(x<y for x,y in zip(a,a[1:])),a[0]>a[1]][k]
def render(k,a,b):
 x,y=vec(a),vec(b)
 return [f'absent ({b[0]}:Int) ({x}.drop 1)',f'omitted {y} {x}',f'decide ({x} ≠ {y})',
         f'listsDiffer {x} {y}',f'doubled {x}',f'dupTest {x}',
         f'adj (fun i j => decide (j > i)) {x}',f'adj StreamQ.drop ({x}.take 2)'][k]
if __name__=='__main__':
 frozen();byId={(d['theorem'],i):d for d in elaborations()for i in d['pairs']};proofs=[];lines=['import Queue','open Juris','namespace StreamWrong']
 for k,t in enumerate(TAGS):
  th='Juris.'+t+'_spec';ds=[]
  for p in data('pairs.gz'):
   a,b=p['a'],p['b'];correct=oracle(a,b)[k];falseCheck=wrong(k,a,b)
   if correct==falseCheck:continue
   d=byId[(th,p['id'])];ds.append(dict(pair=p['id'],good=correct,wrong=falseCheck,term=render(k,a,b),application=d))
  print(th,len(ds));need(ds,th);case=ds[0];proofs.append(case);d=case['application'];w=case['term'];g=d['call'];rhs=d['spec'];bad=t+'Wrong'
  lines += [f'#print axioms {th}',f'theorem {bad} : ¬ ({w} = true ↔ ({rhs})) := by',
   f'  have eq := {th} {g}',f'  intro altered']
  if case['good']:lines += [f'  exact (by decide : ¬ {w} = true) (altered.mpr (eq.mp (by decide)))']
  else:lines += [f"  have h := eq.mpr (altered.mp (by decide))", "  revert h", "  decide"]
  lines += [f'#print axioms {bad}']
 lines+=['end StreamWrong'];replay('attacks8.gz',proofs);s='\n'.join(lines)+'\n';f=Path('Attacks8.lean')
 if sys.argv[1:]==['write']:need(not f.exists(),str(f));f.write_text(s)
 need(f.read_text()==s,'source mismatch')
