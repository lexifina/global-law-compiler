# proof-id: pf-68e692529345
"""Czech Republic, Act 247/1995 sections 48 to 51: is 4,308 the smallest number of votes that backfires in 2021?
Text, data and encoding: see cz_alloc.py. Asked: every list in the count, every region, votes gained, lost, or taken from one of the ten largest other lists, up to 4,308.
Every number is looked at, because the rounding of section 50 makes the answer jump back and forth. cz_every.py drops the limit and gives all numbers that backfire.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from claim import done, equal
from cz_alloc import *


def search(year, reading, last):
    votes = load(year)[0]; base = allocate(votes, COALITION[year], reading)[0]; nation = {p: sum(v.get(p, 0) for v in votes) for p in votes[0]}
    others = sorted(nation, key=lambda p: -nation[p])[:10]; hits = {}; asked = lots = 0
    for i in range(len(votes)):
        for p in base:
            for sign, giver in [(1, None), (-1, None)] + [(1, q) for q in others if q != p]:
                for d, s in family(votes, COALITION[year], reading, i, p, sign, giver, last):
                    asked += 1; lots += s is None
                    if s and sign * (s.get(p, 0) - base[p]) < 0: hits[i, p, sign, giver] = d; break
    return hits, asked, lots


if __name__ == '__main__':
    hits, asked, lots = search(2021, 1, 4308)
    equal('2,568,436 changed results looked at, 21 of them decided by lot; the only one that backfires', (hits, asked, lots), ({(0, ANO, 1, None): 4308}, 2568436, 21))
    equal('planted fault: against a base one seat too high for ANO the search answers at once', any(s and s[ANO] < 73 for _, s in family(load(2021)[0], COALITION[2021], 1, 0, ANO, 1, None, 1)), True, control=True)
    done()
