# proof-id: pf-e30f59158a5b
# Audit for the 2021 witness: s.50(4) subtraction events and lot cases in every
# one-party one-region family (add / remove / transfer) for d < DMAX.
import sys
from multiprocessing import Pool
src = open('cz_alloc.py').read().replace('            over -= 1', '            over -= 1; EVENTS.append(i)')
ns = {'EVENTS': []}; exec(compile(src, 'cz_alloc', 'exec'), ns)
regions, names = ns['load']('vysledky2021.xml'); base = [dict(r['votes']) for r in regions]; C = {13: 3, 17: 2}
DMAX = int(sys.argv[1])
B = ns['allocate'](base, C)
def job(t):
    p, a, mode, q = t
    rv = [dict(x) for x in base]; lots = []; subs = 0; hits = []
    for d in range(1, DMAX):
        if mode == '+': rv[a][p] = base[a][p] + d
        elif mode == '-':
            if base[a][p] < d: break
            rv[a][p] = base[a][p] - d
        else:
            if base[a][q] < d: break
            rv[a][p] = base[a][p] + d; rv[a][q] = base[a][q] - d
        ns['EVENTS'].clear()
        try: S = ns['allocate'](rv, C)
        except Exception as e: lots.append((d, str(e))); continue
        subs += bool(ns['EVENTS'])
        dp = S[p] - B[p]
        if (mode != '-' and dp < 0) or (mode == '-' and dp > 0): hits.append(d)
    return (t, lots, subs, hits[:1])
if __name__ == '__main__':
    ns['EVENTS'].clear(); ns['allocate'](base, C); print('base subtractions', list(ns['EVENTS']))
    rv = [dict(x) for x in base]; rv[0][20] += 4308; ns['EVENTS'].clear(); print('witness', ns['allocate'](rv, C), 'subtractions', list(ns['EVENTS']))
    nat = {}
    for rv in base:
        for p, v in rv.items(): nat[p] = nat.get(p, 0) + v
    donors = sorted(nat, key=lambda p: -nat[p])[:10]
    tasks = [(p, a, m, None) for p in B for a in range(14) for m in '+-'] + [(p, a, 't', q) for p in B for a in range(14) for q in donors if q != p]
    with Pool(96) as pool: res = pool.map(job, tasks, chunksize=1)
    print('families', len(tasks), 'lots', sum(len(r[1]) for r in res), 'runs with s50(4) subtraction', sum(r[2] for r in res), 'hits below DMAX', [(r[0], r[3]) for r in res if r[3]])
    print('lot cases', [(r[0], r[1][:3]) for r in res if r[1]][:10])
