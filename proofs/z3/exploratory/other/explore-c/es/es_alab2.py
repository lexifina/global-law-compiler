# proof-id: pf-ceb756028fdc
"""Spain, seats of the provinces in the Congress: the sizes at which one more deputy costs a province one, for every year.
Text: LOREG (Organic Act 5/1985) article 162(2)-(3): two deputies for each province, the other 248 in proportion to population: whole parts of population / quota,
then one each to the provinces with the largest fractions; Ceuta and Melilla have one each.
Encoded: see es_ham.py and es_alab.py. Asked: every size from 300 to 400 for each of the 24 registers from 1998 to 2021.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from claim import done, equal
from es_ham import *


from es_alab import averages, losses

ALL = {y: losses(y) for y in sorted(POP)}
equal('such sizes in each year', [len(x) for x in ALL.values()], [5, 7, 9, 7, 4, 8, 7, 12, 11, 4, 9, 7, 10, 9, 7, 6, 10, 14, 14, 10, 9, 8, 9, 12])
equal('the real size, 350, reached from 349: the province that would have lost a deputy', {y: x[349] for y, x in ALL.items() if 349 in x}, {2000: ['Cáceres'], 2001: ['Girona'], 2016: ['Asturias']})
equal('one more than 350', {y: x[350] for y, x in ALL.items() if 350 in x}, {2003: ['Soria'], 2004: ['Córdoba']})
equal('no size with this effect in 2016 by highest averages', losses(2016, averages), {}, control=True)
done()
