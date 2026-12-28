# proof-id: pf-09eb34d5ce24
"""Czech Republic, Act 247/1995 sections 48 to 51 under the other reading of "unused votes" (section 51(1)) where section 50(4) took a seat away.
Text, data and encoding: see cz_alloc.py. Reading 2: a list keeps only its remainder, not the votes of the seat taken from it.
Found: the same results of 2021 and 2025, and ANO loses the same seat at 4,308 more votes in Prague, though to another list.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from claim import done, equal
from cz_alloc import *


for year in (2021, 2025): equal(f'{year}: seats of every list in every region as declared', official(year, 2), True)
votes = load(2021)[0]; base, one, _ = allocate(votes, COALITION[2021], 2); _, two, _ = allocate(votes, COALITION[2021], 1)
moved = [i for i, (a, b) in enumerate(zip(one, two)) if a != b]
equal('2021: regions where 50(4) took a seat away, so that the readings differ', [i for i in moved], [8, 9, 11])
v25 = load(2025)[0]
equal('2025: none', allocate(v25, COALITION[2025], 2)[1] == allocate(v25, COALITION[2025], 1)[1], True)
line = dict(family(votes, COALITION[2021], 2, 0, ANO, 1, None, 4308))
equal('more votes for ANO in Prague: seats below 4,307, at 4,307 (a lot) and at 4,308', ({line[d][ANO] for d in range(1, 4307)}, line[4307], line[4308][ANO]), ({72}, None, 71))
equal('who wins that seat is another list than under reading 1', (line[4308][SPOLU], allocate(changed(votes, 0, ANO, 4308), COALITION[2021], 1)[0][SPOLU]), (72, 71), control=True)
done()
