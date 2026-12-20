"""Apply unchanged box.grid to the two frozen population cores. No proof hints supplied.
SMT parsers for row transport only; no instance generation or solver.check.
"""
import z3, time, ptguard, box
from ir import Program, Atom, Linear, Var, Counter

def rows(rec):
 p=rec['projection']; c=p['steps']['core']; terms=c['terms']
 fs=z3.parse_smt2_string(p['header']+''.join('(assert '+p['assertions'][k]+')\n'for k in terms))
 n=len(rec['rows']); ids={f'{name}_{i}':j*n+i for j,name in enumerate(['principal','alternate']) for i in range(n)}
 def add(t,r,k):
  if z3.is_int_value(t):r[-1]+=k*t.as_long()
  elif z3.is_const(t):r[ids[str(t)]]+=k
  elif z3.is_add(t):
   for y in t.children():add(y,r,k)
  else:
   assert z3.is_mul(t); a,b=t.children()
   if not z3.is_int_value(a):a,b=b,a
   add(b,r,k*a.as_long())
 def visit(t):
  if z3.is_and(t) or z3.is_or(t):
   args=[u for u in t.children() if not z3.is_or(t) or not z3.is_false(u)]
   assert z3.is_and(t) or len(args)==1
   for y in args:yield from visit(y)
  else:
   a,b=t.children();assert z3.is_eq(t) or z3.is_le(t) or z3.is_ge(t)
   for k in ([1,-1] if z3.is_eq(t) else [1] if z3.is_le(t) else [-1]):
    r=Counter();add(a,r,k);add(b,r,-k)
    yield [r[-1],[[i,v]for i,v in sorted(r.items())if i!=-1 and v]]
 x=dict(core=c['sha256'],labels=[],inputs=[])
 for tag,t in zip(terms,fs,strict=True):
  for row in visit(t):x['labels'].append(tag);x['inputs'].append(row)
 ptguard.match(x,rec)
 return x['inputs']

def challenge(rec):
 data=rows(rec)
 class Matrix:
  vars=Program.vars
 p=Matrix();p.atoms={}
 def v(i):return Var('slate',f'x{i:03}','people')
 for j,(c,ts) in enumerate(data):
  # lhs <= lhs - sum k*x - c. Check exact round trip too.
  a=v(ts[0][0]);rhs=Linear(((1,a),)+tuple((-k,v(i))for i,k in ts),-c)
  p.atoms[str(j)]=atom=Atom(None,'integer',a,'<=',rhs)
  assert box.row(atom)==('<=',tuple((k,v(i))for i,k in ts),-c)
 start=time.process_time();answer=box.grid(p,list(p.atoms),budget=300)
 print(len(data),answer,'CPU',round(time.process_time()-start,3),flush=True)

if __name__=='__main__':
 for r in ptguard.originals():challenge(r)
