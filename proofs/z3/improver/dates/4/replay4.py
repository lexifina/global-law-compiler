# proof-id: pf-44a7f727922e
"""Greece, labour code (decree 80/2022) article 341, and directive 98/59/EC article 1(1)(a): dismissals spread over calendar months.
Text: collective are dismissals that "υπερβαίνουν κάθε ημερολογιακό μήνα τα όρια" (exceed the limits in a calendar month): "έξι (6)" for up to 150 workers,
"πέντε τοις εκατό (5%) ... και μέχρι τριάντα (30)" above; only employers with more than twenty workers. Directive: (i) over 30 days at least 10 for
21 to 99 workers, 10% for 100 to 299, 30 from 300; or (ii) over 90 days at least 20, whatever the number of workers.
Encoded: n workers, any number; counts per calendar month. Thirty days can touch three calendar months (31 January to 1 March of a common year), ninety
days four or five (31 January to 30 April touch four).
In force: decree 62/2025 replaced decree 80/2022 (its article 587) and repeats the rule with the same limits in article 352, so the result holds for it as well.
Assumed: the workforce does not change; the printed 5% applies except where another percentage p is named (a minister may reset it every half-year).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

n, a, b, c, d, L = Ints('n a b c d L'); p = Real('p')
top = lambda p: If(n <= 150, RealVal(6), If(p * ToReal(n) < 30, p * ToReal(n), RealVal(30)))
limit = [L <= top(p), L > top(p) - 1]                        # the largest whole number that does not exceed the limit
i = lambda k: Or(And(n > 20, n < 100, k >= 10), And(n >= 100, n < 300, 10 * k >= n), And(n >= 300, k >= 30))
ii = lambda k: k >= 20; five = p == Q(1, 20)
always('option (i): for every employer above twenty workers a mass dismissal within 30 days can stay under every monthly limit', i(3 * L), n > 20, five, limit)
always('option (ii): the same within 90 days over four months', ii(4 * L), n > 20, five, limit)
always('two months are enough for option (i) except for some sizes between 121 and 299', Implies(Not(i(2 * L)), And(n >= 121, n <= 299)), n > 20, five, limit)
check('121 workers: two months are not enough', 'sat', n == 121, five, limit, Not(i(2 * L)))
always('up to 150 workers this holds whatever percentage is set', And(i(3 * L), ii(4 * L)), n > 20, n <= 150, p > 0, p <= 1, limit)
always('on a single day: 30 dismissals are never above the limit from 600 workers on, though (i) asks for 30', And(i(IntVal(30)), Not(30 > top(p))), n >= 600, five)
always('on a single day: 20 dismissals are not above the limit from 400 workers on, though (ii) asks for 20', And(ii(IntVal(20)), Not(20 > top(p))), n >= 400, five)
always('with twenty workers or fewer the Greek article never applies, while (ii) can', ii(n), n == 20)
control('41 workers, ten dismissals in one calendar month: above the limit', 'unsat', n == 41, five, Not(10 > top(p)))
control('41 workers, nine in 30 days: not a case of option (i)', 'unsat', n == 41, i(IntVal(9)))
control('600 workers, 31 on one day: above the limit', 'unsat', n == 600, five, Not(31 > top(p)))
control('a rolling period of 30 days instead of the calendar month catches it up to 299 workers', 'unsat', n > 20, n < 300, five, limit, a >= 0, i(a), Not(a > top(p)))
done()
