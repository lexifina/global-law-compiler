# proof-id: pf-bd10493db7ac
"""United States, Americans with Disabilities Act, 42 U.S.C. section 12111(4) and (5)(A): an employee is one "employed by an employer"; an employer has 15 employees.
Text: "The term \"employee\" means an individual employed by an employer"; "The term \"employer\" means a person ... who has 15 or more employees for each working
day in each of 20 or more calendar weeks in the current or preceding calendar year".
Encoded: any number of workers who all work there; then each of 15 named workers has his own "employee" bit, which nothing forces to be equal; then single changes of the facts.
Assumed: as in independent.py.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

firm = Bool('firm'); works = [Bool(f'works{i}') for i in range(15)]; emp = [Bool(f'employee{i}') for i in range(15)]
rules = [e == And(x, firm) for e, x in zip(emp, works)]; count = Sum([If(e, 1, 0) for e in emp]); law = [*rules, firm == (count >= 15)]
always('with 15 workers every answer has all 15 or none as employees', And(count == If(firm, 15, 0), Or(And(*emp), Not(Or(*emp)))), law, works)
check('all fifteen', 'sat', law, works, firm); check('or none', 'sat', law, works, Not(firm))
check('if one of them does not work there, only none', 'unsat', law, Not(works[0]), firm)
second = [emp[0] == works[0]] + rules[1:] + [firm == (count >= 15)]
check('one worker who is an employee because of a second job elsewhere does not settle it', 'sat', second, works, Not(firm)); check('the full answer fits too', 'sat', second, works, firm)
W = Int('workers'); fits = lambda v: v == (If(v, W, 0) >= 15)     # any number of workers
always('for any number of workers: both answers fit exactly from 15 on, and only "no employer" below', And(fits(BoolVal(False)), fits(BoolVal(True)) == (W >= 15)), W >= 0)
other = Bool('employer_by_another_test'); wider = firm == Or(count >= 15, other)
check('a second test of what an employer is leaves two answers while it is not met', 'sat', rules, works, wider, Not(other), Not(firm))
control('and settles the case when it is met', 'unsat', rules, works, wider, other, Not(firm))
control('so does counting them by the common law test', 'unsat', works, [e == x for e, x in zip(emp, works)], firm == (count >= 15), Not(firm))
done()
