# proof-id: pf-9019c554c67d
"""Bavaria, broadcasting act article 6(3) no. 1 and media act article 13(1) no. 1: twelve seats, one at least for each party in the Landtag.
Text: "zwölf Vertretern des Landtags, die dieser entsprechend dem Stärkeverhältnis der in ihm vertretenen Parteien ... nach dem Verfahren
Sainte-Laguë/Schepers bestimmt; jede Partei ... stellt mindestens einen Vertreter". Election act article 21: 180 seats and 91 constituencies in seven
regions; article 42: largest-divisor rounding per region, 5% of the state's votes needed.
The text puts "sonstige organisierte Wählergruppen" beside the parties; they count as parties below.
Encoded: k parties, any number; and one complete state election with 13 parties, counted by article 42 in every region.
Assumed: the election is an example that the law allows (each party between 5% and 10%), not a forecast. With the 5% rule at most 20 parties can sit.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done, equal
from seats import minimum_for_all, nearest, sainte_lague

minimum_for_all(12)                                           # impossible exactly when more than twelve parties sit in the Landtag
SEATS, SMALL, N = [61, 18, 16, 16, 24, 19, 26], [31, 9, 8, 8, 12, 10, 13], 13      # article 21(2) and (3)
equal('seats and constituencies', (sum(SEATS), sum(SMALL)), (180, 91))
votes, landtag = [0] * N, [0] * N
for region, (S, D) in enumerate(zip(SEATS, SMALL)):
    turnout = [2000 * S // D + (j < 2000 * S % D) for j in range(D)]        # first votes: constituency j is won by party j mod 13 with one more than the rest at least
    first = [[(v - 1) // N + (v - N * ((v - 1) // N) if i == j % N else 0) for i in range(N)] for j, v in enumerate(turnout)]
    direct = [sum(row.index(max(row)) == i for row in first) for i in range(N)]
    both = [2000 * len(range(i, S, N)) * 2 for i in range(N)]                # first and second votes together, divisor 4,000
    second = [b - sum(row[i] for row in first) for i, b in enumerate(both)]
    seats = nearest(both, 4000)
    equal(f'region {region + 1}: first and second votes, each voter once each; seats; no winner without a seat',
          (sum(map(sum, first)), sum(second), min(second) >= 0, sum(seats), all(d <= s for d, s in zip(direct, seats))), (2000 * S, 2000 * S, True, S, True))
    votes = [a + b for a, b in zip(votes, both)]; landtag = [a + b for a, b in zip(landtag, seats)]
equal('the Landtag', landtag, [17, 17, 17, 15, 15, 14, 13, 13, 13, 12, 12, 11, 11])
equal('every party has 5% or more, none a majority', all(20 * v >= sum(votes) and 2 * v <= sum(votes) for v in votes), True)
h = IntVector('council', N); all_in = [x >= 1 for x in h]
check('this Landtag can share twelve seats by quotients', 'sat', sainte_lague(landtag, h, 12))
check('but not with one for each party', 'unsat', sainte_lague(landtag, h, 12), all_in)
check('nor by any other sharing', 'unsat', Sum(h) <= 12, all_in)
control('thirteen seats: possible', 'sat', sainte_lague(landtag, h, 13), all_in)
control('without "at least one": possible', 'sat', sainte_lague(landtag, h, 12))
now = h[:5]
control('the Landtag of 2023 (85, 37, 32, 32 and 17 seats): possible', 'sat', sainte_lague([85, 37, 32, 32, 17], now, 12), [x >= 1 for x in now])
done()
