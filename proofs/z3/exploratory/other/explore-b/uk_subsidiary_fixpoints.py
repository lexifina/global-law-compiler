# proof-id: pf-81b3c164328f
"""United Kingdom, Companies Act 2006 section 1159(1)(a) and Schedule 6: who is a subsidiary when companies hold shares in each other?
Text: 1159(1) "holds a majority of the voting rights in it ... or if it is a subsidiary of a company that is itself a subsidiary of that other company"; Schedule 6 paragraph 8(1):
rights held by subsidiaries count as held by the holding company; 9: "reduced by any rights held by the company itself"; 10: rights treated as held count for the other paragraphs.
Encoded: h[z][y] = share of the votes in y held by company z, any real numbers; R[x][y] = y is a subsidiary of x; a reading is any R that the rule reproduces from R itself.
Proper: no two companies are subsidiaries of each other. Assumed: only limb (a); no nominees, security or fiduciary holdings (paragraphs 5 to 7).
Found: without circular holdings one proper reading, for any number of companies; with them two or more from three companies on.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from fractions import Fraction as Fr
import itertools
from z3 import *
from claim import always, check, control, done, equal


def build(n, acyclic=False, tag=''):
    h = [[RealVal(0) if z == y or acyclic and z > y else Real(f'h{tag}_{z}_{y}') for y in range(n)] for z in range(n)]
    return h, [h[z][y] >= 0 for y in range(n) for z in range(n) if z != y] + [Sum([h[z][y] for z in range(n)]) <= 1 for y in range(n)]


def rel(n, tag): return [[Bool(f'R{tag}_{x}_{y}') if x != y else BoolVal(False) for y in range(n)] for x in range(n)]


def rule(n, h, R, x, y):
    votes = h[x][y] + Sum([If(R[x][z], h[z][y], 0) for z in range(n) if z not in (x, y)] + [RealVal(0), RealVal(0)]); left = 1 - Sum([If(R[y][z], h[z][y], 0) for z in range(n) if z != y] + [RealVal(0)])
    return Or([votes > left / 2] + [And(R[x][k], R[k][y]) for k in range(n) if k not in (x, y)])


def reading(n, h, R): return And([R[x][y] == rule(n, h, R, x, y) for x in range(n) for y in range(n) if x != y])


def proper(n, R): return And([Not(And(R[x][y], R[y][x])) for x in range(n) for y in range(x)])


def differ(n, R, S): return Or([R[x][y] != S[x][y] for x in range(n) for y in range(n) if x != y])


def readings(H):
    """All proper readings of a network given in numbers, by trying every relation: independent of the solver."""
    n = len(H); pairs = [(x, y) for x in range(n) for y in range(n) if x != y]; out = []
    for bits in itertools.product((False, True), repeat=len(pairs)):
        R = {p for p, b in zip(pairs, bits) if b}
        if any((y, x) in R for x, y in R): continue
        if all(((x, y) in R) == (2 * (H[x][y] + sum(H[z][y] for z in range(n) if (x, z) in R and z != y)) > 1 - sum(H[z][y] for z in range(n) if (y, z) in R) or any((x, k) in R and (k, y) in R for k in range(n))) for x, y in pairs): out.append(sorted(R))
    return out


if __name__ == '__main__':
    # any number of companies, no circular holdings: number them so that z holds in y only if z < y. V(i, x, y), B(i, y) stand for the two sums of reading i.
    I = IntSort(); R = [Function(f'R{i}', I, I, BoolSort()) for i in (0, 1)]; V = [Function(f'V{i}', I, I, RealSort()) for i in (0, 1)]; B = [Function(f'B{i}', I, RealSort()) for i in (0, 1)]
    x, y, k, a, b = Ints('x y k a b')
    # step 1: take the lowest y that is a subsidiary of a higher-numbered x, and x with no company between; the finite order guarantees both exist
    link = [x > y, R[0](x, y), V[0](x, y) > B[0](y) / 2, B[0](y) >= 0]                      # nobody between, so the votes decide
    some = Implies(V[0](x, y) > 0, And(R[0](x, k), k < y))                                  # x > y holds nothing in y itself; votes come from a subsidiary k below y
    check('step 1, without the choice of y, can hold', 'sat', link, some)
    check('step 1: in a proper reading no company is a subsidiary of a higher-numbered one', 'unsat', link, some, ForAll([a, b], Implies(And(R[0](a, b), b < y), a < b)))
    # step 2: two readings that agree below y, and at y for every company above x, agree at (x, y): the sums run over companies below y only
    same = [x < y, ForAll([a, b], Implies(b < y, R[0](a, b) == R[1](a, b))), ForAll([a], Implies(And(a > x, a < y), R[0](a, y) == R[1](a, y))), Implies(ForAll([b], Implies(b < y, R[0](x, b) == R[1](x, b))), V[0](x, y) == V[1](x, y)), B[0](y) == 1, B[1](y) == 1]
    chain = lambda i: Or(V[i](x, y) > B[i](y) / 2, Exists([k], And(x < k, k < y, R[i](x, k), R[i](k, y))))
    check('step 2: two proper readings never differ', 'unsat', same, chain(0) != chain(1))
    control('step 2 fails if the two sums could differ', 'sat', x < y, V[0](x, y) > B[0](y) / 2, Not(V[1](x, y) > B[1](y) / 2), B[0](y) == 1, B[1](y) == 1)
    for n in (2, 3, 4, 5):                                                                  # the same with the sums written out
        h, c = build(n, True); P, Q = rel(n, 'a'), rel(n, 'b')
        check(f'{n} companies, no circular holdings: two proper readings', 'unsat', c, reading(n, h, P), reading(n, h, Q), proper(n, P), proper(n, Q), differ(n, P, Q))
    for n, want in ((2, 'unsat'), (3, 'sat')):
        h, c = build(n); P, Q = rel(n, 'a'), rel(n, 'b')
        check(f'{n} companies, any holdings: two proper readings', want, c, reading(n, h, P), reading(n, h, Q), proper(n, P), proper(n, Q), differ(n, P, Q))
    always('from three companies on, "everybody is a subsidiary of everybody" is reproduced by the last words of 1159(1) alone', Or([And(k == i, k != x, k != y) for i in range(3)]), x != y, k == If(And(x != 0, y != 0), 0, If(And(x != 1, y != 1), 1, 2)))
    e = lambda cross: [[0, Fr(3, 10), Fr(3, 10)], [0, 0, cross], [0, cross, 0]]
    equal('A holds 30 % of B and of C, which hold 25 % of each other: proper readings', readings(e(Fr(1, 4))), [[], [(0, 1), (0, 2)]])
    equal('with 20 % of each other there is one', readings(e(Fr(1, 5))), [[]], control=True)
    done()
