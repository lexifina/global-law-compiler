# proof-id: pf-fa0291a5fd08
"""Germany, works council election in two meetings: the two December calendars worked out day by day.
Text: Works Constitution Act 14a(1): the vote is one week after the first meeting; Election Regulation 31(1): the notice is issued at the first meeting; 30(2):
objections to the voter roll "vor Ablauf von drei Tagen"; 41 with Civil Code 187(1), 188(1), 193: the day of issue does not count, a last day on a Saturday,
Sunday or public holiday moves to the next working day; 4(2): the reply must arrive "spätestens am Tage vor dem Beginn der Stimmabgabe".
Assumed: 193 moves the last day for the objection but not the day before the vote. That is one reading. If both days move, or neither, there is no conflict.
Encoded: civil dates, counted forward one day at a time, independently of calendar.py; 25 and 26 December are public holidays (for Bavaria: FTG article 1(1)).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / 'lib'))
from datetime import date, timedelta
from claim import done, equal

DAY = timedelta(days=1); HOLIDAYS = {(12, 25), (12, 26), (1, 1)}


def works(t): return t.isoweekday() < 6 and (t.month, t.day) not in HOLIDAYS


def late(first, reply_moves=False, objection_moves=True):
    """Objections that arrive in time and whose reply is already late."""
    vote = first + 7 * DAY; counted = [first + DAY]
    while len(counted) < 3: counted.append(counted[-1] + DAY)
    end, due = counted[-1], vote - DAY
    while objection_moves and not works(end): end += DAY
    while reply_moves and not works(due): due += DAY
    assert works(first) and works(vote); out = []; t = counted[0]
    while t <= end:
        if works(t) and t > due: out.append(t.isoformat())
        t += DAY
    return out


equal('first meeting on Wednesday 20 December 2028', late(date(2028, 12, 20)), ['2028-12-27'])
equal('first meeting on Monday 22 December 2031', late(date(2031, 12, 22)), ['2031-12-29'])
equal('the other first meetings of those two Decembers', [d for y, n in ((2028, 20), (2031, 22)) for d in range(1, 25) if d != n and works(date(y, 12, d)) and works(date(y, 12, d) + 7 * DAY) and late(date(y, 12, d))], [])
equal('both days move', late(date(2028, 12, 20), reply_moves=True) + late(date(2031, 12, 22), reply_moves=True), [], control=True)
equal('neither day moves', late(date(2028, 12, 20), objection_moves=False) + late(date(2031, 12, 22), objection_moves=False), [], control=True)
done()
