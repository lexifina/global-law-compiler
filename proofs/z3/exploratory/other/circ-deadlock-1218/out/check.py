# proof-id: pf-a2ce7cc5de5e
"""Canada, Yukon Surface Rights Board Act sections 8 and 9: who can appoint the first member once every seat of the board is empty?
Text: 8(1) a Chairperson and two to ten other members; 8(2) "such appointments as are necessary to ensure that an odd number of members holds office at any
time"; 9(1) "The Chairperson shall be appointed on the recommendation of the Board"; 9(2) half of the others on the nomination of the Council.
11(2.1) lets a member whose term is over finish a hearing, nothing else; 12 fills a vacancy "on the conditions under section 9".
Encoded: c members on nomination of the Council, g others, h = a Chairperson. Assumed: 8(2) and 9(2) bind after each appointment, "half" is exact, no
recommendation was made before the seats fell empty. If 8(2) is only a duty to reach the result, four members can start: see the controls.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

c, g, h, k = Ints('council others chair k'); seats = [c >= 0, g >= 0, h >= 0, h <= 1]; odd = (c + g + h) % 2 == 1; half = c == g; recommended = Bool('recommended')
always('an odd board with half of the others from the Council has a Chairperson, whatever its size', h == 1, seats, odd, half)
first = [*seats, c + g + h >= 1, Implies(h == 1, recommended), Implies(recommended, False)]
check('so no first appointment, alone or as a batch, is possible on an empty board', 'unsat', first, odd, half)
always('with h = 1 every size 1 + 2k is allowed: the rules can be kept once a Chairperson exists', Exists([c, g, h], And(*seats, odd, half, h == 1, c + g == 2 * k)), k >= 0)
control('if the odd number need only hold in the end, two and two can start', 'sat', first, half, c == 2)
control('if "half" may be one off, one or three members can start', 'sat', first, odd, Or(c - g == 1, g - c == 1))
control('with a recommendation saved from before, the whole board can be named at once', 'sat', seats, odd, half, h == 1, c == 2, recommended, Implies(h == 1, recommended))
done()
