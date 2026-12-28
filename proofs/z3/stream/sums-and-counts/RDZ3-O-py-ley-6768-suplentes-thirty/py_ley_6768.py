# proof-id: pf-4ab228547b3f
"""Paraguay, law 6768 of 2021, article 1: thirty substitute senators that the prescribed shares do not add up to.
Text: "Se divide cada número de cantidad de escaños de senadores titulares obtenidos por cada lista en cuarenta y cinco"; "se multiplica por treinta";
"al menos un senador suplente por cada" list with a seat; article 2 "treinta senadores suplentes".
Encoded: a list with t of the 45 seats has the exact share 2t/3. It gets that share rounded down or up (a whole share stays), and one at least.
Any number of lists. n1 and n2 count the lists with t = 1 and t = 2 modulo 3, ones the lists with a single seat.
Assumed: the act names no rounding and no correction; rounding to the nearest is what its own table of 2018 shows.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done, equal
from seats import dhondt, minimum_for_all

minimum_for_all(30)                                          # with more than 30 lists the minimum alone fails; the law allows 45
t, c = Ints('t c'); one = [t >= 1, t <= 45]
least = lambda v, m=1: If(2 * v / 3 >= m, 2 * v / 3, m); most = lambda v: (2 * v + 2) / 3; near = lambda v: If((4 * v + 3) / 6 >= 1, (4 * v + 3) / 6, 1)
is1, is2, single = If(t % 3 == 1, 1, 0), If(t % 3 == 2, 1, 0), If(t == 1, 1, 0)
always('each list, rounded down where allowed', 3 * least(t) == 2 * t - 2 * is1 - is2 + 3 * single, one)
always('each list, rounded up where allowed', 3 * most(t) == 2 * t + is1 + 2 * is2, one)
always('each list, rounded to the nearest', 3 * near(t) == 2 * t + is1 - is2, one)
n1, n2, ones, low, high, mid = Ints('n1 n2 ones low high mid')
# the three lines added up over all lists, whose seats make 45
sums = [n1 >= ones, ones >= 0, n2 >= 0, 3 * low == 90 - 2 * n1 - n2 + 3 * ones, 3 * high == 90 + n1 + 2 * n2, 3 * mid == 90 + n1 - n2]
always('rounding up can always reach 30', high >= 30, sums)
always('no rounding gives 30 exactly when single seats outnumber twice the other lists of kind 1 plus those of kind 2', (low > 30) == (ones > 2 * (n1 - ones) + n2), sums)
always('so it takes three lists with a single seat', ones >= 3, sums, low > 30)
always('rounding to the nearest misses 30 by a third of n1 - n2', 3 * (mid - 30) == n1 - n2, sums)

def total(lists, how): return simplify(Sum([how(IntVal(v)) for v in lists])).as_long()
def unique(lists):
    h = IntVector('h', len(lists)); equal(f'{lists}: seats in all', sum(lists), 45)
    check(f"{lists}: votes in this ratio give exactly this result under d'Hondt", 'unsat', dhondt(lists, h, 45), Or(*[a != b for a, b in zip(h, lists)]))
for lists in ([42, 1, 1, 1], [24, 12, 5, 1, 1, 1, 1]):
    unique(lists); equal(f'{lists}: fewest substitutes', total(lists, least), 31)
equal('three lists never do it', any(total(v, least) > 30 for v in [[a, b, 45 - a - b] for a in range(1, 44) for b in range(1, 45 - a)]), False)
equal('the table of 2018', [total([v], near) for v in (17, 13, 6, 3, 2, 2, 1, 1)], [11, 9, 4, 2, 1, 1, 1, 1])
equal('the result of 2023 (23, 12, 5, 2, 1, 1, 1) by rounding to the nearest', [total([v], near) for v in (23, 12, 5, 2, 1, 1, 1)], [15, 8, 3, 1, 1, 1, 1])
for lists, n in (([22, 13, 5, 2, 1, 1, 1], 31), ([23, 13, 5, 1, 1, 1, 1], 31), ([23, 11, 5, 2, 2, 1, 1], 29)):
    equal(f'{lists}, one seat away from 2023, by rounding to the nearest', total(lists, near), n)
control('without "at least one": rounding down never exceeds 30', 'unsat', [f if i != 3 else 3 * low == 90 - 2 * n1 - n2 for i, f in enumerate(sums)], low > 30)
control('without "at least one": the share rounded down of a single seat is none', 'unsat', t == 1, least(t, 0) != 0)
control('45 substitutes: each share is whole and nothing is rounded', 'unsat', one, 45 * t != 45 * c, c == t)
done()
