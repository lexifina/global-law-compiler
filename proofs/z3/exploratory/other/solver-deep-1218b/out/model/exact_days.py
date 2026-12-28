# proof-id: pf-fd59b72f8405
"""Germany, works council election in two meetings: the calendar formula of cycle.py and the date-by-date count of enumerate_days.py give the same conflicts.
Text: Works Constitution Act 14a(1): the vote is one week after the first meeting; Election Regulation 31(1): the notice is issued at the first meeting; 30(2):
objections to the voter roll "vor Ablauf von drei Tagen"; 41 with Civil Code 187(1), 188(1), 193: the day of issue does not count, a last day on a Saturday,
Sunday or public holiday moves to the next working day; 4(2): the reply must arrive "spätestens am Tage vor dem Beginn der Stimmabgabe".
Assumed: 193 moves the last day for the objection but not the day before the vote. That is one reading. If both days move, or neither, there is no conflict.
Encoded: a December is fixed by the weekday of its first day, so seven Decembers stand for every year; for each the two sets of conflicts are compared whole.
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

from datetime import date, timedelta


def counted(year):
    """The same rule by civil dates, without the formula."""
    DAY = timedelta(days=1); open_ = lambda t: t.isoweekday() < 6 and t.day not in (25, 26); out = []
    for d in range(1, 25):
        a = date(year, 12, d); end = a + 3 * DAY
        if not (open_(a) and open_(a + 7 * DAY)): continue
        while not open_(end): end += DAY
        out += [(d, t.day) for t in (a + i * DAY for i in range(1, 8)) if t <= end and open_(t) and t > a + 6 * DAY]
    return out


years = {date(n, 12, 1).weekday(): n for n in range(2040, 2025, -1)}; assert len(years) == 7
for start, n in sorted(years.items()):
    rows = counted(n)
    always(f'1 December on weekday {start}: {rows or "no conflict"}', (filed > vote - 1) == Or([And(first == a, filed == f) for a, f in rows] + [BoolVal(False)]), base, timely, weekday(1) == start)
control('the formula gives a weekday outside those seven', 'unsat', base, Or(weekday(1) < 0, weekday(1) > 6))
control('leaving out one of the conflicts is noticed', 'sat', base, timely, weekday(1) == date(2028, 12, 1).weekday(), filed > vote - 1)
done()
