# proof-id: pf-491ecceec28e
"""Indonesia, Jakarta, governor's regulation 2 of 2014, articles 14 and 15: 28 members, but the eight groups add up to fewer.
Text: 14(2) "seluruhnya berjumlah 28 (dua puluh delapan) orang", then article 15, the groups a to h with 7, 4, 4, 3, 2, 2, 2 and 3 members (27).
Encoded: people by the groups they represent, one person possibly several.
Article 14(1) bases the number on how the synods grow; 14(2) and 15 still state it for the time of the regulation.
Assumed: the list of groups is complete ("terdiri dari") and each figure is the number of its members, not a minimum.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from boards import control, done, people, too_small

GROUPS = dict(a=7, b=4, c=4, d=3, e=2, f=2, g=2, h=3)
too_small(28, {g: (n, n) for g, n in GROUPS.items()})
for g in GROUPS:
    q = {**GROUPS, g: GROUPS[g] + 28 - sum(GROUPS.values())}; f, per, total = people(q)
    control(f'group {g} with {q[g]} members: 28', 'sat', f, [per[r] == n for r, n in q.items()], total == 28)
done()
