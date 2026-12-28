# proof-id: pf-ba0f4f1db689
"""South Korea, Public Official Election Act article 189(1)-(3): votes that move from one list to another, and districts that change hands.
Text, encoding and what the Constitutional Court decided in 2026: see kr.py. Asked: every transfer between two of the four seat-winning lists, of any size; every single district that goes to another holder.
Found: no transfer of votes ever takes a seat from the list that gains them. One district lost by a sharing party to somebody outside the sharing parties
changes I, so a list whose votes and districts are the same can lose a list seat.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from claim import done, equal
from kr import BASE, DISTRICTS, DP, DU, FU, GH, JK, PPP, VOTES, linked, moved, outcome, runs, sharing

wrong = []; total = 0
for a in (DU, FU, JK, GH):
    for g in (DU, FU, JK, GH):
        if a != g:
            r = runs(lambda d: moved(g, d, a), VOTES[a]); total += len(r); wrong += [(a, g, d) for d, _, s in r if s and s.get(g, 0) < BASE[g]] + [(a, g, d) for d, _, s in r if s and s.get(a, 0) > BASE[a]]
equal('runs of equal outcome over all twelve pairs; transfers that cost the gainer a seat or give the loser one', (total, wrong), (863, []))


def district(frm, to):
    d = dict(DISTRICTS); d[frm] -= 1; d[to] = d.get(to, 0) + 1
    s = outcome(VOTES, d); return {p: s[p] - BASE[p] for p in s if s[p] != BASE[p]} if s else 'lot'


hold = {'DP': DP, 'PPP': PPP, 'GH': GH, 'outside': '진보당'}
moves = {(f, t): district(hold[f], hold[t]) for f in hold for t in hold if f != t}
for f in ('DP', 'PPP', 'GH'):
    equal(f'one district lost by {f} to somebody outside the sharing parties', moves[f, 'outside'], {FU: 1, DU: -1})
equal('every other single district changes no list seat', [m for m, x in moves.items() if x and m[1] != 'outside'], [])
equal('the reason: the linked seats of two untouched lists fall when I goes from 2 to 3', [linked(VOTES, {**DISTRICTS, PPP: 89, '진보당': 2}, sharing(VOTES, DISTRICTS))[p] for p in (DU, JK)], [43, 39])
equal('with I left out of the formula nothing would move', [linked(VOTES, {**DISTRICTS, PPP: 89}, sharing(VOTES, DISTRICTS))[p] for p in (DU, JK)], [44, 40], control=True)
done()
