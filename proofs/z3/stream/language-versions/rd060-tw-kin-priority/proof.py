# proof-id: pf-d7b4ec655718
"""Taiwan, human organ transplantation act, article 8-1: relatives of one rank who disagree about a donation after death.
Text: "最近親屬得以一人行之；最近親屬意思表示不一致時，依第一項各款先後定其順序": one relative may consent; where relatives disagree the order of the list
decides (1 spouse, 2 descendants, 3 parents, 4 siblings, 5 grandparents, 6 great-grandparents or third degree, 7 in-laws of the first degree).
Encoded: seven ranks; y[i] and n[i] relatives of rank i have consented or objected in time (an objection of a higher rank to a written consent: in writing and before the removal), any number of them (rank 1 at most one, rank 3 at most two).
Two readings: strict, a consent counts only if nobody of a higher or the same rank objects; loose, only objections of a higher rank block it.
Assumed: the dead person left no wish and the other conditions of the act are met; the article does not say what happens within one rank; what follows is about the family's part only.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

y, n = IntVector('yes', 7), IntVector('no', 7); family = [v >= 0 for v in y + n] + [y[0] + n[0] <= 1, y[2] + n[2] <= 2]
def carried(ns, own): return Or(*[And(v > 0, *[m == 0 for m in ns[:i + own]]) for i, v in enumerate(y)])
strict, loose = carried(n, 1), carried(n, 0)
def leading(f):                                   # f holds for the highest rank from which anyone has spoken
    out = BoolVal(False)
    for a, b in reversed(list(zip(y, n))): out = If(a + b > 0, f(a, b), out)
    return out
split = leading(lambda a, b: And(a > 0, b > 0))
always('the strict reading is never the wider one', Implies(strict, loose), family)
always('strict: the highest rank that has spoken consents without dissent', strict == leading(lambda a, b: And(a > 0, b == 0)), family)
always('loose: someone in the highest rank that has spoken consents', loose == leading(lambda a, b: a > 0), family)
always('the readings part exactly when that rank is split', (strict != loose) == split, family)
size = Sum(y + n)
check('two descendants, one for and one against, are such a case', 'sat', family, size == 2, y[1] == 1, n[1] == 1, loose, Not(strict))
check('no family with fewer voices shows it', 'unsat', family, size < 2, strict != loose)
check('a spouse cannot be split, so the first rank never shows it', 'unsat', family, y[0] + n[0] > 0, strict != loose)
control('a higher rank objects: both readings refuse', 'unsat', family, n[0] == 1, y[1] == 1, Or(strict, loose))
control('nobody objects: both readings allow', 'unsat', family, Sum(n) == 0, y[1] >= 1, Not(And(strict, loose)))
control('with no rule on order at all, a consent under a higher objection would pass', 'sat', family, n[0] == 1, Sum(y) > 0, Not(loose))
done()
