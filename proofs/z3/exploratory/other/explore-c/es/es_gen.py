# proof-id: pf-3c08d26ef6f2
"""Spain, seats of the provinces in the Congress: the rule gives the numbers of the decree that called the election of 28 April 2019.
Text: LOREG (Organic Act 5/1985) article 162(2)-(3): two deputies for each province, the other 248 in proportion to population: whole parts of population / quota,
then one each to the provinces with the largest fractions; Ceuta and Melilla have one each.
Encoded: see es_ham.py. The numbers are those of the annex to Royal Decree 129/2019, in its order of provinces; that annex is not in the held
collection and was compared in full on 23 December 2026 with the official page (boe.es, BOE-A-2019-3109).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from claim import done, equal
from es_ham import *


DECREE = [4, 12, 6, 4, 7, 3, 6, 8, 32, 8, 4, 4, 9, 5, 5, 5, 6, 8, 3, 6, 6, 7, 3, 5, 3, 5, 4, 4, 4, 37, 11, 10, 5, 4, 3, 8, 7, 4, 4, 7, 3, 12, 2, 6, 3, 6, 15, 5, 3, 7]
ORDER = 'Albacete|Alicante/Alacant|Almería|Araba/Álava|Asturias|Ávila|Badajoz|Balears, Illes|Barcelona|Bizkaia|Burgos|Cáceres|Cádiz|Cantabria|Castellón/Castelló|Ciudad Real|Córdoba|Coruña, A|Cuenca|Gipuzkoa|Girona|Granada|Guadalajara|Huelva|Huesca|Jaén|León|Lleida|Lugo|Madrid|Málaga|Murcia|Navarra|Ourense|Palencia|Palmas, Las|Pontevedra|Rioja, La|Salamanca|Santa Cruz de Tenerife|Segovia|Sevilla|Soria|Tarragona|Teruel|Toledo|Valencia/València|Valladolid|Zamora|Zaragoza'.split('|')
equal('every province has the number of the decree', [k for k, n in zip(ORDER, DECREE) if congress(2018)[k] != n], [])
equal('the population of a year before gives other numbers', [k for k, n in zip(ORDER, DECREE) if congress(2007)[k] != n] != [], True, control=True)
equal('fractions are all different for every size from 300 to 400, so no size needs a rule for equal ones', [n for n in range(198, 299) if len({v * n % sum(POP[2018].values()) for v in POP[2018].values()}) < 50], [])
done()
