# proof-id: pf-a0da633277d3
"""Italy, civil code articles 89, 231 and 232 with law 898/1970, article 3: a child with two presumed fathers.
Text: 232 the first husband is presumed the father when the birth comes before "trecento giorni" from the end of the marriage, but not once
"trecento giorni" have passed since the separation; 231 the husband is the father of a child born in the marriage; 89 no remarriage before 300 days,
with exceptions for divorce after separation, for non-consummation and for leave of the court.
These are presumptions: article 243-bis lets the husband, the mother and the child contest them. Article 233, on births soon after the wedding, was repealed in 2013.
Encoded: days as whole numbers. C separation hearing, S the day from which 232(2) counts, D end of the first marriage, R remarriage, N birth.
Assumed: the birth is after the day of the wedding, and 1,095, 365 and 184 days stand for three years, twelve months and six months.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

C, S, D, R, N, s, late, w = Ints('C S D R N s late w')
first = lambda separated: And(N - D < 300, *([N - S < 300] if separated else []))          # 232
second = N > R                                                                              # 231
both = lambda separated: And(R >= D, second, first(separated))

always('for any waiting time w, two presumptions are possible exactly when w <= 298', Exists([D, R, N], And(both(False), R - D >= w)) == (w <= 298), w >= 0)
check('article 89 kept: never two', 'unsat', both(False), R - D >= 300)
check('article 89 kept, after a separation: never two', 'unsat', both(True), S <= D, R - D >= 300)
timeline = And(D - C >= s, S - C == late, S <= D, both(True))
always('divorce after s days of separation, counted from a day `late` days after the hearing: two are possible exactly when s <= late + 298',
       Exists([C, S, D, R, N], timeline) == (s <= late + 298), s >= 0, late >= 0)
rule = s <= late + 298
check('three years (1987 to 2015): only if the count starts 797 days late or more', 'unsat', s >= 1095, late < 797, rule)
check('twelve months, count from the hearing: never', 'unsat', s >= 365, late == 0, rule)
always('six months (since 2015): always possible', rule, s == 184, late >= 0)
check('an example: hearing day 0, order day 30, divorce day 190, wedding day 195, birth day 326', 'sat', C == 0, S == 30, D == 190, R == 195, N == 326, D - C >= 184, both(True))
always('non-consummation and leave of the court: two whenever the wedding is within 298 days', Exists([N], both(False)), R >= D, R - D <= 298)
father = Function('father', IntSort(), IntSort()); child, h1, h2 = Ints('child h1 h2')
check('a child has one father, so two different husbands cannot both be', 'unsat', father(child) == h1, father(child) == h2, h1 != h2)
control('remarriage to the same man: no clash', 'sat', father(child) == h1, father(child) == h2, h1 == h2)
control('a waiting time of 298 days would not be enough', 'sat', both(False), R - D >= 298)
control('a waiting time of 299 days would be', 'unsat', both(False), R - D >= 299)
done()
