# proof-id: pf-29829c029fa3
# Exhaustive scan over one-dimensional perturbations of an official result.
# modes: add P votes in A (+), remove P votes in A (-), move votes Q->P in A (t)
import sys, json
from multiprocessing import Pool
from cz_alloc_alt import load, allocate
FILE = sys.argv[1]; N = int(sys.argv[2])
COAL = {int(x.split(':')[0]): int(x.split(':')[1]) for x in sys.argv[3:]}
regions, names = load(FILE)
base = [dict(r['votes']) for r in regions]
B = allocate(base, COAL)
nat = {}
for rv in base:
    for p, v in rv.items(): nat[p] = nat.get(p, 0) + v
OTH = sorted(nat, key=lambda p: -nat[p])[:10]   # donor parties for transfers

def job(args):
    p, a, mode, q = args
    rv = [dict(x) for x in base]
    hits = []; lots = 0
    for d in range(1, N+1):
        if mode == '+': rv[a][p] = base[a][p] + d
        elif mode == '-':
            if base[a][p] - d < 0: break
            rv[a][p] = base[a][p] - d
        else:  # move d votes from q to p (p gains)
            if base[a][q] - d < 0: break
            rv[a][p] = base[a][p] + d; rv[a][q] = base[a][q] - d
        try:
            S = allocate(rv, COAL)
        except (ValueError, AssertionError):
            lots += 1; continue
        dp = S.get(p, 0) - B.get(p, 0)
        if (mode != '-' and dp < 0) or (mode == '-' and dp > 0):
            hits.append((d, dp, {k: S.get(k,0)-B.get(k,0) for k in set(S)|set(B) if S.get(k,0)!=B.get(k,0)}))
            break
    return (p, a, mode, q, hits, lots)

if __name__ == '__main__':
    tasks = [(p, a, m, None) for p in B for a in range(len(base)) for m in '+-']
    tasks += [(p, a, 't', q) for p in B for a in range(len(base)) for q in OTH if q != p]
    with Pool(96) as pool:
        res = pool.map(job, tasks, chunksize=1)
    out = sorted([r for r in res if r[4]], key=lambda r: r[4][0][0])
    for r in out[:25]:
        print(names[r[0]][:14], regions[r[1]]['name'][:14], r[2], (names[r[3]][:14] if r[3] else ''), r[4][0])
    json.dump(out, open(FILE + f'.scan_{N}.json', 'w'))
    print('base', B, 'tasks', len(tasks), 'with hits', len(out))
