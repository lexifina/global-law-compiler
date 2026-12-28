# proof-id: pf-29829c029fa3
"""Czech Republic, Act 247/1995 sections 48 to 51 under reading 2 of "unused votes": the smallest number of votes that backfires in 2021.
Text, data and encoding: see cz_alloc.py and cz_alloc_alt.py; the same families of changes as cz_scan2.py, up to 4,308 votes.
All numbers, with no limit: from 3,857 to 6,003 (cz_every.py, `every(2021, 2)`).
Found: 3,857 SPOLU voters who stay at home in South Bohemia win their list a seat.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from claim import done, equal
from cz_alloc import *


from cz_scan2 import search

hits, asked, lots = search(2021, 2, 4308)
equal('changed results looked at, those decided by lot, and the ones that backfire', (hits, asked, lots), ({(0, ANO, 1, None): 4308, (2, SPOLU, -1, None): 3857}, 2567985, 21))
votes = load(2021)[0]; less = changed(votes, 2, SPOLU, -3857)
equal('the seats of SPOLU now and without them', [allocate(v, COALITION[2021], 2)[0][SPOLU] for v in (votes, less)], [71, 72])
equal('under reading 1 the same absence wins nothing', allocate(less, COALITION[2021], 1)[0][SPOLU] <= 71, True, control=True)
done()
