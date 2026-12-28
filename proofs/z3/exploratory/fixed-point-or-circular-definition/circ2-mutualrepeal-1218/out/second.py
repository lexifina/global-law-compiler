# proof-id: pf-ad0148d713d1
"""India, POCSO Act section 42A and Mental Healthcare Act 2017 section 120: each act says it prevails over the other.
Text: 42A "in case of any inconsistency, the provisions of this Act shall have overriding effect"; 120 "The provisions of this Act shall have overriding effect
notwithstanding anything inconsistent therewith contained in any other law".
Encoded: p, m = the duty to report, the duty of confidence, in force for one report that cannot be split; ranks as numbers.
Assumed: the two duties conflict on the facts (payload.py). Which act a court would prefer (the later, the more special) is a premise, asked at the end.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

rp, rm = Ints('rank_POCSO rank_MHCA'); p, m, conflict = Bools('p m conflict'); P, M = Bools('report_due confidence_due')
always('a ranking that obeys both clauses exists exactly when the duties do not conflict', Exists([rp, rm], Implies(conflict, And(rp > rm, rm > rp))) == Not(conflict))
control('with section 120 alone there is one', 'sat', conflict, rm > rp)
control('with section 42A alone there is one', 'sat', conflict, rp > rm)
clash = And(P, M, conflict); fits = lambda p, m: And(p == And(P, Not(And(clash, m))), m == And(M, Not(And(clash, p))))
always('if each clause only sets aside a duty that is itself in force: one of the two stays, either one', fits(p, m) == (p != m), clash)
always('and without a conflict both stay as they are', fits(p, m) == And(p == P, m == M), Not(clash))
report = Bool('report')
check('no conduct meets both duties', 'unsat', clash, p, m, Implies(p, report), Implies(m, Not(report)))
control('preferring the later act leaves confidence only', 'unsat', clash, fits(p, m), m, p)
done()
