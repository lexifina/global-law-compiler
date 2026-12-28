# proof-id: pf-885d95f5508c
"""United States, Americans with Disabilities Act, 42 U.S.C. section 12111(4) and (5)(A): an employee is one "employed by an employer"; an employer has 15 employees.
Text: "The term \"employee\" means an individual employed by an employer"; "The term \"employer\" means a person ... who has 15 or more employees for each working
day in each of 20 or more calendar weeks in the current or preceding calendar year".
Encoded: r people work for the firm in fact, e of them are "employees", firm = it is an "employer"; both words always in their defined sense.
Assumed: "employed by" is a plain fact. The Supreme Court avoided the circle by reading "employee" by the common law test (Clackamas, 538 U.S. 440).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

r, t, e, e2 = Ints('workers threshold employees employees2'); firm, firm2 = Bools('firm firm2')
fits = lambda firm, e: And(e == If(firm, r, 0), firm == (e >= t))
always('for any number of workers r and any threshold t >= 1: two answers fit exactly when r is at least t', Exists([firm, e, firm2, e2], And(fits(firm, e), fits(firm2, e2), firm != firm2)) == (r >= t), r >= 0, t >= 1)
always('"no employees, no employer" always fits', fits(BoolVal(False), IntVal(0)), t >= 1)
always('the other answer is that all r are employees', e == r, fits(firm, e), firm)
check('fifteen workers: both answers', 'sat', r == 15, t == 15, fits(firm, e), fits(firm2, e2), firm, Not(firm2))
control('fourteen workers: one answer', 'unsat', r == 14, t == 15, fits(firm, e), firm)
control('counting workers in fact: one answer', 'unsat', r == 15, t == 15, firm == (r >= t), firm2 == (r >= t), firm != firm2)
done()
