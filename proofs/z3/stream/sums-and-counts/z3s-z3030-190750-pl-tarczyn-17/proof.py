# proof-id: pf-17b47e4fafa4
"""Poland, Tarczyn, resolution XII/97/24, statute of the seniors' council, sections 8 and 17: the vote elects two where five are needed.
Text: 8 "Rada Seniorów liczy 13 członków, w tym: ... 5) 2 członków" put forward by associations, "6) 3 członków" put forward by older residents;
17(1) "Do Rady Seniorów wybranych zostaje 2 kandydatów, którzy w głosowaniu otrzymali kolejno największą liczbę głosów".
17(2) speaks of the limits of 8(5) and 8(6), so the vote is meant to fill both groups.
Encoded: p elected from group 5 and q from group 6, any numbers of candidates. Two readings of 17(1): two in all, or two from each group.
Assumed: a vote is held, that is, both groups have more candidates than seats (section 14(1)); section 9(1) fills only missing nominations, not
missing seats after a vote. The number of clubs (one member each, 8(4)) is free.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

p, q, e, clubs, r5, r6 = Ints('p q elected_each clubs need5 need6'); facts = [p >= 0, q >= 0, clubs >= 0]; need = [p == 2, q == 3]
pool, each = p + q == e, And(p == e, q == e)
always('for all seat numbers: one vote for two groups fits only if it elects their sum', e == r5 + r6, p + q == e, p == r5, q == r6)
always('for all seat numbers: a vote per group fits only if both groups have the same number', r5 == r6, p == e, q == e, p == r5, q == r6)
check('two in all: groups 5 and 6 cannot get 2 and 3', 'unsat', facts, pool, e == 2, need)
check('two from each group: group 6 cannot get 3', 'unsat', facts, each, e == 2, need)
check('not even as minimum numbers', 'unsat', facts, Or(pool, each), e == 2, p >= 2, q >= 3)
size = 6 + clubs + p + q
check('13 members as section 8 sets them means exactly two clubs', 'unsat', facts, need, size == 13, clubs != 2)
check('two in all: with two clubs the council has 10 members', 'unsat', facts, pool, e == 2, clubs == 2, size != 10)
check('two from each group: with two clubs it has 12', 'unsat', facts, each, e == 2, clubs == 2, size != 12)
control('17(1) with five in all', 'sat', facts, pool, e == 5, need, clubs == 2, size == 13)
control('section 8 without section 17', 'sat', facts, need, clubs == 2, size == 13)
control('section 17 without section 8', 'sat', facts, each, e == 2)
done()
