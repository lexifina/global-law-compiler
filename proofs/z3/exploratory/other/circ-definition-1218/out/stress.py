# proof-id: pf-84f0640d77b4
"""United States, Americans with Disabilities Act, 42 U.S.C. section 12111(4) and (5)(A): an employee is one "employed by an employer"; an employer has 15 employees.
Text: "The term \"employee\" means an individual employed by an employer"; "The term \"employer\" means a person ... who has 15 or more employees for each working
day in each of 20 or more calendar weeks in the current or preceding calendar year".
Encoded: the firm, its manager as its agent ("and any agent of such person"), 15 workers; the refusal of an applicant under section 12112(a).
Assumed: nobody works for the manager himself; the applicant is qualified and was refused for a disability. The circle reaches both.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

firm, agent, refused_barred, in_fact = Bools('firm manager_is_employer refusal_barred count_in_fact'); r = Int('workers')
law = [firm == (If(Or(in_fact, firm), r, 0) >= 15), agent == firm, refused_barred == firm]
always('manager and refusal follow the status of the firm', And(agent == firm, refused_barred == firm), law)
check('fifteen workers: the refusal is unlawful', 'sat', law, r == 15, Not(in_fact), refused_barred)
check('and, on the same facts, it is not', 'sat', law, r == 15, Not(in_fact), Not(refused_barred))
always('counting in fact, it is unlawful exactly from 15 workers on', refused_barred == (r >= 15), law, in_fact)
control('fourteen workers: never, on either count', 'unsat', law, r == 14, refused_barred)
done()
