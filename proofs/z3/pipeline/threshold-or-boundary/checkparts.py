# proof-id: pf-d7c2f3b70038
from z3 import Sum,Int, Solver,sat,unsat
import subprocess
for i,parts,n in [(25,[1,9,8,4,3,6,5,4,3],43),(49,[4,1,1,6],12),(20,[30,6],36),(46,[3],3),(30,[4],4)]:
 vals=[Int('v'+str(j))for j in range(len(parts))]
 def test(v):
  s=Solver();s.add(*[x==a for x,a in zip(vals,parts)]);s.add(Sum(vals)==v);return s.check()
 changed={30:14,46:5}.get(i,n+1)
 other=int(subprocess.check_output(['awk','BEGIN{print '+'+'.join(map(str,parts))+'}']))
 assert other==n and test(n)==sat and test(changed)==unsat
 print(i,parts,other,'fits',changed,'does not fit')
