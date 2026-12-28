# proof-id: pf-af8c4e9ca235
"""Congo, decree 2026-185 on the University of Loango, articles 6 and 86: three consultative bodies, of which four are listed.
Text: 6 "trois (3) organes consultatifs"; 86 "Les organes consultatifs de l'université de Loango sont : le conseil scientifique ; le conseil pédagogique ;
le comité de déontologie, d'éthique et de bioéthique ; le conseil des études et de la vie universitaire".
Read in full in the held gazette: decree 2026-185, statutes of the university. Article 124 gives each faculty the first three of these bodies only, so "trois" fits there and
the council of studies is the one article 6 leaves out. Article 103 gives that council tasks without calling it consultative; article 86 does.
Encoded: n is the number of consultative bodies; each listed body is one of them and no two listed names mean the same body.
Assumed: the four are different bodies: each has its own section (articles 87, 94, 101 and 103) with its own members and tasks.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

n = Int('n'); body = Ints('scientific pedagogic ethics studies'); j = Int('j')
inside = [n >= 0] + [And(b >= 0, b < n) for b in body]; different = Distinct(*body)
closed = ForAll([j], Implies(And(j >= 0, j < n), Or(*[j == b for b in body])))
always('four different listed bodies need at least four', n >= 4, inside, different)
check('three bodies cannot include the four listed', 'unsat', inside, different, n == 3)
always('if the list is complete, there are exactly four', n == 4, inside, different, closed)
check('if two names meant one body, at least one of the four could be spared: three would do', 'sat', inside, n == 3, closed)
for k, b in enumerate(body): control(f'list without no. {k + 1}: three fits', 'sat', [And(c >= 0, c < n) for c in body if c is not b], Distinct(*[c for c in body if c is not b]), n == 3)
control('"quatre (4)" in article 6: it fits', 'sat', inside, different, closed, n == 4)
done()
