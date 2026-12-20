# proof-id: pf-3502ab7d2fe4
"""w5: Estonia, Riigikogu Election Act § 62 as one system.
§ 62(1) simple quota = valid votes in the district / mandates of the district.
§ 62(3) a party gets as many mandates as the number of times its district votes exceed the quota; one more if the remainder is at least 75% of the quota;
        a party with at least 75% of a quota also gets a mandate.
§ 62(4) the mandates NOT distributed in the districts are compensation mandates.
Questions: (a) can a district hand out more mandates than it has; the most extra mandates; (b) can all districts together hand out more than 101,
so that the number of compensation mandates of § 62(4) is negative and the text has no rule."""
import json, sys, time
from z3 import *

def district(o, m, n, tag, vmax=200000):
    v = [Int(f'v_{tag}_{i}') for i in range(n)]; f = [Int(f'f_{tag}_{i}') for i in range(n)]; b = [Int(f'b_{tag}_{i}') for i in range(n)]
    V = Sum(v)
    for i in range(n):
        o.add(v[i] >= 1, v[i] <= vmax, f[i] >= 0, f[i] <= m, b[i] >= 0, b[i] <= 1)
        for a in range(m + 1):
            # f = number of whole quotas (quota = V/m, kept exact by cross-multiplying); exact multiples excluded so 'exceeds' and 'contains' agree
            o.add(Implies(f[i] == a, And(a * V < v[i] * m, v[i] * m < (a + 1) * V)))
            o.add(Implies(f[i] == a, b[i] == If(4 * (v[i] * m - a * V) >= 3 * V, 1, 0)))
    return v, f, b

def q_district(m, n, maximise=True, clean=False, robust=False):
    o = Optimize(); o.set('timeout', 120000)
    v, f, b = district(o, m, n, 'd')
    extra = Int('extra'); o.add(extra == Sum(f) + (0 if clean else Sum(b)) - m)
    o.add(extra >= 1)
    # realism: every list has at least 5% of the district vote (so the national 5% condition can hold with the same pattern everywhere)
    for x in v: o.add(20 * x >= Sum(v))
    if robust:
        # a witness away from every edge: 40,000 to 60,000 valid votes; every remainder at least 2% of the vote away from the 75% line and from a whole quota
        V_ = Sum(v); o.add(V_ >= 40000, V_ <= 60000)
        for i in range(n):
            for a in range(m + 1):
                rem = v[i] * m - a * V_
                o.add(Implies(f[i] == a, And(Or(4 * rem >= 3 * V_ + 4 * m * V_ / 50, 4 * rem <= 3 * V_ - 4 * m * V_ / 50), 50 * rem >= m * V_, 50 * ((a + 1) * V_ - v[i] * m) >= m * V_)))
    if maximise: o.maximize(extra)
    if not robust: o.minimize(Sum(v))
    t = time.time(); r = o.check(); dt = round(time.time() - t, 2)
    out = {'m': m, 'lists': n, 'result': str(r), 'seconds': dt, 'assertions': len(o.assertions())}
    if r == sat:
        M = o.model(); vv = [M.eval(x).as_long() for x in v]; V = sum(vv)
        out.update({'votes': vv, 'quota': '%d/%d = %.2f' % (V, m, V / m), 'whole_quotas': [M.eval(x).as_long() for x in f], 'bonus_75': [M.eval(x).as_long() for x in b],
                    'mandates_handed_out': sum(M.eval(x).as_long() for x in f) + sum(M.eval(x).as_long() for x in b), 'extra': M.eval(extra).as_long(),
                    'shares_pct': [round(100 * x / V, 2) for x in vv]})
    return out

def q_national(D=12, total=101, n=4, mlo=5, mhi=15):
    """12 districts, magnitudes chosen by the solver (sum 101, each mlo..mhi); the same lists stand everywhere; can the districts hand out more than 101?"""
    o = Optimize(); o.set('timeout', 600000)
    tot = []; mags = []; rows = []
    for d in range(D):
        m = Int(f'm_{d}'); o.add(m >= mlo, m <= mhi); mags.append(m)
        # magnitude symbolic: pick it by case split so every product stays linear
        seats = Int(f'seats_{d}'); cases = []
        vs = [Int(f'v_{d}_{i}') for i in range(n)]
        for x in vs: o.add(x >= 1, x <= 50000)
        V = Sum(vs)
        fs = [Int(f'f_{d}_{i}') for i in range(n)]; bs = [Int(f'b_{d}_{i}') for i in range(n)]
        for i in range(n):
            o.add(fs[i] >= 0, fs[i] <= mhi, bs[i] >= 0, bs[i] <= 1)
            for mm in range(mlo, mhi + 1):
                for a in range(mm + 1):
                    o.add(Implies(And(m == mm, fs[i] == a), And(a * V < vs[i] * mm, vs[i] * mm < (a + 1) * V, bs[i] == If(4 * (vs[i] * mm - a * V) >= 3 * V, 1, 0))))
            o.add(fs[i] <= m)
        o.add(seats == Sum(fs) + Sum(bs)); tot.append(seats); rows.append((vs, fs, bs))
    o.add(Sum(mags) == total)
    nat = [Sum([rows[d][0][i] for d in range(D)]) for i in range(n)]; allv = Sum(nat)
    for x in nat: o.add(20 * x >= allv)                # every party has 5% nationwide (§ 62(3))
    T = Int('district_mandates'); o.add(T == Sum(tot)); o.add(T > total)
    o.maximize(T)
    t = time.time(); r = o.check(); dt = round(time.time() - t, 2)
    out = {'result': str(r), 'seconds': dt, 'assertions': len(o.assertions())}
    if r == sat:
        M = o.model(); ev = lambda x: M.eval(x, model_completion=True).as_long()
        out['district_mandates'] = ev(T); out['compensation_mandates_by_62_4'] = total - ev(T)
        out['districts'] = [{'mandates': ev(mags[d]), 'votes': [ev(x) for x in rows[d][0]], 'handed_out': ev(tot[d])} for d in range(D)]
    return out

if __name__ == "__main__":
    res = {'district': [], 'twin_clean': [], 'national': None}
    for m in (5, 6, 7, 8, 10, 13, 15):
        for n in (4, 5, 6, 8):
            if n == 8 and m < 8: continue
            r = q_district(m, n); res['district'].append(r); print(json.dumps(r)[:400], flush=True)
    res['robust'] = []
    for m, n in ((5, 5), (6, 6), (7, 6), (8, 6), (10, 6), (13, 6)):
        r = q_district(m, n, maximise=False, robust=True); res['robust'].append(r); print('robust', json.dumps(r)[:420], flush=True)
    # clean twin: the same rule without the 75% sentences must never over-allocate
    for m in (5, 7, 10):
        r = q_district(m, 4, clean=True); res['twin_clean'].append(r); print('twin', json.dumps(r)[:200], flush=True)
    res['national'] = q_national(); print(json.dumps(res['national'])[:1500], flush=True)
    pass  # a local setup line (host or path) is not published
