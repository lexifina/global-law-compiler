"""proofimp-z3-20261217-1105
Run from group root. Supplemental all-input reduction, not a new admission.
"""
import ast,sys,json
from pathlib import Path as P
from hashlib import sha256
assert __debug__
H=lambda d:sha256(d).hexdigest()
R=P('reduction')
def pin(path,digest):
 b=P(path).read_bytes();assert H(b)==digest,path;return b
pin('manifest.jsonl','959c707cca860e33c1777434fe10e2b1fe871b29bc2bed9991f4c34e07c80fc5')
pin('credit.py','2894c9ed5febaeeb2a8428cfd883c232f18e04014a22f094b686dbe6497f475d')
pin('../tools/pin_projection1.py','50a6ad07daedfd6063bfeada6d30cfa5e4a21a18a376982ba223c6f8e9396aab')
sys.path[:0]=['.','../tools']
from pin_projection1 import projected
from credit import direct
fn=direct()
method=pin('../../../register/method.py','1d8bfa35870ecb49ef775980d2cc1354c598237e7b2ce3e15b420ff510a7b38b')
tree=ast.parse(method)
def expr(k):
 n,=[n.value for n in ast.walk(tree) if isinstance(n,ast.Assign) and n.lineno==49 and any(isinstance(t,ast.Name) and t.id==k for t in n.targets)];return n
f=expr('f');arm=f.elts[2];assert len(f.elts)==3 and ast.unparse(arm.slice)=='j'
assert [ast.unparse(t) for t in [*f.elts[:2],arm.value.elts[1]]]==['a == x','c == y','a != c']
assert b"a,c=z.Ints('a b')" in method and b"op=['same','unique'," in method
assert ast.unparse(expr('ans'))=='str(s.check(*f))' and ast.unparse(expr('truth').value.elts[1])=='x == y'
producer=pin('../../../../detect/replay.py','1829c300e50dd7074263cd1efa6b0210f05bfd5b467791d0ceb648cc6b28a98e')
assert b"s.add(a==x,b==y,{'same':a==b,'unique':a!=b," in producer and b'return result==z.unsat' in producer
# Free integer parameters x,y: search for even one input where the emitted bit
# differs from direct equality, not one witness with arbitrary unpinned locals.
terms=['(= a x)','(= b y)','(distinct a b)']
header='(set-logic LIA)\n(declare-const x Int)\n(declare-const y Int)\n(define-fun plain () Bool (= x y))\n'
def disagree(atoms):return '(xor plain (not '+projected(atoms)+'))'
# Background reachability for two sign classes. Each controlled edit is local.
T=[('equal pins feasible','(and (= x y) '+projected(terms[:2])+')','sat'),
   ('different pins feasible','(and (distinct x y) '+projected(terms[:2])+')','sat'),
   ('any integer counterexample',disagree(terms),'unsat'),
   ('rename and flip operand order','(xor plain (forall ((v Int) (u Int)) (=> (and (= y v) (= x u)) (= v u))))','unsat')]
for j in range(3):
 T.append(('delete '+terms[j],'(and (= x 0) (= y 0) '+disagree(terms[:j]+terms[j+1:])+')','sat'))
T.append(('replace non-equality by equality','(and (= x 0) (= y 1) '+disagree(terms[:2]+['(= a b)'])+')','sat'))
stream=header;db={}
for label,body,answer in T:
 q='(assert '+body+')\n(check-sat)\n';k=H((header+q).encode());assert k not in db
 db[k]=dict(index=len(db),label=label,expected=answer)
 stream+='(push 1)\n'+q+'(pop 1)\n'
stream=stream.encode()
if sys.argv[1:]==['emit']:
 sys.stdout.buffer.write(stream);sys.exit()
assert sys.argv[1:]==['check'] and stream==(R/'project.smt2').read_bytes()
out=(R/'project.out').read_bytes()
for entry,v in zip(db.values(),out.decode().splitlines(),strict=True):
 assert entry['expected']==v;entry['observed']=v
for j,(a,b) in enumerate([(1,0),(0,1),(0,0)]):
 assert [a==0,b==0,a!=b]==[i!=j for i in range(3)] and fn(0,0)
assert not fn(0,1) and 0!=1
# For any live pair, {x,y,x+1,y+1} suffices here: equality types of pins,
# distinctness and all three single deletions have witnesses in that set.
from itertools import product
rows=list(map(json.loads,open('evidence.jsonl')));counts=[0,0]
for e in rows:
 x,y=e['background'];domain={x,y,x+1,y+1}
 vals=[(a==x,b==y,a!=b) for a,b in product(domain,repeat=2)]
 assert all(any(all(v[:i]+v[i+1:]) for v in vals) for i in range(3))
 assert fn(x,y)==e['flag']==(not any(map(all,vals))); counts[int(e['flag'])]+=1
assert counts==[52,26]
print(json.dumps(dict(script='project.py',bound_operation='unique',stream=H(stream),response=H(out),cache=db,
 binary='1bfaf5bbe81fd0b7800500ee08eef426aaabe18f8b9c4c4c32adffcd72f86cd5',false_true=counts),sort_keys=True,indent=2))
