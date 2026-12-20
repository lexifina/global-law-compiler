# proof-id: pf-ccf5303af26d
import sys, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from uk_subsidiary_fixpoints import *
from z3 import Solver, sat, unsat, RealVal
res = []
for n in (7, 8):
    h, c = build(n, tag="x")
    for z in range(n):
        for y in range(n):
            if z >= y and z != y: c.append(h[z][y] == 0)
    R1, R2 = rel(n, "a"), rel(n, "b")
    s = Solver(); s.add(*c, fixpoint(n, h, R1), fixpoint(n, h, R2), proper(n, R1), proper(n, R2), differ(n, R1, R2))
    res.append((f"T2 acyclic n={n} refute", s.check()))
# positive control: every acyclic 6-company network has a proper reading (refute: none exists is not checkable directly; show one exists for a symbolic network)
n = 6; h, c = build(n, tag="p")
for z in range(n):
    for y in range(n):
        if z >= y and z != y: c.append(h[z][y] == 0)
R = rel(n, "p"); s = Solver(); s.add(*c, fixpoint(n, h, R), proper(n, R), R[0][5]); res.append(("control acyclic n=6 reading with 0 holding 5 exists", s.check()))
# threshold family: A holds a in B and C, cross c; two readings iff a <= 1/2 < a + c
from z3 import Real, And, Not
a, cc = Real("a"), Real("c")
H = [[0, a, a], [0, 0, cc], [0, cc, 0]]
h = [[(H[z][y] if not isinstance(H[z][y], int) else RealVal(0)) for y in range(3)] for z in range(3)]
R1, R2 = rel(3, "a"), rel(3, "b")
dom = And(a >= 0, cc >= 0, a + cc <= 1)
two = And(fixpoint(3, h, R1), fixpoint(3, h, R2), proper(3, R1), proper(3, R2), differ(3, R1, R2))
s = Solver(); s.add(dom, two, Not(And(a <= RealVal(1)/2, a + cc > RealVal(1)/2))); res.append(("family: two readings only if a<=1/2<a+c (refute)", s.check()))
s = Solver(); s.add(dom, a <= RealVal(1)/2, a + cc > RealVal(1)/2, Not(two))
# Not(two) with free R1,R2 is not a refutation of existence; instead fix R1 = empty, R2 = {(0,1),(0,2)}
from z3 import BoolVal
E = [[BoolVal(False)]*3 for _ in range(3)]
G = [[BoolVal(False)]*3 for _ in range(3)]; G[0][1] = BoolVal(True); G[0][2] = BoolVal(True)
s = Solver(); s.add(dom, cc <= RealVal(1)/2, a <= RealVal(1)/2, a + cc > RealVal(1)/2, Not(And(fixpoint(3, h, E), fixpoint(3, h, G))))
res.append(("family: if a<=1/2<a+c and c<=1/2 then both [] and {(A,B),(A,C)} are readings (refute)", s.check()))
for r in res: print(*r)
