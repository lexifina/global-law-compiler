# proof-id: pf-db69d89befbb
"""South Korea, Public Official Election Act article 189(1)-(3): can a list lose a seat by gaining votes, or gain one by losing votes?
Text: 189(1) lists with 3 % of the valid list votes, or parties with 5 district seats, share the 46 list seats; 189(2)1 linked seats are rounded at the first
decimal, below one is zero; 189(2)3 if they add up to more than 46 they are scaled to 46, whole parts first, then the largest fractions; 189(3) shares are
taken of the votes of the sharing lists only. The three formulas are pictures in the official text: ((300 - I) x share - district seats) / 2, and 46 x linked / sum.
In force: these are the rules of the election of 2024. The Constitutional Court held article 189(1), so both thresholds, unconstitutional on 29 January 2026 (2020Hun-Ma956).
Encoded: exact fractions on the official result of 10 April 2024 (../data/kr-2024.json, National Election Commission), I = district seats of everyone else.
Asked for every number of votes gained or lost, without a limit: each party's linked seats move in one direction only, so the runs of equal outcome are exact.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from fractions import Fraction as F
from claim import done, equal, fail
import json
from steps import steps

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE.parent / 'data/kr-2024.json').read_text(encoding='utf8')); VOTES = DATA['list votes']; DISTRICTS = DATA['district seats']
DU, FU, JK, GH = '더불어민주연합', '국민의미래', '조국혁신당', '개혁신당'; DP, PPP = '더불어민주당', '국민의힘'
FAR = 10 ** 15        # every comparison is a linear equation in d with whole coefficients below 10^12, so nothing changes after this


def sharing(votes, districts, percent=3):
    total = sum(votes.values())
    return tuple(p for p in sorted({**votes, **districts}) if 100 * votes.get(p, 0) >= percent * total or districts.get(p, 0) >= 5)


def linked(votes, districts, parties):
    total = sum(votes.get(p, 0) for p in parties); other = sum(s for p, s in districts.items() if p not in parties); out = {}
    for p in parties:
        x = (F((300 - other) * votes.get(p, 0), total) - districts.get(p, 0)) / 2; r = (2 * x + 1) // 2
        out[p] = int(r) if r >= 1 else 0
    return out


def scaled(seats, places=46):
    total = sum(seats.values())
    if total <= places: fail('fewer linked seats than places: 189(2)2 applies, which is not encoded')
    out = {p: places * s // total for p, s in seats.items()}; order = sorted(seats, key=lambda p: -(places * seats[p] % total)); left = places - sum(out.values())
    if left and places * seats[order[left - 1]] % total == places * seats[order[left]] % total: return None       # a lot decides
    for p in order[:left]: out[p] += 1
    return out


def outcome(votes, districts=DISTRICTS): return scaled(linked(votes, districts, sharing(votes, districts)))


def runs(change, last):
    """Every run of equal outcome for d = 0..last, where change(d) gives the list votes: first by who shares, then by linked seats."""
    out = []
    for a, b, parties in steps(lambda d: sharing(change(d), DISTRICTS), 0, last):
        out += [(x, y, scaled(dict(zip(parties, s)))) for x, y, s in steps(lambda d: tuple(linked(change(d), DISTRICTS, parties).values()), a, b)]
    return out


def moved(p, d, giver=None):
    v = dict(VOTES); v[p] += d
    if giver: v[giver] -= d
    return v


BASE = outcome(VOTES)
if __name__ == '__main__':
    equal('the official 46 list seats', {p: s for p, s in BASE.items() if s}, {DU: 14, FU: 18, JK: 12, GH: 2})
    equal('and the linked seats behind them', {p: s for p, s in linked(VOTES, DISTRICTS, sharing(VOTES, DISTRICTS)).items() if s}, {DU: 44, FU: 60, JK: 40, GH: 5})
    for p, more, fewer in ((DU, 191, 81), (FU, 158, 109), (JK, 199, 71), (GH, 264, 3)):
        up = runs(lambda d: moved(p, d), FAR); down = runs(lambda d: moved(p, -d), VOTES[p])
        falls = [d for d, _, s in up if s and s[p] < BASE[p]] + [d for d, _, s in down if s and s.get(p, 0) > BASE[p]]
        steps_back = [v[0] for u, v in zip(up, up[1:]) if u[2] and v[2] and v[2][p] < u[2][p]]
        equal(f'{p}: runs of equal outcome over every gain and every loss; answers against the voters; seats lost on the way up', (len(up), len(down), falls, steps_back), (more, fewer, [], []))
    control_runs = steps(lambda d: tuple(sorted(scaled({**{q: x for q, x in linked(moved(FU, d), DISTRICTS, sharing(VOTES, DISTRICTS)).items()}, FU: max(0, 60 - d // 1000)}).items())), 0, 9000)
    equal('planted fault: were linked seats to fall by one for every thousand votes gained, the search would say so', any(dict(s)[FU] < BASE[FU] for _, _, s in control_runs), True, control=True)
    done()
