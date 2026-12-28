# proof-id: pf-9d09264bffba
"""Poland, Tarczyn, seniors' council, sections 8 and 17(2): are the numbers 2 and 3 only upper limits? (extends z3s-z3030-190750)
Text: 17(2) speaks of the "limit" set in 8(5) and 8(6); 8 "Rada Seniorów liczy 13 członków".
Encoded: p elected from group 5, q from group 6, c clubs with one member each, six members named by three bodies.
Assumed: as in the proof this extends; two clubs is the only number that makes the figures of section 8 add up to 13.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

p, q, c = Ints('p q c'); facts = [p >= 0, q >= 0, c >= 0]; caps = [p <= 2, q <= 3]; thirteen = 6 + c + p + q == 13
always('with two clubs, upper limits and a council of 13 force 2 and 3 again', And(p == 2, q == 3), facts, caps, thirteen, c == 2)
check('so with two clubs a vote for two candidates cannot fill the council, limits or not', 'unsat', facts, thirteen, c == 2, p + q == 2)
always('it can only with five clubs', c == 5, facts, thirteen, p + q == 2)
check('nor can a vote for two in each group, unless there are three clubs', 'unsat', facts, thirteen, p == 2, q == 2, c != 3)
control('upper limits alone, without the 13: two elected are enough', 'sat', facts, caps, p + q == 2)
control('two clubs and five elected', 'sat', facts, caps, thirteen, c == 2, p + q == 5)
done()
