# proof-id: pf-a1d423bab453
"""Iceland, Election Act 112/2021 articles 109 and 110: every list, every constituency, every number of votes gained or lost.
Text, encoding and data: see is_alloc.py.
Method: each comparison the rule makes turns at most once as a list gains votes, so equal answers at two ends mean equal answers between; steps.py cuts the
whole line into runs of equal outcome. The search has no limit: after 10^15 votes no comparison can turn, as all are linear with coefficients below that.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from claim import done, equal
from steps import steps
from is_alloc import CONS, FIXED, VOTES, Lot, allocate, changed, constituency

BASE, PARTY, _ = allocate(VOTES); FIRST = {c: constituency(VOTES[c], FIXED[c], None) for c in CONS}; LISTS = [p for p in sorted(PARTY) if PARTY[p]]


def outcomes(c, p, sign, last):
    known = {k: v for k, v in FIRST.items() if k != c}

    def state(d):
        try: seats, party, order = allocate(changed(c, p, sign * d), known=known); return tuple(sorted(seats[c].items())), order, tuple(party.items()), seats[c][p], party[p]
        except Lot: return 'lot', d
    return steps(state, 0, last)


def reversals():
    here, nation = {}, {}; lots = runs = 0
    for c in CONS:
        for p in LISTS:
            for sign, last in ((1, 10 ** 15), (-1, VOTES[c][p])):
                for a, b, s in outcomes(c, p, sign, last):
                    runs += 1
                    if s[0] == 'lot': lots += 1; continue
                    if sign * (s[3] - BASE[c][p]) < 0: here.setdefault((c, p, sign), []).append((a, b))
                    if sign * (s[4] - PARTY[p]) < 0: nation.setdefault((c, p, sign), []).append((a, b))
    return here, nation, runs, lots


if __name__ == '__main__':
    here, nation, runs, lots = reversals()
    equal('no list ever loses a national seat by gaining votes, or gains one by losing votes', nation, {})
    equal('inside a constituency this happens in three places and no others', here, {('SV', 'F', 1): [(107, 554), (555, 666)], ('SV', 'S', -1): [(160, 538)], ('SV', 'B', -1): [(755, 1025), (1936, 2301)]})
    equal('runs of equal outcome and single figures where a lot decides', (runs, lots), (5053, 1211))
    # planted fault: a rule that takes a seat back at 1,000,000 votes, far outside any search by counting up
    late = steps(lambda d: 2 if d < 1000000 else 1, 0, 10 ** 15)
    equal('planted fault: a loss that starts only at a million votes is found', late, [(0, 999999, 2), (1000000, 10 ** 15, 1)], control=True)
    done()
