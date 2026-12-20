"""Build a single symbolic induction-step challenge.
Run with pinned plain program in variable `source` via stdin; no I/O on solver host.
"""
import hashlib, json, itertools, z3 as z
assert __debug__ and z.get_version_string()=='4.15.4'
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
assert sha(source)=='62b36289b8c456a5a320377acb13c2630f687a87cac0a5c996e90ba1e01c99d6'
mod={'__name__':'plain_module'}
exec(compile(source,'plain_circle_a1.py','exec'),mod)
advance,points,coverage=[mod[k] for k in ('advance','points','coverage')]
pairs=list(itertools.product((0,1),repeat=2))
# Validate interval fold generators. Union is OR: membership is distributive over OR.
assert coverage([])==0
for u,v in ((0,0),(0,1),(1,1)):
    mask=coverage([[u,v]])
    assert mask==sum(1<<x for x in (0,1) if u<=x<=v)
    for pre in [[],[[0,0]],[[1,1]],[[0,1]]]:
        assert coverage(pre+[[u,v]])==coverage(pre)|mask
# Use the actual decoder on every possible state; do not ask Z3 to model Python iterators.
table={(d,o):points((d,o)) for d,o in itertools.product(range(4),repeat=2)}
assert mod['compute'](())==((0,1),(0,1))
for d,o in table:
    for fs in table[d,o]:assert tuple(sorted(set(fs)))==fs and set(fs)<={0,1}
D,O,Y,N=z.BitVecs('D O Y N',2); F=z.Bool('invert');I=z.If(F,z.BitVecVal(3,2),z.BitVecVal(0,2))
bit=lambda word,x:z.Extract(x,x,word)==1
# Build decoder relation directly from concrete function outputs.
def decoded(state,x,b):
    d,o=state
    return z.Or(*[z.And(d==a,o==h) for (a,h),p in table.items() if b in p[x]])

def image(state,x,b):
    d,o=state
    return z.Xor(z.And(bit(d,x),bool(b)),bit(o,x))

def reference(x,b):
    return z.If(bit(Y,x),True,z.If(bit(N,x),False,z.Xor(image((D,O),x,b),F)))

clean=advance((D,O),(Y,N,I))
# Equivalent rewrite: discard no-guards wherever yes already applies.
twin=advance((D,O),(Y,N & ~Y,I))
# Two faults: no wins at an overlap; fallback never inverts.
priority=advance((D,O),(Y & ~N,N,I))
fallback=advance((D,O),(Y,N,z.BitVecVal(0,2)))

def challenge(state):
    failures=[]
    for x,b in pairs:
        expected=reference(x,b)
        failures.extend([image(state,x,b)!=expected,
                         decoded(state,x,b)!=(expected==bool(b)),
                         decoded((D,O),x,b)!=(image((D,O),x,b)==bool(b))])
    return z.Or(*failures)

# Each check is a search over all two-bit maps and guard masks, not per input.
queries=[('background',z.BoolVal(True)),('program',challenge(clean)),('twin',challenge(twin)),
         ('no_first',challenge(priority)),('ignore_flip',challenge(fallback))]
# Emit a reproducible incremental script with single declarations and no solver-produced answers.
decls='(set-logic QF_BV)\n'+''.join('(declare-const '+v+' (_ BitVec 2))\n' for v in ['D','O','Y','N'])+'(declare-const invert Bool)\n'
script=decls
for name,q in queries:
    script+='; '+name+'\n(push 1)\n(assert '+q.sexpr()+')\n(check-sat)\n'
    if name in ['no_first','ignore_flip']:script+='(get-value (D O Y N invert))\n'
    script+='(pop 1)\n'
print(script+'(exit)')
