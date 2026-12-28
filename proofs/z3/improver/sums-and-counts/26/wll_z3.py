# proof-id: pf-89b2a29ab81e
"""The general rules behind the proofs of this folder, proved in one run for all numbers. (This file was the old function library; its users now import
proofs/z3/lib.)
Encoded: lists joined by "and" or "or", a minimum for every party, boards whose members hold several roles, and the calendar.
Assumed: nothing about any law.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from claim import control, done, equal
from boards import people, sizes
from inside_z3 import calendar_laws, day_number, weekday
from lists import list_laws
from seats import minimum_for_all, nearest
import z3

list_laws()
for seats, least in ((6, 1), (12, 1), (30, 1), (30, 2)): minimum_for_all(seats, least)
equal('sizes of groups of 5 and 2', sizes([5, 2]), (5, 7))
facts, per, total = people(['a', 'b']); control('five and two people make at most seven', 'unsat', facts, per['a'] == 5, per['b'] == 2, total > 7)
calendar_laws()
equal('1 January 2000 was a Saturday', z3.simplify(weekday(z3.IntVal(2000), z3.IntVal(1), z3.IntVal(1))).as_long(), 5)
equal('thirds of 10, 20 and 30', nearest([10, 20, 30], 3), [3, 7, 10])
done()
