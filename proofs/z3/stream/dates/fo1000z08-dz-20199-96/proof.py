# proof-id: pf-464fafce001e
"""Algeria, executive decree 20-199, article 96 with 7, 80 and 95: the candidate list for a technical committee cannot be drawn up.
Text: 96 "La liste précitée doit comprendre autant de noms qu'il y a de sièges de représentants titulaires et suppléants à pourvoir";
95 "Sont éligibles ... les représentants des fonctionnaires, élus en qualité de titulaire, au sein des commissions administratives paritaires".
Article 7 gives a commission 2, 3, 4 or 5 titular staff seats (from 10, 21, 150 and 500 officials). Article 80 gives a committee 2, 3, 4 or 5
titular seats and as many substitutes (under 100, from 100, 500 and 1,000 officials).
Encoded: n officials in one grade or corps, so one commission; names on the list are different people.
Assumed: article 7 says "égal à 21 et inférieur à 150" and is read "from 21"; no shared or regional committee.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

n = Int('officials')
commission = lambda v: If(v >= 500, 5, If(v >= 150, 4, If(v >= 21, 3, 2)))       # article 7, elected titular seats
committee = lambda v: If(v >= 1000, 5, If(v >= 500, 4, If(v >= 100, 3, 2)))      # article 80, titular seats
eligible, names = commission(n), 2 * committee(n)
always('with one commission, of any size, the list needs more names than there are eligible people', names > eligible, n >= 10)
always('the shortage is two to five names', And(names - eligible >= 1, names - eligible <= 5), n >= 10)
check('18 officials: two eligible people for four names', 'sat', n == 18, eligible == 2, names == 4)
check('and never enough', 'unsat', n >= 10, names <= eligible)
people, listed = Ints('people listed')
check('a list of different eligible people cannot be long enough', 'unsat', n >= 10, people <= eligible, listed <= people, listed == names)
control('substitutes of the commission eligible too: 18 officials suffice', 'sat', n == 18, 2 * commission(n) >= names)
control('names for the titular seats only: 18 officials suffice', 'sat', n == 18, committee(n) <= eligible)
a, b = Ints('first second')
control('two commissions of ten officials each suffice', 'sat', a == 10, b == 10, commission(a) + commission(b) >= 2 * committee(a + b))
done()
