# proof-id: pf-ebd489c5b55d
"""United States, Americans with Disabilities Act, 42 U.S.C. section 12111(4) and (5)(A): an employee is one "employed by an employer"; an employer has 15 employees.
Text: "The term \"employee\" means an individual employed by an employer"; "The term \"employer\" means a person ... who has 15 or more employees for each working
day in each of 20 or more calendar weeks in the current or preceding calendar year".
Encoded: the same for every year y: firm(y) = 15 employees in year y or in the year before; the staff of year y counts by the firm's status in year y.
Then the duty of section 12112(d)(2)(A) (no question about disability before an offer) with the other kinds of covered entity.
Assumed: 15 workers in every year from the first (year 1), none before; an agency or a union is covered on its own.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

firm = Function('employer', IntSort(), BoolSort()); r = Function('workers', IntSort(), IntSort()); y, z = Ints('y z')
year = lambda y: firm(y) == Or(If(firm(y), r(y), 0) >= 15, If(firm(y - 1), r(y - 1), 0) >= 15)
always('once an employer in one year with 15 workers, an employer in the next', firm(y + 1), year(y + 1), firm(y), r(y) >= 15)
always('nothing decides when that starts: a firm that was not one last year can be one this year or not', And(Exists([z], And(z == 1, (z == 1) == Or(If(z == 1, r(y), 0) >= 15, False))), Exists([z], And(z == 0, (z == 1) == Or(If(z == 1, r(y), 0) >= 15, False)))), r(y) >= 15)
a, b, c = Bools('y1 y2 y3'); three = [firm(0) == False, r(0) == 0, *[r(i) == 15 for i in (1, 2, 3)], *[year(IntVal(i)) for i in (1, 2, 3)], a == firm(1), b == firm(2), c == firm(3)]
for want in ('000', '001', '011', '111'): check(f'three years with 15 workers: {want} fits', 'sat', three, [v == (x == '1') for v, x in zip((a, b, c), want)])
check('no other history fits', 'unsat', three, Or(And(a, Not(b)), And(b, Not(c))))
check('fourteen workers after an employer year keep the status for that one year', 'sat', year(IntVal(2)), year(IntVal(3)), firm(1), r(1) == 15, r(2) == 14, r(3) == 14, firm(2), Not(firm(3)))
control('counting workers in fact, the first year is decided', 'unsat', r(1) == 15, firm(1) == (r(1) >= 15), Not(firm(1)))
employer, agency, union, about, barred = Bools('employer agency union question_about_disability barred')
rule = [employer == (If(employer, 15, 0) >= 15), barred == And(Or(employer, agency, union), about)]
always('the question is barred, whichever answer is taken, exactly for an agency or a union', And(Implies(Or(agency, union), barred), Implies(Not(Or(agency, union)), barred == employer)), rule, about)
control('a question about the job is not barred', 'unsat', rule, Not(about), barred)
done()
