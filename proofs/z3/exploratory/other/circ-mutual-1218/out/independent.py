# proof-id: pf-ec173a5a6da4
"""The general reason behind the two partners of ../../../fixed-point-or-circular-definition/circ-mutual-1218/out/proof.py (rent help, Australia).
Encoded: any rule t that decides one person's case from the other's result, the same for both; x and y the two results, x = t(y), y = t(x).
No law is assumed here. The Australian figures at the end put section 1064 and the rent table of the Social Security Act 1991 into this form.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

yes, no_ = Bools('answer_if_other_paid answer_if_other_not_paid'); x, y, x2, y2 = Bools('x y x2 y2')
t = lambda v: If(v, yes, no_); fits = lambda x, y: And(x == t(y), y == t(x))
several = Exists([x, y, x2, y2], And(fits(x, y), fits(x2, y2), Or(x != x2, y != y2)))
always('two answers fit exactly when the rule depends on the other result', several == (yes != no_))
always('if payment to the other excludes one, exactly one of the two is paid', fits(x, y) == (x != y), no_, Not(yes))
always('if payment to one requires payment to the other, both or neither', fits(x, y) == (x == y), yes, Not(no_))
always('some answer always fits', Exists([x, y], fits(x, y)))
control('a rule that does not look at the other has one answer', 'unsat', yes == no_, fits(x, y), fits(x2, y2), Or(x != x2, y != y2))
d = Real('d'); pay = lambda other: d < If(other, 50, 100)
always('with a cap of 100, or 50 when the other is paid: two answers exactly for a reduction from 50 to below 100', substitute(several, (yes, pay(True)), (no_, pay(False))) == And(d >= 50, d < 100))
done()
