# proof-id: pf-2aed31df43c3
"""Mozambique, ministerial order 119/2011, staff table of the INAS district offices (gazette page 227): a row that does not add up.
Text: row "Técnico Profissional de Educação de Infância", 19 districts with 1 post each, TOTAL "319".
Encoded: d posts per district, as printed; the TOTAL as printed; a post shared by several districts would only lower the sum.
Assumed: the columns are the 19 districts (read from the page image; the text layer runs "11" together), and TOTAL sums the row, as in the rows around it.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

d = IntVector('district', 19); total, shared = Ints('TOTAL shared'); row = [v == 1 for v in d]
adds = [shared >= 0, total == Sum(d) - shared]
always('the districts give at most 19 posts', total <= 19, row, adds)
check('the printed row has no solution', 'unsat', row, adds, total == 319)
v = Int('v')
always('no single wrong district figure explains it unless one district has 301 posts', v == 301, adds, shared == 0, total == 319, d[0] == v, row[1:])
control('without the TOTAL the row stands', 'sat', row, adds)
control('without the district figures the TOTAL stands', 'sat', adds, [x >= 0 for x in d], total == 319)
control('a TOTAL of 19', 'sat', row, adds, total == 19)
done()
