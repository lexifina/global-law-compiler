# proof-id: pf-f16ef969ba19
"""Australia, Personal Property Securities Act 2009 sections 62 to 64: three secured creditors in a circle. The general reason why nobody can be paid.
Text: 62(2) an acquisition lender beats other interests in the proceeds; 63 the seller's interest beats the other lender's; 64(1) an accounts financier who
registered first beats an acquisition interest. Encoded here: only the shape of the result (seller > lender > financier > seller), any debts, any fund;
the rules themselves are in proof.py. Assumed: a creditor is paid only after every creditor ahead of him is paid in full.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

dS, dL, dF, S, L, F, fund = Reals('due_seller due_lender due_financier seller lender financier fund'); due = [dS > 0, dL > 0, dF > 0, fund >= 0]
paid = [0 <= S, S <= dS, 0 <= L, L <= dL, 0 <= F, F <= dF, S + L + F == fund]
after = lambda low, high, full: Implies(low > 0, high == full)
circle = [after(L, S, dS), after(F, L, dL), after(S, F, dF)]
always('in the circle any payment at all means that all three are paid in full', Or(fund == 0, fund == dS + dL + dF), due, paid, circle)
check('a fund of nothing or of everything can be shared out', 'sat', due, paid, circle, fund == dS + dL + dF)
check('a fund that is short, and not empty, cannot', 'unsat', due, paid, circle, fund > 0, fund < dS + dL + dF)
queue = [after(L, S, dS), after(F, L, dL), after(F, S, dS)]
x = If(fund < dS, fund, dS); y = If(fund - x < dL, fund - x, dL)
always('control rule, seller before lender before financier: every short fund has a distribution', And(*[substitute(c, (S, x), (L, y), (F, fund - x - y)) for c in paid + queue]), due, fund <= dS + dL + dF)
control('the queue shares out 110 on debts of 60, 40 and 80', 'sat', due, paid, queue, dS == 60, dL == 40, dF == 80, fund == 110)

rS, rL, rF = Ints('rank_seller rank_lender rank_financier'); gS, gL, gF = Ints('reg_seller reg_lender reg_financier'); ranks = [rS, rL, rF]
rules = [rS < rL, If(gF < gL, rF < rL, rL < rF), If(gF < gS, rF < rS, rS < rF)]
always('for any three registration times a ranking exists exactly unless the lender registers first and the financier before the seller', Exists(ranks, And(*rules)) == Not(And(gL < gF, gF < gS)), Distinct(gS, gL, gF))
done()
