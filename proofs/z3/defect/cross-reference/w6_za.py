# proof-id: pf-9abbdfecc3b8
"""w6: South Africa, Electoral Act Schedule 1A (as substituted in 2023), items 5 and 6 as one system.
item 5: regional quota = floor(valid votes in the region / (seats of the region + 1)) + 1; whole quotas, then highest surpluses.
item 6(a): national quota = floor(votes for parties on BOTH ballots / (Assembly seats + 1 - independents' seats)) + 1.
item 6(b)-(c): each party: (its regional-ballot votes + its compensatory-ballot votes) / quota, then highest surpluses.
item 6(d): compensatory seats = that aggregate MINUS the party's regional seats.
Question: can 6(d) give a negative number (more regional seats than the aggregate), for which the text has no rule?"""
import json, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z3 import *
from w2_engine import alloc, concrete, stats
REG = dict(kind='lr', qden_add=1, qround='floor1', qbase='valid', open_below=True)
def query(variant, mA=20, S=400, timeout=900000):
    sol = Solver(); sol.set('timeout', timeout)
    rA = [Int(f'rA_{i}') for i in range(3)]      # regional ballot, region A: party P (0), X, Y
    rB = [Int(f'rB_{i}') for i in range(3)]      # regional ballot, rest of the country (P does not stand there)
    nat = [Int(f'n_{i}') for i in range(3)]      # compensatory (national) ballot, whole country
    for x in rA + rB + nat: sol.add(x >= 0, x <= 30000000)
    sol.add(rB[0] == 0)
    VA = Sum(rA); V = Sum(rA) + Sum(rB)
    sol.add(V >= 10000000, V <= 20000000, Sum(nat) == V)          # every voter casts both ballots
    B = Int('B'); sol.add(B == 0)
    sA, _ = alloc(sol, REG, mA, rA, B, 'regA')                     # item 5 in region A (mA seats)
    both = [rA[i] + rB[i] + nat[i] for i in range(3)]
    agg, _ = alloc(sol, REG, S, both, B, 'nat')                    # item 6(a)-(c): quota floor(T/(S+1))+1 on both ballots
    comp = Int('compensatory_P'); sol.add(comp == agg[0] - sA[0])
    if variant == 'regional_only_equal_turnout':
        sol.add(nat[0] == 0, 200 * VA == mA * V)                   # region A has exactly its share of the votes (20 of 200 regional seats)
    elif variant == 'half_split_low_turnout':
        sol.add(2 * nat[0] >= rA[0], 200 * VA <= mA * V, 400 * VA >= mA * V)   # at least half of P's regional voters also vote P nationally; turnout in A between half and all of the average
    elif variant == 'clean_twin':
        sol.add(nat[0] == rA[0], 200 * VA == mA * V)               # same voters on both ballots, equal turnout: must be impossible
    sol.add(comp < 0)
    t = time.time(); r = sol.check(); dt = round(time.time() - t, 1)
    out = {'variant': variant, 'result': str(r), 'seconds': dt, 'assertions': len(sol.assertions()), 'stats': stats(sol)}
    if r == sat:
        m = sol.model(); ev = lambda x: m.eval(x, model_completion=True).as_long()
        a = [ev(x) for x in rA]; b = [ev(x) for x in rB]; n = [ev(x) for x in nat]; bt = [a[i] + b[i] + n[i] for i in range(3)]
        out['witness'] = {'region_A_seats': mA, 'regional_ballot_region_A': a, 'regional_ballot_rest': b, 'national_ballot': n,
                          'regional_quota_A': sum(a) // (mA + 1) + 1, 'regional_seats_A': [ev(x) for x in sA], 'both_ballots': bt,
                          'national_quota': sum(bt) // (S + 1) + 1, 'aggregate': [ev(x) for x in agg], 'compensatory_P': ev(comp)}
        out['replayed_by_reference_code'] = (concrete(REG, mA, a, 0) == out['witness']['regional_seats_A'] and concrete(REG, S, bt, 0) == out['witness']['aggregate'])
    return out
if __name__ == '__main__':
    res = [query(v) for v in ('regional_only_equal_turnout', 'half_split_low_turnout', 'clean_twin')]
    pass  # a local setup line (host or path) is not published
    for r in res: print(json.dumps({k: v for k, v in r.items() if k != 'stats'})[:700])
