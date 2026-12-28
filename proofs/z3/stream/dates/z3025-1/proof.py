# proof-id: pf-1265045ee976
"""Norway, cash benefit act (kontantstøtteloven) section 7, third paragraph: written hours between two bands have no rate.
Text: "a) med 80 prosent ... til og med 8 timer per uke b) med 60 prosent ... fra og med 9 til og med 16 timer c) med 40 prosent ... fra og
med 17 til og med 24 timer d) med 20 prosent ... fra og med 25 til og med 32 timer"; "ikke ... 33 timer eller mer".
Encoded: h is the agreed time per week in hours, as any real number above zero (a contract may state 8.5 hours).
Assumed: the parents have no agreement to share the benefit (section 7, last sentence, and section 9 then set other rates); the act has no rounding rule; if only whole hours could be agreed, nothing would be missed (shown below).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

h = Real('hours'); bands = [(0, 8, 80), (9, 16, 60), (17, 24, 40), (25, 32, 20)]
row = lambda lo, hi: And(h > 0 if lo == 0 else h >= lo, h <= hi)
covered = Or(*[row(a, b) for a, b, _ in bands], h >= 33)
missed = Or(*[And(h > a, h < a + 1) for a in (8, 16, 24, 32)])
always('the hours without a rate are exactly the four open gaps 8-9, 16-17, 24-25 and 32-33', Not(covered) == missed, h > 0)
always('no written time falls in two rows', And(*[Not(And(row(a, b), row(c, d))) for i, (a, b, _) in enumerate(bands) for c, d, _ in bands[:i]], *[Not(And(row(a, b), h >= 33)) for a, b, _ in bands]), h > 0)
check('8.5 hours has no rate', 'sat', h == Q(17, 2), Not(covered))
k = Int('k')
control('whole hours: nothing is missed', 'unsat', h == ToReal(k), k > 0, Not(covered))
control('exactly 8 hours has a rate', 'unsat', h == 8, Not(covered))
control('exactly 9 hours has a rate', 'unsat', h == 9, Not(covered))
control('row (b) read as "over 8": the first gap is gone', 'unsat', h > 8, h < 9, Not(Or(covered, And(h > 8, h <= 16))))
done()
