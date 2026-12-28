# proof-id: pf-07f86d60cfe9
"""Switzerland, seats of the cantons in the National Council: has a canton that grew faster ever lost a seat to one that grew more slowly?
Text: Political Rights Act article 17: a canton below the next whole number above population / seats has one seat and drops out, again and again; the others
have as many seats as that number is contained in their population; the seats left go to the largest remainders.
Encoded: exact whole numbers; permanent population at the end of 2010 to 2025 (../data/ch-population.json, Federal Statistical Office). The law counts the
population registers of the year before the election year's; the check with the ordinance for the council elected in 2019 (SR 161.12) shows they agree there.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from claim import done, equal, fail
import json

POP = {int(y): p for y, p in json.loads((Path(__file__).resolve().parent.parent / 'data/ch-population.json').read_text(encoding='utf8')).items()}


def council(people, seats=200):
    out = {}; rest = dict(people); left = seats
    while True:
        number = sum(rest.values()) // left + 1; small = [k for k in rest if rest[k] < number]
        if not small: break
        for k in small: out[k] = 1; del rest[k]; left -= 1
    for k in rest: out[k] = rest[k] // number
    more = seats - sum(out.values()); order = sorted(rest, key=lambda k: -(rest[k] % number))
    if 0 < more < len(order) and rest[order[more - 1]] % number == rest[order[more]] % number: fail('equal remainders at the last seat')
    for k in order[:more]: out[k] += 1
    return out


def swaps(p, q, a, b): return [(i, j) for i in a for j in a if b[i] < a[i] and b[j] > a[j] and q[i] * p[j] > q[j] * p[i]]


A = {y: council(p) for y, p in POP.items()}; ORDINANCE = dict(ZH=35, BE=24, LU=9, UR=1, SZ=4, OW=1, NW=1, GL=1, ZG=3, FR=7, SO=6, BS=5, BL=7, SH=2, AR=1, AI=1, SG=12, GR=5, AG=16, TG=6, TI=8, VD=19, VS=8, NE=4, GE=12, JU=2)
equal('population at the end of 2016: the seats fixed by ordinance SR 161.12 article 1', A[2016] == ORDINANCE, True)
pairs = [(x, y) for x in sorted(POP) for y in sorted(POP) if x < y]
equal('pairs of years, and those where a faster-growing canton lost a seat to a slower one', (len(pairs), [t for t in pairs if swaps(POP[t[0]], POP[t[1]], A[t[0]], A[t[1]])]), (120, []))
p, q = dict(A=546, B=2688, C=1918), dict(A=555, B=2702, C=1940)
equal('the rule allows it: A grows by 1.65 % and loses a seat, C grows by 1.15 % and wins one', (council(p), council(q), swaps(p, q, council(p), council(q))), (dict(A=22, B=104, C=74), dict(A=21, B=104, C=75), [('A', 'C')]), control=True)
done()
