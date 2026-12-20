# proof-id: pf-93074f47a8a1
"""RDZ3-A proof 5 (narrowed rdz3a-3): Kenya Mining Act 2016 s30(5) local exclusion test only.
Run: python3 proof5.py SEED [nomemo] beside prereg/5.md and wll_z3.py. No claim about s30(4), Chapter Six or other law."""
import sys, hashlib, pathlib, z3 as z, wll_z3 as w
seed = int(sys.argv[1]); memo = not (len(sys.argv) > 2 and sys.argv[2] == 'nomemo'); J = 'RDZ3-A'
b = pathlib.Path('prereg/5.md').read_bytes(); T = b.decode(); print('seed', seed, z.get_version_string(), hashlib.sha256(b).hexdigest())
def need(q): assert q in T, q
def out(label, got, expected): print(label, got); assert got == expected, (label, got, expected)
need('(5) A person shall not be qualified for appointment as a Chairperson or member of the Mineral Rights Board, if that person—')
need('(a) is an undischarged bankrupt;')
need('(b) suffers from physical or mental infirmity which renders him or her incapable of discharging the function of the Mineral Rights Board; and')
need('(c) has been convicted of an offence whose term of imprisonment exceeds six months.')
b3, inf, conv = z.Bools('undischarged_bankrupt infirm convicted'); months = z.Real('imprisonment_months')
D = [months >= 0, z.Implies(z.Not(conv), months == 0)]
g = [b3, inf, z.And(conv, months > 6)]
excl_printed = z.And(*g)      # '; and': s30(5) excludes only on all three
excl_each = z.Or(*g)          # each paragraph a ground (as s25(5), s147(1))
S = [b3, inf, conv, months]; cnt = z.If(b3, 1, 0) + z.If(inf, 1, 0) + z.If(conv, 1, 0)
r = w.compare_readings_memo(excl_printed, excl_each, D, S, [cnt, months], seed, J, 'ke-min-30-5-local', memo)
out('equivalent', r['equivalent'], False)
out('printed excludes someone each-ground does not', r['strict_only'][0], 'unsat')
out('each-ground excludes, printed does not (minimal)', r['loose_only'], ('sat', r['loose_only'][1]))
for i, nm in enumerate(('bankrupt', 'infirm', 'convicted>6m')):
    others = [z.Not(x) for j, x in enumerate([b3, inf, conv]) if j != i]
    res, wit = w.check_sat(D + [g[i]] + others + [excl_printed], S, seed, (), J, 'ke30-5-only-' + nm, memo)
    out(f'printed s30(5) excludes a person whose only ground is {nm}', (res, wit), ('unsat', None))
res, wit = w.check_sat(D + [z.Not(z.And(b3, inf, conv)), excl_printed], S, seed, (), J, 'ke30-5-needs-all', memo)
out('printed s30(5) excludes anyone lacking any one ground', (res, wit), ('unsat', None))
out('M "and"->"or" equivalent to each-ground', w.compare_readings_memo(z.Or(*g), excl_each, D, S, (), seed, J, 'ke-min-30-5-local-mut', memo)['equivalent'], True)
print('ALL ASSERTIONS HELD')
