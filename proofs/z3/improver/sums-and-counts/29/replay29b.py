# proof-id: pf-33e76a079f7f
# replay29: RO Order 3325/2008 Annex 1 (57 rows + TOTAL GENERAL), Art 3 (493) and Annex 5 sheet 30.
# Minimum number of printed cells that must change so that every footing holds; enumerate all minimum change-sets.
import sys, re, json, hashlib, z3 as z
seed = int(sys.argv[1]); z.set_param('smt.random_seed', seed); z.set_param('sat.random_seed', seed)
rows = []
for l in open('A1.md'):
    m = re.match(r'(\d+) (.*?) ((?:\d+ ){17}\d+)\s*$', l.strip() + ' ')
    if m: rows.append(list(map(int, m.group(3).split())))
assert len(rows) == 57 and rows[29] == [0,37,0,0,0,0,0,0,0,0,247,84,0,92,0,0,462,2]
NAT = [3632,2594,4445,1349,1861,6193,6933,1665,483,1003,1970,24802,546,497,3713,312,62000,493]  # official TOTAL GENERAL
SH = rows[29][:]  # Annex 5 sheet 30: same 16 fields, TOTAL 462, din care romi 2 (official page)
ART3 = 493
def build(scope):
    cells, A = {}, []
    def cell(name, v): x = z.Int(name); cells[name] = (x, v); A.append(x >= 0); return x
    R = [[cell('r%d_%d' % (i + 1, k), v) for k, v in enumerate(r)] for i, r in enumerate(rows)]
    for r in R: A += [z.Sum(r[:16]) == r[16], r[17] <= r[16]]
    if 'nat' in scope:
        N = [cell('nat_%d' % k, v) for k, v in enumerate(NAT)]
        A += [N[k] == z.Sum([r[k] for r in R]) for k in range(18)] + [z.Sum(N[:16]) == N[16]]
        A.append(cell('art3', ART3) == N[17])
    if 'sheet' in scope:
        S = [cell('s30_%d' % k, v) for k, v in enumerate(SH)]
        A += [S[k] == R[29][k] for k in range(18)] + [z.Sum(S[:16]) == S[16]]
    return cells, A
def minimum(scope, cap=40):
    cells, A = build(scope)
    d = {n: z.Bool('d_' + n) for n in cells}
    A = A + [z.Implies(z.Not(d[n]), x == v) for n, (x, v) in cells.items()]
    D = list(d.values()); best = None
    for k in range(0, 6):  # smallest k with a consistent table (cardinality, exact)
        s = z.Solver(); s.add(A); s.add(z.AtMost(*D, k))
        if str(s.check()) == 'sat': best = k; break
    assert best is not None
    sets = []
    while len(sets) < cap and str(s.check()) == 'sat':
        m = s.model(); cs = sorted(n for n, (x, v) in cells.items() if m.eval(x).as_long() != v)
        assert len(cs) == best
        sets.append({n: [cells[n][1], m.eval(cells[n][0]).as_long()] for n in cs})
        s.add(z.Or([z.Not(d[n]) for n in cs]))  # block this change-set (and supersets)
    sets.sort(key=lambda d: json.dumps(sorted(d.items())))
    return best, sets
out = {}
for scope in ([], ['nat'], ['nat', 'sheet']):
    best, sets = minimum(scope)
    out['+'.join(['A1rows'] + scope)] = {'min_edits': best, 'n_min_sets': len(sets), 'sets': sets}
txt = json.dumps(out, sort_keys=True)
print(seed, hashlib.sha256(txt.encode()).hexdigest()[:16])
for k, v in out.items():
    print(k, 'min', v['min_edits'], 'sets', v['n_min_sets'], [sorted(s) for s in v['sets']][:4], '...')
print(json.dumps(out["A1rows+nat+sheet"]["sets"]))
