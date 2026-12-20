# proof-id: pf-9fe0b3c1044d
# replay28: Jakarta Pergub 2/2014 arts 14(2)/15 (fo0530z13-DKI-2014-2). Exact one-number cure sets,
# two readings (disjoint delegations; any overlaps), and the secretary case split (arts 7(1)(d), 18(2)(e), 20(3)).
import sys, json, hashlib, z3 as z
seed = int(sys.argv[1]); z.set_param('smt.random_seed', seed); z.set_param('sat.random_seed', seed)
T = 28; q = [7, 4, 4, 3, 2, 2, 2, 3]  # art 14(2); art 15 a-h (digits and words agree, OCR pg 6)
def solve(A):
    s = z.Solver(); s.add(A); r = s.check(); return str(r)
def model(total, items, overlap, extra=None):
    M = range(1, 256) if overlap else [1 << j for j in range(8)]
    x = {m: z.Int('m%d' % m) for m in M}
    A = [v >= 0 for v in x.values()]
    A += [z.Sum([x[m] for m in M if m >> j & 1]) == items[j] for j in range(8)]
    tot = z.Sum(list(x.values()))
    if extra is not None: tot = tot + extra
    A.append(tot == total); return A
out = {}
for name, ov in (('disjoint', False), ('overlap', True)):
    out[name + ':both'] = solve(model(T, q, ov))
    cures = {'total': [v for v in range(0, 41) if solve(model(v, q, ov)) == 'sat']}
    for j in range(8):
        cures['abcdefgh'[j]] = [v for v in range(0, 41) if v != q[j] and solve(model(T, q[:j] + [v] + q[j+1:], ov)) == 'sat']
    out[name + ':cures'] = cures
# secretary case split: sec_in = secretary is an Anggota (18(2)(e)); then his seat is inside a-h (art 15 exhaustive);
# else (20(3) lists him apart) he is not a perwakilan anggota, so adds 0 to the art 14(2) count. extra seat e in {0,1}.
sec_in = z.Bool('sec_in'); e = z.Int('extra')
split = [z.If(sec_in, e == 0, e == 0)]
for name, ov in (('disjoint', False), ('overlap', True)):
    out[name + ':secretary_split'] = solve(model(T, q, ov, e) + split + [z.Or(e == 0, e == 1)])
    out[name + ':rescue_nonexhaustive_15'] = solve(model(T, q, ov, e) + [e == 1])  # one seat outside a-h
    out[name + ':rescue_needs_exactly'] = [k for k in range(0, 5) if solve(model(T, q, ov, e) + [e == k]) == 'sat']
txt = json.dumps(out, sort_keys=True)
print(seed, hashlib.sha256(txt.encode()).hexdigest()[:16]); print(txt)
