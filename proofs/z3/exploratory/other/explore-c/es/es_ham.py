# proof-id: pf-56e0c259cf7c
"""Spain, seats of the provinces in the Congress: has a province that grew faster ever lost a deputy to one that grew more slowly?
Text: LOREG (Organic Act 5/1985) article 162(2)-(3): two deputies for each province, the other 248 in proportion to population: whole parts of population / quota,
then one each to the provinces with the largest fractions; Ceuta and Melilla have one each.
Encoded: exact whole numbers; population registers of 1 January 1998 to 2021 (../data/es-padron.json, National Statistics Institute, table 2852).
Asked: all 276 pairs of years. Found: never, although the rule allows it: the last check gives populations where it happens.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from claim import done, equal, fail
import json

DATA = json.loads((Path(__file__).resolve().parent.parent / 'data/es-padron.json').read_text(encoding='utf8'))
POP = {int(y): {k: v for k, v in p.items() if k not in ('Ceuta', 'Melilla')} for y, p in DATA.items()}


def shares(people, seats):
    """Largest fractions; two equal fractions at the last seat end the script."""
    total = sum(people.values()); out = {k: v * seats // total for k, v in people.items()}; order = sorted(people, key=lambda k: -(people[k] * seats % total)); left = seats - sum(out.values())
    if left and people[order[left - 1]] * seats % total == people[order[left]] * seats % total: fail('equal fractions at the last seat')
    for k in order[:left]: out[k] += 1
    return out


def congress(year, size=350): return {k: v + 2 for k, v in shares(POP[year], size - 102).items()}


def swaps(p, q, a, b):
    """Pairs (i, j): i grew faster than j from p to q, yet i lost a seat and j won one."""
    return [(i, j) for i in a for j in a if b[i] < a[i] and b[j] > a[j] and q[i] * p[j] > q[j] * p[i]]


if __name__ == '__main__':
    A = {y: congress(y) for y in POP}; years = sorted(POP)
    equal('50 provinces and 350 deputies in every year', {(len(a), sum(a.values()) + 2) for a in A.values()}, {(50, 350)})
    pairs = [(x, y) for x in years for y in years if x < y]
    equal('pairs of years, and those where a faster-growing province lost a deputy to a slower one', (len(pairs), [t for t in pairs if swaps(POP[t[0]], POP[t[1]], A[t[0]], A[t[1]])]), (276, []))
    equal('provinces whose number changed between the registers of 1 January 2007 and 2018', {k: (A[2007][k], A[2018][k]) for k in A[2007] if A[2007][k] != A[2018][k]}, {'Asturias': (8, 7), 'Barcelona': (31, 32), 'Jaén': (6, 5), 'León': (5, 4), 'Madrid': (35, 37), 'Málaga': (10, 11), 'Valencia/València': (16, 15)})
    p, q = dict(A=2832, B=1317, C=1547), dict(A=2879, B=1319, C=1574)
    equal('the rule allows it: C grows by 1.75 % and loses a seat, A grows by 1.66 % and wins one', (shares(p, 248), shares(q, 248), swaps(p, q, shares(p, 248), shares(q, 248))), (dict(A=123, B=57, C=68), dict(A=124, B=57, C=67), [('C', 'A')]), control=True)
    done()
