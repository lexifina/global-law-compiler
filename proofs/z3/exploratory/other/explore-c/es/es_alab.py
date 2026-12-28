# proof-id: pf-e5a0bd1f5231
"""Spain, seats of the provinces in the Congress: with which sizes of the Congress would one more deputy cost a province one?
Text: LOREG (Organic Act 5/1985) article 162(2)-(3): two deputies for each province, the other 248 in proportion to population: whole parts of population / quota,
then one each to the provinces with the largest fractions; Ceuta and Melilla have one each.
Encoded: see es_ham.py. Asked: every size from 300 to 400, the limits of article 68(1) of the Constitution, on the population of 1 January 2018.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from claim import done, equal
from es_ham import *


def losses(year, share=shares):
    """Sizes H, and the provinces with fewer deputies at H + 1 than at H."""
    rows = {H: share(POP[year], H - 102) for H in range(300, 401)}
    return {H: gone for H in range(300, 400) if (gone := [k for k in rows[H] if rows[H + 1][k] < rows[H][k]])}


def averages(people, seats):
    """The other common method: each seat to the largest population / (seats + 1)."""
    out = dict.fromkeys(people, 0)
    for _ in range(seats): out[max(people, key=lambda k: people[k] / (out[k] + 1))] += 1
    return out


if __name__ == '__main__':
    equal('sizes at which one more deputy costs a province one', losses(2018), {302: ['Salamanca'], 331: ['Rioja, La'], 339: ['Ourense'], 353: ['León'], 366: ['Lleida'], 369: ['Lleida'], 371: ['Soria'], 378: ['Soria'], 388: ['Soria']})
    equal('by highest averages no size does this', losses(2018, averages), {}, control=True)
    done()
