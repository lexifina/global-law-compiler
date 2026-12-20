# proof-id: pf-6616a2b793f6
# Czech Act 247/1995 Sb., ss. 48-51 (text as amended by 189/2021 Sb.)
import xml.etree.ElementTree as ET, sys
from fractions import Fraction as F
NS = '{http://www.volby.cz/ps/}'

def rnd(fr):  # "zaokrouhlene na jednotky": half up for positive numbers
    return int((2*fr.numerator + fr.denominator) // (2*fr.denominator))

def load(path):
    r = ET.parse(path).getroot()
    regions = []
    for k in r.findall(NS+'KRAJ'):
        u = k.find(NS+'UCAST')
        votes = {}
        seats = {}
        for s in k.findall(NS+'STRANA'):
            h = s.find(NS+'HODNOTY_STRANA')
            votes[int(s.get('KSTRANA'))] = int(h.get('HLASY'))
            seats[int(s.get('KSTRANA'))] = int(h.get('MANDATY', 0))
        regions.append(dict(id=int(k.get('CIS_KRAJ')), name=k.get('NAZ_KRAJ'), M=int(k.get('POCMANDATU')),
                            valid=int(u.get('PLATNE_HLASY')), votes=votes, seats=seats))
    names = {}
    for s in r.iter(NS+'STRANA'):
        names[int(s.get('KSTRANA'))] = s.get('NAZ_STR')
    return regions, names

def allocate(regvotes, coalition_size, total=200, detail=False):
    """regvotes: list of dict party->votes (valid votes per region; all parties).
    coalition_size: party -> number of member parties (1 = single party)."""
    R = len(regvotes)
    V = [sum(rv.values()) for rv in regvotes]
    # s.48
    rmc = rnd(F(sum(V), total))
    M = [v // rmc for v in V]
    rem = [v % rmc for v in V]
    left = total - sum(M)
    assert left >= 0
    order = sorted(range(R), key=lambda i: -rem[i])
    if left and rem[order[left-1]] == rem[order[left]] if left < R else False:
        raise ValueError('lot s48')
    for i in order[:left]:
        M[i] += 1
    # s.49
    nat = {}
    for rv in regvotes:
        for p, v in rv.items():
            nat[p] = nat.get(p, 0) + v
    Vtot = sum(nat.values())
    def thr(p):
        c = coalition_size.get(p, 1)
        return 5 if c == 1 else (8 if c == 2 else 11)
    passed = [p for p in nat if 100*nat[p] >= thr(p)*Vtot]
    assert len(passed) >= 2
    # s.50 first scrutiny
    s1 = {p: 0 for p in passed}
    remainders = {}  # (region, party) -> remainder
    regseats = [{} for _ in range(R)]
    for i, rv in enumerate(regvotes):
        tot = sum(rv.get(p, 0) for p in passed)
        q = rnd(F(tot, M[i] + 2))
        a = {p: rv.get(p, 0) // q for p in passed}
        r = {p: rv.get(p, 0) - a[p]*q for p in passed}
        over = sum(a.values()) - M[i]
        while over > 0:
            # smallest remainder; tie -> fewer votes; then lot
            cand = [p for p in passed if a[p] > 0]
            key = lambda p: (r[p], rv.get(p, 0))
            cand.sort(key=key)
            if len(cand) > 1 and key(cand[0]) == key(cand[1]):
                raise ValueError('lot s50(4)')
            p = cand[0]
            a[p] -= 1
            r[p] += q   # remainder after the subtraction (practice: votes not used for seats)
            over -= 1
        for p in passed:
            s1[p] += a[p]
            regseats[i][p] = a[p]
            remainders[(i, p)] = r[p]
    # s.51 second scrutiny
    k = total - sum(s1.values())
    zb = {p: sum(remainders[(i, p)] for i in range(R)) for p in passed}
    # party with no first-scrutiny seat: all its votes (= remainders already, since a=0)
    s2 = {p: 0 for p in passed}
    if k > 0:
        Z = sum(zb.values())
        rq = rnd(F(Z, k + 1))
        for p in passed:
            s2[p] = zb[p] // rq
        rr = {p: zb[p] - s2[p]*rq for p in passed}
        got = sum(s2.values())
        if got < k:
            key = lambda p: (-rr[p], -zb[p], -nat[p])
            order = sorted(passed, key=key)
            need = k - got
            if need < len(order) and key(order[need-1]) == key(order[need]):
                raise ValueError('lot s51(3)')
            for p in order[:need]:
                s2[p] += 1
        elif got > k:
            assert got == k + 1, (got, k)
            key = lambda p: (rr[p], nat[p])
            order = sorted([p for p in passed if s2[p] > 0], key=key)
            if len(order) > 1 and key(order[0]) == key(order[1]):
                raise ValueError('lot s51(4)')
            s2[order[0]] -= 1
    seats = {p: s1[p] + s2[p] for p in passed}
    if detail:
        return dict(M=M, rmc=rmc, passed=passed, s1=s1, s2=s2, k=k, seats=seats, regseats=regseats, remainders=remainders, zb=zb)
    return seats

if __name__ == '__main__':
    regions, names = load(sys.argv[1])
    regvotes = [r['votes'] for r in regions]
    coal = {int(x.split(':')[0]): int(x.split(':')[1]) for x in sys.argv[2:]}
    d = allocate(regvotes, coal, detail=True)
    print('M computed', d['M'])
    print('M official', [r['M'] for r in regions])
    print('rmc', d['rmc'], 'k', d['k'])
    off = {}
    for r in regions:
        for p, s in r['seats'].items():
            off[p] = off.get(p, 0) + s
    for p in d['passed']:
        print(p, names[p][:40], 's1', d['s1'][p], 's2', d['s2'][p], 'tot', d['seats'][p], 'official', off.get(p))
