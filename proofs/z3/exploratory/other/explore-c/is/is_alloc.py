# proof-id: pf-c514680af514
# Iceland, Kosningalog nr. 112/2021, art. 9, 109, 110 (exact procedure).
import json
from fractions import Fraction as F
CONS = ['NV', 'NA', 'SU', 'SV', 'RS', 'RN']
KS = {'NV': 6, 'NA': 9, 'SU': 9, 'SV': 12, 'RS': 9, 'RN': 9}     # kjordaemissaeti
JS = {'NV': 1, 'NA': 1, 'SU': 1, 'SV': 2, 'RS': 2, 'RN': 2}       # jofnunarsaeti

class Lot(Exception): pass

def load(f):
    d = json.load(open(f))['data']['data']
    votes = {c: {} for c in CONS}; seats = {c: {} for c in CONS}
    for r in d:
        a, p, c = r['key']; v = r['values'][0]
        if p == 'A' or c == 'AL' or v in ('.', '-', ''): continue
        (votes if a == '1' else seats if a == '3' else {}).setdefault(c, {})[p] = int(v) if a in '13' else None
    return votes, seats

def dhondt(vs, n):
    s = {p: 0 for p in vs}
    for _ in range(n):
        q = {p: F(vs[p], s[p] + 1) for p in vs}
        m = max(q.values()); w = [p for p in vs if q[p] == m]
        if len(w) > 1: raise Lot('109')
        s[w[0]] += 1
    return s

def allocate(votes):
    cs = {c: dhondt(votes[c], KS[c]) for c in CONS}              # art. 109
    nat = {}
    for c in CONS:
        for p, v in votes[c].items(): nat[p] = nat.get(p, 0) + v
    tot = sum(nat.values())
    Q = [p for p in nat if 100 * nat[p] >= 5 * tot]               # art. 110(1)
    cseats = {p: sum(cs[c].get(p, 0) for c in CONS) for p in Q}
    land_next = {p: 1 for p in Q}                                  # next landstala divisor offset
    land_dead = set()
    hl = {}                                                        # (party, cons, k) -> ratio
    for c in CONS:
        T = sum(votes[c].values())
        for p in Q:
            v = votes[c].get(p, 0); s = cs[c].get(p, 0)
            for k in (1, 2):
                hl[(p, c, k)] = F(v, (s + k) * T)
    adj = {c: {} for c in CONS}; filled = {c: 0 for c in CONS}
    for _ in range(sum(JS.values())):
        cand = {p: F(nat[p], cseats[p] + land_next[p]) for p in Q if p not in land_dead}
        m = max(cand.values()); w = [p for p in cand if cand[p] == m]
        if len(w) > 1: raise Lot('110 landstala')
        p = w[0]
        mine = {key: r for key, r in hl.items() if key[0] == p}
        mm = max(mine.values()); ww = [key for key in mine if mine[key] == mm]
        if len(ww) > 1: raise Lot('110 hlutfallstala')
        key = ww[0]; c = key[1]
        adj[c][p] = adj[c].get(p, 0) + 1; filled[c] += 1
        land_next[p] += 1; del hl[key]
        if filled[c] == JS[c]:
            for kk in [kk for kk in hl if kk[1] == c]: del hl[kk]         # 110(5)
        for q in Q:                                                    # 110(6)
            if q not in land_dead and not any(kk[0] == q for kk in hl): land_dead.add(q)
    total = {c: {p: cs[c].get(p, 0) + adj[c].get(p, 0) for p in votes[c]} for c in CONS}
    party = {}
    for c in CONS:
        for p, s in total[c].items(): party[p] = party.get(p, 0) + s
    return total, party, cs, adj
if __name__ == '__main__':
    import sys
    votes, seats = load(sys.argv[1])
    total, party, cs, adj = allocate(votes)
    ok = all(total[c].get(p, 0) == seats[c].get(p, 0) for c in CONS for p in votes[c])
    print('matches official per constituency:', ok)
    print('party', {p: s for p, s in party.items() if s})
    print('adj', adj)
