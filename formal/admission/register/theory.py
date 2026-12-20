"""Shape tests on two copied theory examples; not held law claims."""
from pathlib import Path
import json,hashlib,z3 as z
text=Path('proofs/register/shapes.txt').read_bytes();out={}
for (num,line) in zip([915,1047],text.decode().splitlines(),strict=True):
 goal,=z.parse_smt2_string(line)
 if num==915:
  x,y=z.Ints('spoken digits');pairs=[(x==25,y==25),(x==25,y==24)];dels=[(x==25,)]
 else:
  x,y,d=z.Bools('A B disjoint');pairs=[(x,y,d==z.Not(z.And(x,y))), (x,y,d)];dels=[(x,y)]
 def run(facts):
  s=z.Solver();s.add(*facts);b=str(s.check());r={}
  for k,g in [('plus',goal),('minus',z.Not(goal))]:
   s.push();s.add(g);a=s.check();r[k]=[str(a),str(s.model()) if a==z.sat else None];s.pop()
  return dict(box=b,**r)
 tests=[run(f) for f in [[],*pairs,*dels]]
 assert [t['plus'][0] for t in tests]==['sat','unsat','sat','sat']
 assert [t['minus'][0] for t in tests]==['sat','sat','unsat','sat']
 assert all(t['box']=='sat' for t in tests)
 out[num]=dict(literal=line,tests=tests)
Path('proofs/register/shapes.json').write_text(json.dumps(out,indent=2));print(z.get_version_string(),list(out),hashlib.sha256(text).hexdigest())
