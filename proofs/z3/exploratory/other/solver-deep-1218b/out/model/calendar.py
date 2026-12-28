# proof-id: pf-16403ac89705
"""Germany, works council election in two meetings: when can an objection arrive in time although its answer is already late?
Text: Works Constitution Act 14a(1): the vote is one week after the first meeting; Election Regulation 31(1): the notice is issued at the first meeting; 30(2):
objections to the voter roll "vor Ablauf von drei Tagen"; 41 with Civil Code 187(1), 188(1), 193: the day of issue does not count, a last day on a Saturday,
Sunday or public holiday moves to the next working day; 4(2): the reply must arrive "spätestens am Tage vor dem Beginn der Stimmabgabe".
Encoded: day 0 = first meeting, day 7 = vote, both working days; any weekday, any set of public holidays on the six days between.
Assumed: 193 moves the last day for the objection but not the day before the vote. That is one reading. If both days move, or neither, there is no conflict.
Found: exactly when days 3 to 6 are all free of work. That takes two holidays on weekdays at least, as at Christmas or from Good Friday to Easter Monday.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / 'lib'))
from z3 import *
from claim import always, check, control, done, number

w, filed, reply = Ints('weekday filed reply'); H = [Bool(f'holiday{i}') for i in range(8)]          # weekday 0 = Monday
closed = lambda i: Or((w + i) % 7 >= 5, H[i]); base = [w >= 0, w <= 6, Not(closed(0)), Not(closed(7))]


def moved(day, last=7):
    """The next working day from `day` on; day 7 is one."""
    r = IntVal(last)
    for i in reversed(range(day, last)): r = If(closed(i), r, i)
    return r


def conflict(end, due, day=filed): return And(day >= 1, day <= end, Or([And(day == i, Not(closed(i))) for i in range(1, 8)]), day > due)


end = moved(3); extra = Sum([If(And(H[i], (w + i) % 7 < 5), 1, 0) for i in range(1, 7)]); four = And([closed(i) for i in range(3, 7)])
check('an election without conflict', 'sat', base, Not(Or([conflict(end, 6, IntVal(d)) for d in range(1, 8)])))
always('a conflict exists exactly when days 3, 4, 5 and 6 are all free of work', Or([conflict(end, 6, IntVal(d)) for d in range(1, 8)]) == four, base)
always('and then the objection arrives on the day of the vote', filed == 7, base, conflict(end, 6))
check('no conflict in a week with fewer than two holidays on weekdays', 'unsat', base, conflict(end, 6), extra < 2)
for day, name, need in [(0, 'Monday', 2), (1, 'Tuesday', 2), (2, 'Wednesday', 2), (3, 'Thursday', 3), (4, 'Friday', 4)]:
    check(f'first meeting on a {name}: conflict with {need} holidays', 'sat', base, w == day, conflict(end, 6), extra == need)
    check(f'first meeting on a {name}: none with fewer', 'unsat', base, w == day, conflict(end, 6), extra < need)
only = lambda *days: [H[i] == (i in days) for i in range(8)]
check('first meeting on the Tuesday before Easter, holidays on Friday and Monday', 'sat', base, w == 1, only(3, 6), conflict(end, 6))
check('first meeting on a Wednesday, 25 and 26 December on Monday and Tuesday', 'sat', base, w == 2, only(5, 6), conflict(end, 6))
control('other reading: the last day for the reply moves as well', 'unsat', base, conflict(end, moved(6)))
control('other reading: the last day for the objection does not move', 'unsat', base, conflict(IntVal(3), 6))
control('a reply asked for before the objection can arrive is always impossible', 'sat', base, conflict(end, filed - 1), Not(four))
done()
