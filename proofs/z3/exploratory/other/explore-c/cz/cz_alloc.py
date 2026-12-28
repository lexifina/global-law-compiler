# proof-id: pf-6616a2b793f6
"""Czech Republic, Act 247/1995 on elections to Parliament sections 48 to 51: 4,308 more votes for a list in Prague cost it a seat in the country.
Text: 48 region seats = valid votes in the region / national number (rounded to units), then largest remainders; 49 thresholds of 5, 8 and 11 % for
a party, a coalition of two and of three or more; 50(2)-(4) regional number = votes of the qualified lists / (seats + 2), rounded; seats too many are taken
from the smallest remainders; 51 the unused votes share the seats left, by the same steps with seats + 1. Equal figures are drawn by lot.
Encoded: exact whole numbers on the official results of 2021 and 2025 (../data/cz-*.json, Czech Statistical Office). "Unused votes" where 50(4) took a seat away:
reading 1 counts the votes of that seat as unused again, reading 2 (cz_alloc_alt.py) keeps the plain remainder. Both give
the declared seats of every list in every region, second-round seats placed by 51(5).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from claim import done, equal
import json

DATA = Path(__file__).resolve().parent.parent / 'data'
COALITION = {2021: {13: 3, 17: 2}, 2025: {11: 3}}      # number of parties in each coalition list


def load(year):
    d = json.loads((DATA / f'cz-{year}.json').read_text(encoding='utf8')); r = d['regions']
    return [{int(p): v for p, v in x[3].items()} for x in r], [x[1] for x in r], [{int(p): v for p, v in x[4].items()} for x in r], {int(p): n for p, n in d['names'].items()}, [x[0] for x in r]


class Lot(Exception): pass


def units(a, b): return (2 * a + b) // (2 * b)          # a / b rounded to units, halves up


def region_seats(valid, places=200):
    """Section 48."""
    number = units(sum(valid), places); seats = [v // number for v in valid]; left = places - sum(seats)
    if left < 0: raise Lot                              # more whole parts than seats: the Act says nothing; it does not occur below
    order = sorted(range(len(valid)), key=lambda i: -(valid[i] % number))
    if left and valid[order[left - 1]] % number == valid[order[left]] % number: raise Lot
    for i in order[:left]: seats[i] += 1
    return seats


def first_round(votes, seats, lists, reading, extra=2):
    """Section 50 for one region: ((list, seats, unused votes), ...)."""
    number = units(sum(votes.get(p, 0) for p in lists), seats + extra); got = {p: votes.get(p, 0) // number for p in lists}; rest = {p: votes.get(p, 0) % number for p in lists}
    unused = dict(rest)
    for _ in range(sum(got.values()) - seats):
        order = sorted((rest[p], votes.get(p, 0), p) for p in lists if got[p])
        if len(order) > 1 and order[0][:2] == order[1][:2]: raise Lot
        p = order[0][2]; got[p] -= 1; rest[p] += number
        if reading == 1: unused[p] += number
    return tuple((p, got[p], unused[p]) for p in lists)


def allocate(votes, coalition, reading=1, known=None, valid=None, nation=None, extra=2, fixed=None):
    """Seats of each list in the country and, for section 50, in each region. `known` remembers regions whose votes do not change."""
    valid = valid or [sum(v.values()) for v in votes]; seats = fixed or region_seats(valid)
    if nation is None:
        nation = {}
        for v in votes:
            for p, x in v.items(): nation[p] = nation.get(p, 0) + x
    total = sum(valid); lists = tuple(p for p, x in nation.items() if 100 * x >= (5, 5, 8, 11)[min(coalition.get(p, 1), 3)] * total)
    if len(lists) < 2: raise Lot
    region = []
    for i, v in enumerate(votes):
        key = (i, seats[i], lists)
        if known is None or key not in known:
            r = first_round(v, seats[i], lists, reading, extra)
            if known is not None and i != known.get('open'): known[key] = r
        else: r = known[key]
        region.append(r)
    won = [sum(r[n][1] for r in region) for n in range(len(lists))]; unused = [sum(r[n][2] for r in region) if won[n] else nation[p] for n, p in enumerate(lists)]
    left = 200 - sum(won)
    if left:                                            # section 51
        number = units(sum(unused), left + 1); more = [u // number for u in unused]; miss = left - sum(more)
        if miss > 0:
            order = sorted(((u % number, u, nation[p], n) for n, (u, p) in enumerate(zip(unused, lists))), reverse=True)
            if miss < len(order) and order[miss - 1][:3] == order[miss][:3]: raise Lot
            for x in order[:miss]: more[x[3]] += 1
        elif miss < 0:
            order = sorted((u % number, nation[p], n) for n, (u, p) in enumerate(zip(unused, lists)) if more[n])
            if miss < -1 or len(order) > 1 and order[0][:2] == order[1][:2]: raise Lot
            more[order[0][2]] -= 1
        won = [a + b for a, b in zip(won, more)]
    return dict(zip(lists, won)), region, seats


def official(year, reading):
    """Every list's seats in every region as declared? Seats of the second round go to the regions with the list's largest remainders, 51(5)."""
    votes, _, seats, _, _ = load(year); got, region, _ = allocate(votes, COALITION[year], reading); placed = [{p: n for p, n, _ in r} for r in region]
    for p, n in got.items():
        rest = {i: u for i, r in enumerate(region) for q, _, u in r if q == p}
        for i in sorted(rest, key=lambda i: -rest[i])[:n - sum(r[p] for r in placed)]: placed[i][p] += 1
    return [{p: n for p, n in r.items() if n} for r in placed] == [{p: n for p, n in r.items() if n} for r in seats]


def changed(votes, i, p, d, giver=None):
    v = list(votes); v[i] = {**votes[i], p: votes[i][p] + d}
    if giver: v[i][giver] -= d
    return v


def family(votes, coalition, reading, i, p, sign, giver, last):
    """The answer for d = 1..last: list p gains d votes in region i (sign 1), loses d (sign -1), or takes d from another list."""
    known = {'open': i}; valid = [sum(v.values()) for v in votes]; nation = {}
    for v in votes:
        for q, x in v.items(): nation[q] = nation.get(q, 0) + x
    last = min(last, votes[i][p] if sign < 0 else last, votes[i][giver] if giver else last); v = list(votes); v[i] = dict(votes[i])
    for d in range(1, last + 1):
        v[i][p] += sign; nation[p] += sign
        if giver: v[i][giver] -= 1; nation[giver] -= 1
        else: valid[i] += sign
        try: yield d, allocate(v, coalition, reading, known, valid, nation)[0]
        except Lot: yield d, None


ANO, SPOLU = 20, 13
if __name__ == '__main__':
    for year in (2021, 2025): equal(f'{year}: seats of every list in every region as declared', official(year, 1), True)
    votes = load(2021)[0]; base = allocate(votes, COALITION[2021])[0]; more, _, places = allocate(changed(votes, 0, ANO, 4308), COALITION[2021])
    equal('2021: seats of ANO now, and with 4,308 more votes in Prague', (base[ANO], more[ANO]), (72, 71))
    now = allocate(votes, COALITION[2021])[2]
    equal('the reason: one seat passes from South Bohemia to Prague', [(i, b - a) for i, (a, b) in enumerate(zip(now, places)) if a != b], [(0, 1), (2, -1)])
    line = dict(family(votes, COALITION[2021], 1, 0, ANO, 1, None, 4308))
    equal('every smaller addition leaves ANO with 72; at 4,307 a lot decides between the two regions', ({line[d][ANO] for d in range(1, 4307)}, line[4307], line[4308][ANO]), ({72}, None, 71))
    equal('were the seats of the regions fixed before the vote, the same votes would cost nothing', allocate(changed(votes, 0, ANO, 4308), COALITION[2021], fixed=now)[0][ANO] >= 72, True, control=True)
    done()
