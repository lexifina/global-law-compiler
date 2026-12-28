# proof-id: pf-249c7ff1427a
"""Spain, seats of the provinces in the Congress: why León would have four deputies in a Congress of 354 and five in one of 353.
Text: LOREG (Organic Act 5/1985) article 162(2)-(3): two deputies for each province, the other 248 in proportion to population: whole parts of population / quota,
then one each to the provinces with the largest fractions; Ceuta and Melilla have one each.
Encoded: see es_ham.py, population of 1 January 2018.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from claim import done, equal
from es_ham import *


from fractions import Fraction as F

people = POP[2018]; total = sum(people.values())


def view(size):
    n = size - 102; quota = {k: F(v * n, total) for k, v in people.items()}; part = sorted((q - q.numerator // q.denominator for q in quota.values()), reverse=True); left = n - sum(q.numerator // q.denominator for q in quota.values())
    return left, part[left - 1], quota['León']


(left, last, leon), (left2, last2, leon2) = view(353), view(354)
equal('Congress of 353: 27 seats go by fractions; the last one goes to the fraction of León itself, 0.50046', (left, leon - 2 == last, round(float(leon), 5)), (27, True, 2.50046))
equal('Congress of 354: only 26 go by fractions, the last to 0.51357; León now has 0.51043', (left2, leon2 - 2 < last2, round(float(last2), 5), round(float(leon2), 5)), (26, True, 0.51357, 2.51043))
equal('who gains and who loses', {k: (congress(2018, 353)[k], congress(2018, 354)[k]) for k in people if congress(2018, 353)[k] != congress(2018, 354)[k]}, {'León': (5, 4), 'Madrid': (37, 38), 'Santa Cruz de Tenerife': (7, 8)})
equal('with 27 seats by fractions León would have kept its fifth', sum(q - q.numerator // q.denominator > leon2 - 2 for q in [F(v * 252, total) for v in people.values()]) < 27, True, control=True)
done()
