# proof-id: pf-099657db6496
"""Norway, constitution article 59 and election act section 11-7(2): 4% of which votes?
Text: constitution "minst fire prosent av de godkjente stemmene i hele riket"; act "minst fire prosent av de godkjente og partifordelte stemmene i hele landet".
Encoded: v votes for one party, P votes for all parties, B blank votes, whole numbers without limit.
Assumed: until 2023 blank votes were not approved, so both tests were the same; since section 10-3(2) approves them the words of the constitution
can be read with or without blank votes. Preparatory works say the basis was to stay the same.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

v, P, B = Ints('v P B'); votes = [v >= 0, P >= v, B >= 0]
act = 25 * v >= P; constitution = lambda approved: 25 * v >= approved
always('blank votes not approved: the two tests agree for every result', act == constitution(P), votes)
always('blank votes approved: they differ exactly when P <= 25 v < P + B', (act != constitution(P + B)) == And(25 * v >= P, 25 * v < P + B), votes)
always('and then the act lets a party in that the constitution keeps out, never the reverse', Implies(constitution(P + B), act), votes)
check('one blank vote is enough: 4 of 100 party votes', 'sat', votes, v == 4, P == 100, B == 1, act, Not(constitution(P + B)))
control('no blank votes: no difference', 'unsat', votes, B == 0, act != constitution(P + B))
control('a party with more than 4% by at least the number of blank votes: no difference', 'unsat', votes, 25 * v >= P + B, act != constitution(P + B))
done()
