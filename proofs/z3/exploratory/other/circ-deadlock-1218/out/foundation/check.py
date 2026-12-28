# proof-id: pf-a36c78b5e781
"""Canada, Asia-Pacific Foundation of Canada Act sections 9 and 17: who can appoint the first director once the Board is empty?
Text: 9(a) the Chairperson and up to four others are appointed "on the recommendation of the Minister ... after the Minister has consulted with the Board";
9(b) up to eighteen "appointed by the Board"; 17(1) "The Board shall appoint a President".
Encoded: a moment for each event; every event needs one of its listed grounds at an earlier moment. This covers any number of steps in any order.
Assumed: consulting needs a member who can answer; no surviving delegate, no consultation before the Board fell empty, no court appointment.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / 'lib'))
from z3 import *
from claim import always, check, control, done

consult, chair, director, president, start = Ints('consult chair director president start'); NEVER = -1
happens = lambda x: x != NEVER
def ground(event, *grounds): return Implies(happens(event), Or(*[And(happens(g), g < event) for g in grounds]))
moments = [start == 0] + [Or(x == NEVER, x > 0) for x in (consult, chair, director, president)]
def rules(consult_on=(), chair_on=(), director_on=()):
    return moments + [ground(consult, chair, director, president, *consult_on), ground(chair, consult, *chair_on), ground(director, chair, *director_on), ground(president, director)]
someone = Or(happens(chair), happens(director), happens(president))
check('nobody can ever be appointed again', 'unsat', rules(), someone)
check('not even with a Board that acts without its Chair', 'unsat', rules(director_on=(director, president)), someone)
control('a consultation held before the Board fell empty would do', 'sat', rules(consult_on=(start,)), happens(chair), happens(president))
control('so would a Chair named by a court', 'sat', rules(chair_on=(start,)), happens(chair), happens(president))
control('or a director named by somebody else', 'sat', rules(director_on=(start,)), happens(chair), happens(president))
done()
