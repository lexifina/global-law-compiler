# proof-id: pf-a1d423bab453
import sys, json
from multiprocessing import Pool
from is_alloc import load, allocate, CONS, Lot
FILE, N = sys.argv[1], int(sys.argv[2])
votes, _ = load(FILE)
T0, P0, _, _ = allocate(votes)
PARTIES = [p for p in P0 if P0[p] > 0]
def job(t):
    p, c, mode = t
    first = {}; lots = 0
    for d in range(1, N + 1):
        v = {cc: dict(votes[cc]) for cc in CONS}
        v[c][p] += d if mode == '+' else -d
        if v[c][p] < 0: break
        try: T, P, _, _ = allocate(v)
        except Lot: lots += 1; continue
        dn, dc = P.get(p, 0) - P0[p], T[c].get(p, 0) - T0[c].get(p, 0)
        bad_n = dn < 0 if mode == '+' else dn > 0
        bad_c = dc < 0 if mode == '+' else dc > 0
        if bad_n and 'national' not in first:
            first['national'] = (d, {q: P.get(q, 0) - P0[q] for q in P0 if P.get(q, 0) != P0[q]})
        if bad_c and 'constituency' not in first:
            first['constituency'] = (d, dc, {(cc, q): T[cc][q] - T0[cc].get(q, 0) for cc in CONS for q in T[cc] if T[cc][q] != T0[cc].get(q, 0)})
        if len(first) == 2: break
    return (t, first, lots)
if __name__ == '__main__':
    tasks = [(p, c, m) for p in PARTIES for c in CONS for m in '+-']
    with Pool(12) as pool: res = pool.map(job, tasks, chunksize=1)
    for kind in ('national', 'constituency'):
        hits = sorted([(r[1][kind][0], r[0], r[1][kind][1:]) for r in res if kind in r[1]])
        print(kind, 'hits', len(hits))
        for h in hits[:8]: print('  ', h)
    print('lots', sum(r[2] for r in res))
    json.dump([(r[0], {k: str(v) for k, v in r[1].items()}, r[2]) for r in res], open(FILE + f'.scan{N}.json', 'w'))
