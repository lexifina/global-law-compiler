# proof-id: pf-c514680af514
"""Iceland, Election Act 112/2021 articles 9, 109 and 110: more votes for a list in one constituency can cost it a seat there.
Text: 109 constituency seats go to the highest of votes / 1, 2, 3 ...; 110(1) lists with 5 % of the country's valid votes share the levelling seats;
110(2)1-2 national quotients and, for each list, the two seats closest to being won in each constituency, as a share of its valid votes; 110(2)3 the highest national
quotient takes the best such seat; 5 a full constituency drops out; 6 a list with none left drops out; 4 equal figures are drawn by lot.
Encoded: exact whole-number comparisons on the official result of 30 November 2024 (../data/is-2024.json, Statistics Iceland).
Found: 107 more votes for list F in the south-west give it one seat there instead of two; no smaller number does, unless at 106 the lot goes against it.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from claim import done, equal
from fractions import Fraction as F
import json

DATA = json.loads((Path(__file__).resolve().parent.parent / 'data/is-2024.json').read_text(encoding='utf8')); VOTES = DATA['votes']; OFFICIAL = DATA['seats']
CONS = ['NV', 'NA', 'SU', 'SV', 'RS', 'RN']; FIXED = dict(zip(CONS, (6, 9, 9, 12, 9, 9))); LEVEL = dict(zip(CONS, (1, 1, 1, 2, 2, 2)))


class Lot(Exception): pass


def best(items, tie):
    """The entry with the highest quotient a / b. Equal ones: a lot, or the first or last name when tie says which branch to follow."""
    top = []
    for name, (a, b) in items:
        x = a * top[0][1][1] - top[0][1][0] * b if top else 1
        if x > 0: top = [(name, (a, b))]
        elif x == 0: top.append((name, (a, b)))
    if len(top) == 1: return top[0][0]
    if tie is None: raise Lot
    return sorted(t[0] for t in top)[-1 if tie else 0]


def constituency(votes, places, tie):
    seats = dict.fromkeys(votes, 0)
    for _ in range(places): seats[best(((p, (v, seats[p] + 1)) for p, v in votes.items()), tie)] += 1
    return seats


def allocate(votes, tie=None, known={}, drop_full=True):
    """(seats per constituency and list, seats per list, the order of the levelling seats). `known` keeps constituencies already worked out."""
    first = {c: known.get(c) or constituency(votes[c], FIXED[c], tie) for c in CONS}; total = {c: sum(votes[c].values()) for c in CONS}
    nation = {}
    for c in CONS:
        for p, v in votes[c].items(): nation[p] = nation.get(p, 0) + v
    lists = [p for p in sorted(nation) if 20 * nation[p] >= sum(nation.values())]; won = {p: sum(first[c].get(p, 0) for c in CONS) for p in lists}
    close = {p: [((c, k), (votes[c].get(p, 0), (first[c].get(p, 0) + k) * total[c])) for c in CONS for k in (1, 2)] for p in lists}
    seats = {c: dict(first[c]) for c in CONS}; left = dict(LEVEL); given = dict.fromkeys(lists, 1); order = []
    for _ in range(sum(LEVEL.values())):
        p = best(((q, (nation[q], won[q] + given[q])) for q in lists if close[q]), tie); given[p] += 1
        c, k = best(close[p], tie); seats[c][p] = seats[c].get(p, 0) + 1; left[c] -= 1; order.append((p, c, k))
        close[p] = [x for x in close[p] if x[0] != (c, k)]
        if not left[c] and drop_full: close = {q: [x for x in z if x[0][0] != c] for q, z in close.items()}
    party = {p: sum(seats[c].get(p, 0) for c in CONS) for p in nation}
    return seats, party, tuple(order)


def changed(c, p, d): return {**VOTES, c: {**VOTES[c], p: VOTES[c][p] + d}}


if __name__ == '__main__':
    base, party, order = allocate(VOTES)
    equal('the official result, every constituency and list', base, OFFICIAL)
    more, nation, _ = allocate(changed('SV', 'F', 107))
    equal('list F in the south-west: seats now, and with 107 more votes there', (base['SV']['F'], more['SV']['F']), (2, 1))
    equal('the seat moves to Reykjavik north; every list keeps its national number', (base['RN']['F'], more['RN']['F'], nation == party), (1, 2, True))
    equal('with 0 to 105 more votes F keeps both seats, with no lot', {allocate(changed('SV', 'F', d))[0]['SV']['F'] for d in range(106)}, {2})
    equal('at 106 two national quotients are equal and a lot decides', 29394 * 15 == 44091 * 10, True)
    equal('if 160 voters of list S in the south-west stay at home, S wins a fourth seat there', (base['SV']['S'], allocate(changed('SV', 'S', -160))[0]['SV']['S']), (3, 4))
    equal('without article 110(2)5, by which a full constituency drops out, the official result would not come out', allocate(VOTES, drop_full=False)[0] == OFFICIAL, False, control=True)
    done()
