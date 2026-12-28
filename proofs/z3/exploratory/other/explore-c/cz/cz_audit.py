# proof-id: pf-e30f59158a5b
"""Czech Republic, Act 247/1995 sections 48 to 51: does a small number of votes backfire in 2025?
Text, data and encoding: see cz_alloc.py; the same families of changes as cz_scan2.py. This replay looks at changes up to 1,500 votes, computed
one by one. No larger number backfires either: cz_every.py looks at all of them.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from claim import done, equal
from cz_alloc import *


from cz_scan2 import search

last = int(sys.argv[1]) if len(sys.argv) > 1 else 1500; hits, asked, lots = search(2025, 1, last); print(asked, 'changed results,', lots, 'by lot')
equal(f'changes up to {last:,} votes that backfire', hits, {})
votes = load(2025)[0]; base = allocate(votes, COALITION[2025])
equal('planted fault: against a base one seat too high the search answers at once', any(s and s[22] < base[0][22] + 1 for _, s in family(votes, COALITION[2025], 1, 0, 22, 1, None, 1)), True, control=True)
done()
