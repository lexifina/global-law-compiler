# proof-id: pf-daf4024b7d82
# IMPROVER #21: NO Grunnloven 59(3)-(4) / valgloven 11-7, 11-8: compensatory seats, exact condition + pairs.
import sys, os, z3
pass  # a local setup line (host or path) is not published
from wll_z3 import check_sat, overhang_conservation
memo = '--replay' not in sys.argv
JOB = 'IMPROVER-21'
out = []
c = overhang_conservation(n=6, job=JOB, use_memo=memo)
out.append(('conservation: kept parties always take exactly 169-150 = 19; some party always kept', c['conserved'] and c['nonempty']))

def poll(parties, blanks=0, constitution=False):
    """parties: (registered, lists_in_all_19, votes). Gate: 4 % of party-distributed votes (Act) or of approved
    votes incl. blanks (Constitution). Completion: C_i >= 0, C_i = 0 unless gated, sum 19 (a gated party has a
    list in every district, so one seat per district is always placeable)."""
    T = sum(v for _, _, v in parties) + (blanks if constitution else 0)
    C = [z3.Int('C%d' % i) for i in range(len(parties))]
    A = [x >= 0 for x in C] + [z3.Sum(C) == 19]
    for i, (reg, alld, v) in enumerate(parties):
        if not (reg and alld and 25 * v >= T): A.append(C[i] == 0)
    return check_sat(A, show=C, job=JOB, tag='no59-pair', use_memo=memo)[0]

pairs = [
 ('P1 lead: only an unregistered group, lists in all 19', poll([(False, True, 1900)]), 'unsat'),
 ('P2 same group registered', poll([(True, True, 1900)]), 'sat'),
 ('P3a registered Y in all 19 at exactly 4 % (400 of 10000)', poll([(False, True, 9600), (True, True, 400)]), 'sat'),
 ('P3b Y one vote below (399 of 10000)', poll([(False, True, 9601), (True, True, 399)]), 'unsat'),
 ('P4 registered Z with 100 % but lists in 18 districts', poll([(True, False, 10000)]), 'unsat'),
 ('P4b registered parties only, none in all 19 at 4 %: Z 18 lists 9700, Y all 19 at 300', poll([(True, False, 9700), (True, True, 300)]), 'unsat'),
 ('P5 Act denominator (party votes): Y 400 of 10000 + 10 blanks', poll([(False, True, 9600), (True, True, 400)], blanks=10), 'sat'),
 ('P5 Constitution denominator (approved incl. blanks): same poll', poll([(False, True, 9600), (True, True, 400)], blanks=10, constitution=True), 'unsat'),
]
for name, got, exp in pairs: out.append((f'{name}: {got} (expected {exp})', got == exp))
ok = all(x for _, x in out)
for line, x in out: print('OK ' if x else 'BAD', line)
print('ALL OK' if ok else 'FAIL')
