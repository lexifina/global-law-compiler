# proof-id: pf-63791d0736fb
# For every party/constituency/sign family and d < LIMIT, evaluate every lot outcome
# (ties resolved both ways) and report any constituency-level or national reversal.
import sys
from multiprocessing import Pool
src = open('is_alloc.py').read()
src = src.replace("if len(w) > 1: raise Lot('109')", "w = sorted(w, reverse=TIE)")
src = src.replace("if len(w) > 1: raise Lot('110 landstala')", "w = sorted(w, reverse=TIE)")
src = src.replace("if len(ww) > 1: raise Lot('110 hlutfallstala')", "ww = sorted(ww, reverse=TIE)")
LIMIT = int(sys.argv[1])
def run(v, tie):
    ns = {'TIE': tie, '__name__': 'x'}; exec(compile(src, 'a', 'exec'), ns)
    return ns['allocate'](v)
from is_alloc import load, allocate, CONS, Lot
votes, _ = load('is2024.json')
T0, P0, _, _ = allocate(votes)
def job(t):
    p, c, mode = t; out = []
    for d in range(1, LIMIT):
        v = {cc: dict(votes[cc]) for cc in CONS}; v[c][p] += d if mode == '+' else -d
        if v[c][p] < 0: break
        try: allocate(v); continue
        except Lot: pass
        for tie in (False, True):
            T, P, _, _ = run(v, tie)
            dn, dc = P[p] - P0[p], T[c][p] - T0[c][p]
            if (mode == '+' and (dn < 0 or dc < 0)) or (mode == '-' and (dn > 0 or dc > 0)):
                out.append((d, tie, dn, dc))
    return (t, out)
if __name__ == '__main__':
    tasks = [(p, c, m) for p in 'BCDFMS' for c in CONS for m in '+-']
    with Pool(12) as pool: res = pool.map(job, tasks)
    print('lot branches with a reversal below', LIMIT, ':', [r for r in res if r[1]])
