# proof-id: pf-c1d5086ceb66
"""Iceland, election act 112/2021, article 110: when the seats that level out the result cannot all be given.
Text: point 2 lists "þau tvö sæti hvers framboðslista" (two seats of each list) per district; 3 the next seat goes to the party's list with the highest figure, and
both figures are struck; 5 a full district loses its figures; 6 a party without figures leaves; 7 repeat until all these seats are given.
Article 9: one such seat in three districts, two in three. Parties need 5% of the vote in the country.
Encoded: any number of districts and lists. In one district: s seats, e lists of parties above 5%, given = seats given there, left = figures not yet struck.
Assumed: nothing else strikes a figure. This replaces a check on 30,000 invented results, which had agreed with the same condition.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

s, e, given, left, g2, l2 = Ints('s e given left given2 left2')
sound = lambda given, left: And(given >= 0, given <= s, given <= 2 * e, left >= 0, Implies(given < s, given + left == 2 * e))
size = [s >= 1, e >= 0]
always('at the start the figures number two per list', sound(IntVal(0), 2 * e), size)
step = And(given < s, left > 0, g2 == given + 1, l2 == If(g2 == s, 0, left - 1))
always('each seat given strikes one figure, and the last strikes the rest', sound(g2, l2), size, sound(given, left), step)
stopped = left == 0                                                # no party has a figure left, in this district as in all others
always('so when the count stops, seats are missing in a district exactly when s is more than two per list', (given < s) == (s > 2 * e), size, sound(given, left), stopped)
always('a district of one seat fails exactly when no list there belongs to a party above 5%', (1 > 2 * e) == (e == 0), e >= 0)
always('and a district of two seats likewise', (2 > 2 * e) == (e == 0), e >= 0)
parties = Int('lists'); share = Real('share')
check('possible: no party reaches 5%', 'sat', parties == 21, share == 1 / ToReal(parties), share < Q(1, 20), s == 1, e == 0)
control('three seats and one list: the third stays empty', 'sat', size, sound(given, left), stopped, s == 3, e == 1, given == 2)
control('two seats and one list: both are given', 'unsat', size, sound(given, left), stopped, s == 2, e == 1, given < s)
control('with three figures per list a district of three would be served', 'unsat', s == 3, e == 1, given >= 0, given + left == 3 * e, left == 0, given < s)
done()
