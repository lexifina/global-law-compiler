# proof-id: pf-92794faab322
"""Germany, works council election in two meetings: the conflicts of calendar.py counted over 400 years, date by date.
Text: Works Constitution Act 14a(1): the vote is one week after the first meeting; Election Regulation 31(1): the notice is issued at the first meeting; 30(2):
objections to the voter roll "vor Ablauf von drei Tagen"; 41 with Civil Code 187(1), 188(1), 193: the day of issue does not count, a last day on a Saturday,
Sunday or public holiday moves to the next working day; 4(2): the reply must arrive "spätestens am Tage vor dem Beginn der Stimmabgabe".
Assumed: 193 moves the last day for the objection but not the day before the vote. That is one reading. If both days move, or neither, there is no conflict.
Encoded: civil dates of Python for 2026 to 2425. 400 Gregorian years are 146,097 days, a whole number of weeks, so every later year repeats one of these.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / 'lib'))
from datetime import date, timedelta
from claim import done, equal

DAY = timedelta(days=1)


def works(t): return t.isoweekday() <= 5 and t.day not in (25, 26)


def shift(t):
    while not works(t): t += DAY
    return t


cases, bad, both, fixed = [], [], [], []
for year in range(2026, 2426):
    for d in range(1, 25):
        a = date(year, 12, d); b = a + 7 * DAY
        if not (works(a) and works(b)): continue
        t = a + DAY; last = a + 3 * DAY
        while t <= shift(last):
            if works(t):
                row = (a.strftime('%A'), d, t.day); cases.append(row)
                if t > b - DAY: bad.append(row)
                if t > shift(b - DAY): both.append(row)
                if t <= last and t > b - DAY: fixed.append(row)
            t += DAY
equal('days in 400 years, a whole number of weeks', (date(2426, 1, 1) - date(2026, 1, 1)).days % 7, 0)
equal('meetings and filing days looked at', len(cases), 14513)
equal('conflicts, by calendar', {r: bad.count(r) for r in sorted(set(bad))}, {('Monday', 22, 29): 57, ('Wednesday', 20, 27): 56})
equal('if both days move', both, [], control=True)
equal('if the day for the objection does not move', fixed, [], control=True)
done()
