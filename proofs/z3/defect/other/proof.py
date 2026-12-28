# proof-id: pf-e650dcba9b6a
"""United States, title 42 section 12111(4) and (5)(A) (disabilities act): who is an employee depends on who is an employer, and the other way round.
Text: (4) "employee" is "an individual employed by an employer"; (5)(A) "employer" is a person engaged in an industry affecting commerce "who has 15 or more
employees for each working day in each of 20 or more calendar weeks".
Encoded: n people work for one firm, any n, all year. H: the firm is an employer; each of the n is an employee exactly if H (4); H exactly if the firm
qualifies otherwise and has 15 employees (5).
Assumed: "employer" in (4) means the term defined in (5), read word for word. Courts count the people on the payroll (Walters v. Metropolitan, 519 U.S. 202,
on the twin wording of title VII), so the effect is one of wording.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from z3 import *
from claim import always, check, control, done

n, k = Ints('n k'); H, H2, fit, other, asks = Bools('H H2 fit other asks')
rule = lambda H, count: H == And(fit, count >= 15); counted = lambda H: If(H, n, 0)
always('"not an employer" always satisfies both definitions', rule(BoolVal(False), counted(BoolVal(False))), n >= 0)
always('"employer" also does exactly from 15 people on', rule(BoolVal(True), counted(BoolVal(True))) == And(fit, n >= 15), n >= 0)
always('so the answer is open exactly for a fitting firm of 15 or more', Exists([H, H2], And(H != H2, rule(H, counted(H)), rule(H2, counted(H2)))) == And(fit, n >= 15), n >= 0)
some = Int('people_counted')                                 # each person is an employee or not, one by one
always('counted one by one it is the same: with (4), all n are employees or none', Or(some == 0, some == n), n >= 0, some == If(H, n, 0))
barred = And(Or(H, other), asks)
check('the ban on medical questions is then open too', 'sat', rule(H, counted(H)), fit, n == 15, asks, Not(other), barred)
check('and may as well not apply', 'sat', rule(H, counted(H)), fit, n == 15, asks, Not(other), Not(barred))
check('a second ground that applies anyway closes it', 'unsat', rule(H, counted(H)), asks, other, Not(barred))
A, B = Bools('A B')
check('another employer of 40 does not settle the question for a firm of 15', 'sat', A == (If(A, 40, 0) >= 15), B == (If(B, 15, 0) >= 15), A, Not(B))
control('counting the people who work there: one answer, from 15 on', 'unsat', n >= 0, H != And(fit, n >= 15), rule(H, n))
control('14 people: one answer', 'unsat', n == 14, rule(H, counted(H)), H)
control('the largest solution is the count of people who work there', 'unsat', n >= 0, rule(BoolVal(True), counted(BoolVal(True))) != And(fit, n >= 15))
done()
