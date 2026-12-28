# proof-id: pf-3b7666a5f790
"""Germany, works council elected by lists: the two cases found by list.py, worked out step by step without its formulas.
Text: Works Constitution Act 15(2) and Election Regulation 5: seats reserved for the sex in the minority; 15(1)-(5): lists share the seats by votes / 1, 2, 3 ...; if the
reserved seats are missing, the last winner gives way to the next person of that sex on the same list; 17(2): who declines is followed by the person named
"in der Reihenfolge nach ihr", of the same sex if the reserved seat would otherwise be lost, with 15(5) nos. 2 to 5 applied correspondingly.
Assumed: "nach ihr" means further down the list only. This is not certain: 15(4) and 15(5) no. 5 may send the seat back to the first name passed over.
Encoded: 101 electors, 13 of them of the minority sex, seven seats, lists A1-A14 and B1-B14; exact fractions; plain loops down the lists.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / 'lib'))
from fractions import Fraction as F
from claim import done, equal

NAMES = [(l, i) for l in 'AB' for i in range(1, 15)]


def highest(values, seats=7):
    """The seats in the order of votes / 1, 2, 3 ..."""
    q = sorted(((F(v, j), l, j) for l, v in values.items() for j in range(1, seats + 1)), reverse=True)[:seats + 1]; assert q[seats - 1][0] != q[seats][0]
    return [(l, j) for _, l, j in q[:seats]]


def elected(votes, minority):
    seats = highest(votes)
    if not set(seats) & minority:
        l, i = seats.pop(); seats.append(min(p for p in minority if p[0] == l and p[1] > i))
    return seats


def decline(seats, who, gone, minority, again=False):
    rest = [p for p in seats if p != who]; free = [p for p in NAMES if p not in rest and p not in gone and p != who]
    keep = who in minority and not set(rest) & minority and set(free) & minority
    same = [p for p in free if p[0] == who[0] and (p[1] > who[1] or again)]; pool = same if not keep else [p for p in same if p in minority] or [p for p in free if p in minority and p[0] != who[0]]
    return sorted(rest + pool[:1])


def after(seats, order, minority, again=False):
    out = [sorted(seats)]
    for k, who in enumerate(order): out.append(decline(out[-1], who, order[:k], minority, again))
    return out


if __name__ == '__main__':
    equal('one seat is reserved: of the seven highest workforce quotients one is the minority\'s', [l for l, _ in highest({'majority': 88, 'minority': 13})].count('minority'), 1)
    minority = {('B', 14)}; seats = elected({'A': 2, 'B': 15}, minority)
    equal('A 2, B 15 votes: B7 gives way to B14', sorted(seats), [('B', 1), ('B', 2), ('B', 3), ('B', 4), ('B', 5), ('B', 6), ('B', 14)])
    equal('B14 declines, then B3: seats filled', [len(s) for s in after(seats, [('B', 14), ('B', 3)], minority)], [7, 6, 6])
    equal('the other way round', [len(s) for s in after(seats, [('B', 3), ('B', 14)], minority)], [7, 7, 6])
    equal('free names of list B passed over when B14 declines', [i for i in range(1, 15) if ('B', i) not in seats and i < 14], [7, 8, 9, 10, 11, 12, 13])
    equal('if the search starts again at the top of the list, B7 takes the seat', after(seats, [('B', 14)], minority, again=True)[-1], [('B', i) for i in range(1, 8)], control=True)
    minority = {('A', 4), ('A', 12), ('A', 14), ('B', 10), ('B', 14)}; seats = elected({'A': 7, 'B': 9}, minority)
    equal('A 7, B 9 votes: B10 replaces B4', sorted(seats), [('A', 1), ('A', 2), ('A', 3), ('B', 1), ('B', 2), ('B', 3), ('B', 10)])
    one, two = after(seats, [('A', 1), ('B', 10)], minority)[-1], after(seats, [('B', 10), ('A', 1)], minority)[-1]
    equal('A1 then B10, or B10 then A1: who differs', (sorted(set(one) - set(two)), sorted(set(two) - set(one))), ([('B', 11)], [('B', 14)]))
    equal('without the reserved seat the order would not matter', after(highest({'A': 7, 'B': 9}), [('A', 1), ('B', 3)], set())[-1] == after(highest({'A': 7, 'B': 9}), [('B', 3), ('A', 1)], set())[-1], True, control=True)
    done()
