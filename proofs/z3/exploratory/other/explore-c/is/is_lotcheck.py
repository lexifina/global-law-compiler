# proof-id: pf-63791d0736fb
"""Iceland, Election Act 112/2021 articles 109(3) and 110(2)4: could a lot make a smaller number of votes backfire?
Text, encoding and data: see is_alloc.py; the figures at which a lot decides come from is_scan.py, for every list, constituency and number of votes.
Asked: at each such figure, both ways the lot can fall. Assumed: when several lots are needed at one figure they fall the same way; each has two outcomes here.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from claim import done, equal
from is_alloc import CONS, VOTES, allocate, changed
from is_scan import BASE, LISTS, PARTY, outcomes

near = {}; nation = set(); lots = 0
for c in CONS:
    for p in LISTS:
        for sign, last in ((1, 10 ** 15), (-1, VOTES[c][p])):
            for d in [a for a, b, s in outcomes(c, p, sign, last) if s[0] == 'lot']:
                lots += 1
                for tie in (False, True):
                    seats, party, _ = allocate(changed(c, p, sign * d), tie)
                    if sign * (seats[c][p] - BASE[c][p]) < 0: near.setdefault((c, p, sign), set()).add(d)
                    if sign * (party[p] - PARTY[p]) < 0: nation.add((c, p, sign, d))
equal('figures at which a lot decides', lots, 1211)
equal('the only ones where a lot can turn the votes against the list are the last figure before a run already found', {k: sorted(v) for k, v in near.items()}, {('SV', 'F', 1): [106], ('SV', 'S', -1): [159], ('SV', 'B', -1): [1935]})
equal('and no lot costs a list a national seat for more votes', nation, set())
equal('at 106 it matters which way the lot falls', [allocate(changed('SV', 'F', 106), t)[0]['SV']['F'] for t in (False, True)], [1, 2], control=True)
done()
