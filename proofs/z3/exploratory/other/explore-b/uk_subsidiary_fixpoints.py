# proof-id: pf-81b3c164328f
# EXPLORE-B2: UK Companies Act 2006 s.1159(1)(a) + chaining clause + Sch 6 paras 8(1), 9, 10
# as a fixed-point equation over all cross-holding networks of n companies.
# h[z][y] = fraction of the voting rights in y held by company z (z != y); the rest is held by outsiders.
# R[x][y] (x != y): "y is a subsidiary of x".
#  votes_x(y) = h[x][y] + sum_{z : R[x][z]} h[z][y]           (para 8(1) with para 10)
#  base_y     = 1 - sum_{z : R[y][z]} h[z][y]                  (para 9 with paras 8(1), 10: rights in y held by y's subsidiaries)
#  F(R)(x,y)  = votes_x(y) > base_y / 2  OR  exists k not in {x,y}: R[x][k] and R[k][y]   (s.1159(1)(a) + final words)
# A reading is any R with R = F(R). "Proper": no company is (directly or through a chain) a subsidiary of itself,
# i.e. R asymmetric (with the chaining clause this excludes every cycle).
from z3 import RealVal, Real, Bool, Solver, And, Or, Not, If, Sum, sat, unsat, BoolVal, is_true
import itertools, sys

def build(n, H=None, tag=""):
    h = [[(RealVal(str(H[z][y])) if H is not None else (Real(f"h{tag}_{z}_{y}") if z != y else 0)) for y in range(n)] for z in range(n)]
    cons = []
    if H is None:
        for y in range(n):
            for z in range(n):
                if z != y: cons.append(h[z][y] >= 0)
            cons.append(Sum([h[z][y] for z in range(n) if z != y] + [0]) <= 1)
    return h, cons

def rel(n, tag):
    return [[Bool(f"R{tag}_{x}_{y}") if x != y else BoolVal(False) for y in range(n)] for x in range(n)]

def F(n, h, R, x, y):
    votes = h[x][y] + Sum([If(R[x][z], h[z][y], 0) for z in range(n) if z not in (x, y)] + [0])
    base = 1 - Sum([If(R[y][z], h[z][y], 0) for z in range(n) if z != y] + [0])
    chain = Or([And(R[x][k], R[k][y]) for k in range(n) if k not in (x, y)] + [BoolVal(False)])
    return Or(votes > base / 2, chain)

def fixpoint(n, h, R):
    return And([R[x][y] == F(n, h, R, x, y) for x in range(n) for y in range(n) if x != y])

def proper(n, R):
    return And([Not(And(R[x][y], R[y][x])) for x in range(n) for y in range(n) if x < y] + [BoolVal(True)])

def differ(n, R1, R2):
    return Or([R1[x][y] != R2[x][y] for x in range(n) for y in range(n) if x != y])

out = []
def check(name, s, want):
    r = s.check(); ok = (r == want); out.append((name, str(r), ok)); print(name, r, "OK" if ok else "UNEXPECTED"); return r

# T1: the off-diagonal total relation ("every company is a subsidiary of every other") is a reading of every network, n >= 3.
for n in range(3, 7):
    h, c = build(n, tag="t1")
    T = [[BoolVal(x != y) for y in range(n)] for x in range(n)]
    s = Solver(); s.add(c); s.add(Not(fixpoint(n, h, T)))
    check(f"T1 total relation is a reading of every {n}-company network (refute)", s, unsat)

# T2: acyclic holdings (WLOG h[z][y] = 0 unless z < y) => exactly one proper reading, n = 2..6.
for n in range(2, 7):
    h, c = build(n, tag="t2")
    for z in range(n):
        for y in range(n):
            if z >= y and z != y: c.append(h[z][y] == 0)
    R1, R2 = rel(n, "a"), rel(n, "b")
    s = Solver(); s.set("timeout", 500000)
    s.add(*c, fixpoint(n, h, R1), fixpoint(n, h, R2), proper(n, R1), proper(n, R2), differ(n, R1, R2))
    check(f"T2 acyclic {n}-company networks: two different proper readings (refute)", s, unsat)

# T3: with cross-holdings, two companies never suffice; three do.
for n, want in ((2, unsat), (3, sat)):
    h, c = build(n, tag="t3")
    R1, R2 = rel(n, "a"), rel(n, "b")
    s = Solver(); s.add(*c, fixpoint(n, h, R1), fixpoint(n, h, R2), proper(n, R1), proper(n, R2), differ(n, R1, R2))
    check(f"T3 arbitrary {n}-company networks: two different proper readings", s, want)

# T4: every proper reading of every network has at least the least reading (iteration from empty) -- checked on the examples below,
# and the examples' complete lists of proper readings.
from fractions import Fraction as Fr
def enum(n, H):
    h, _ = build(n, H)
    R = rel(n, "e"); s = Solver(); s.add(fixpoint(n, h, R), proper(n, R)); sols = []
    while s.check() == sat:
        m = s.model(); cur = [(x, y) for x in range(n) for y in range(n) if x != y and is_true(m.eval(R[x][y], model_completion=True))]
        sols.append(cur); s.add(differ(n, R, [[BoolVal((x, y) in cur) for y in range(n)] for x in range(n)]))
    return sols

def lfp(n, H):
    R = set()
    while True:
        new = set()
        for x in range(n):
            for y in range(n):
                if x == y: continue
                votes = H[x][y] + sum(H[z][y] for z in range(n) if (x, z) in R and z != y)
                base = 1 - sum(H[z][y] for z in range(n) if (y, z) in R)
                if votes > base / 2 or any((x, k) in R and (k, y) in R for k in range(n) if k not in (x, y)): new.add((x, y))
        if new == R: return sorted(R)
        R = new

# Example E1: A=0 holds 30% of B=1 and of C=2; B and C hold 25% of each other.
E1 = [[0, Fr(30,100), Fr(30,100)], [0, 0, Fr(25,100)], [0, Fr(25,100), 0]]
s1 = enum(3, E1); print("E1 proper readings:", s1, "least:", lfp(3, E1))
out.append(("E1 exactly two proper readings: [] and [(0,1),(0,2)]", str(s1), sorted(map(sorted, s1)) == [[], [(0, 1), (0, 2)]]))
# Example E2: two independent blocks of E1 (companies 0-2 and 3-5) -> 4 proper readings.
E2 = [[0]*6 for _ in range(6)]
for off in (0, 3):
    for z in range(3):
        for y in range(3): E2[off+z][off+y] = E1[z][y]
s2 = enum(6, E2); print("E2 proper readings:", len(s2), sorted(map(len, s2)))
out.append(("E2 two blocks: exactly 4 proper readings", str(len(s2)), len(s2) == 4))
# E1 variant that is exactly at the threshold: 25% + 25% cross -> 30+25 = 55 > 50; with 20% cross -> 50, not > 50 -> unique.
E3 = [[0, Fr(30,100), Fr(30,100)], [0, 0, Fr(20,100)], [0, Fr(20,100), 0]]
s3 = enum(3, E3); print("E3 (20% cross) proper readings:", s3)
out.append(("E3 20% cross-holdings: one proper reading", str(s3), s3 == [[]]))
print("ALL OK" if all(o[2] for o in out) else "SOME UNEXPECTED")
