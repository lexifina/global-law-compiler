# proof-id: pf-740109a633af
"""Germany, works council election in two meetings: in which years does Christmas produce the conflict of calendar.py?
Text: Works Constitution Act 14a(1): the vote is one week after the first meeting; Election Regulation 31(1): the notice is issued at the first meeting; 30(2):
objections to the voter roll "vor Ablauf von drei Tagen"; 41 with Civil Code 187(1), 188(1), 193: the day of issue does not count, a last day on a Saturday,
Sunday or public holiday moves to the next working day; 4(2): the reply must arrive "spätestens am Tage vor dem Beginn der Stimmabgabe".
Assumed: 193 moves the last day for the objection but not the day before the vote. That is one reading. If both days move, or neither, there is no conflict.
Encoded: any year of the Gregorian calendar, without an upper limit; first meeting on 1 to 24 December, 25 and 26 December free.
Found: exactly the first meetings on Wednesday 20 and on Monday 22 December.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / 'lib'))
from z3 import *
from claim import always, check, control, done

y, first, filed = Ints('year first filed')


def weekday(d): return (365 * y + y / 4 - y / 100 + y / 400 - 32 + d) % 7          # of d December; 0 = Monday


holiday = lambda d: Or(d == 25, d == 26); works = lambda d: And(weekday(d) < 5, Not(holiday(d))); vote = first + 7


def forward(d, last):
    r = last
    for i in reversed(range(7)): r = If(And(first + i >= d, works(first + i)), first + i, r)
    return r


base = [y >= 1583, first >= 1, first <= 24, works(first), works(vote)]; timely = [filed > first, filed <= forward(first + 3, vote), works(filed)]

shape = Or(And(first == 20, weekday(20) == 2, filed == 27), And(first == 22, weekday(22) == 0, filed == 29))
always('objection in time and reply late: exactly two calendars', (filed > vote - 1) == shape, base, timely)
check('Wednesday 20 December: 2028', 'sat', base, timely, y == 2028, first == 20, filed == 27, filed > vote - 1)
check('Monday 22 December: 2031', 'sat', base, timely, y == 2031, first == 22, filed == 29, filed > vote - 1)
control('the first calendar alone is not all', 'sat', base, timely, filed > vote - 1, first != 20)
control('if the day for the reply moves too, no year', 'unsat', base, timely, filed > forward(vote - 1, vote))
control('if the day for the objection does not move, no year', 'unsat', base, timely, filed <= first + 3, filed > vote - 1)
done()
