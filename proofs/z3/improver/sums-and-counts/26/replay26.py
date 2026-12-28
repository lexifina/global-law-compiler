# proof-id: pf-978987203113
"""Poland, Tarczyn, seniors' council, sections 8, 9(1) and 17: does the reserve rule repair the vote? (extends z3s-z3030-190750)
Text: 9(1) if the persons of 8(6) "nie wskażą lub wskażą mniejszą ilość członków niż wymieniona", the vacant places are filled by the students of the
university of the third age; 17(1) the two candidates with the most votes are elected.
Encoded: p elected from group 5, q from group 6, f places filled under 9(1). Narrow reading: 9(1) counts nominations, so f = 0 after a vote. Broad
reading: 9(1) counts elected members, so f can be anything up to 3 - q.
Assumed: as in the proof this extends.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

p, q, f = Ints('p q f'); facts = [p >= 0, q >= 0, f >= 0]; need = And(p == 2, q + f == 3)
narrow, broad = f == 0, f <= If(q < 3, 3 - q, 0); pool, each = p + q == 2, And(p == 2, q == 2)
check('narrow reading: sections 8 and 17 cannot both be kept, with one vote or with one per group', 'unsat', facts, narrow, Or(pool, each), need)
always('broad reading, one vote: they can exactly when both elected candidates come from group 5', Exists([f], And(f >= 0, broad, need)) == (p == 2), p >= 0, q >= 0, pool)
always('and then the three places of the older residents all go to the students', f == 3, facts, broad, pool, need)
always('broad reading, one vote per group: they can, with one place for the students', Exists([f], And(f >= 0, broad, need)), p >= 0, q >= 0, each)
always('and with exactly one', f == 1, facts, broad, each, need)
control('one vote, both elected from group 6: not even the broad reading helps', 'unsat', facts, broad, pool, q == 2, need)
control('17(1) with five candidates: the narrow reading is enough', 'sat', facts, narrow, p + q == 5, need)
done()
