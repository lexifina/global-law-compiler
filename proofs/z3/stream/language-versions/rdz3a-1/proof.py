# proof-id: pf-ff569c1c8b7e
"""RDZ3-A proof: Kenya Mining Act 2016 s11(1)(c), s11(2), s30(5). Run: python3 proof.py SEED [nomemo]
beside prereg/1.md, prereg/2.md, prereg/3.md and wll_z3.py (streams/lib/z3). Each premise is quoted from the
pre-registered held text and asserted present before it is encoded. Every check is over the WHOLE typed
domain (Z3 decides satisfiability for all values), not over sample cases."""
import sys, hashlib, pathlib, z3 as z, wll_z3 as w
seed = int(sys.argv[1]); memo = not (len(sys.argv) > 2 and sys.argv[2] == 'nomemo'); J = 'RDZ3-A'
H = {1: '67ea0f208e19003f06099a8355f76dcf6a85fe8b133fb9dd16ed1a3b89d48e85',
     2: '727855cc7fbcc0ef467cd5203f751490e64030d786a8fcfb505096406d0a9b7d',
     3: '8b3d653a93466511eaefb55e20e563caa353be1352a9788e780d70827c2172b1'}
T = {}
for k, v in H.items():
    b = pathlib.Path(f'prereg/{k}.md').read_bytes(); assert hashlib.sha256(b).hexdigest() == v, k; T[k] = b.decode()
print('seed', seed, z.get_version_string(), 'memo' if memo else 'nomemo')
def need(k, q): assert q in T[k], q
def out(label, got, expected):
    print(label, got); assert got == expected, (label, got, expected)
def sat(label, A, show=(), minimize=(), expected='sat'):
    r, wit = w.check_sat(A, show, seed, minimize, J, label, memo); out(label, (r, wit), (expected, wit)); return wit

# ---------- Lead 1: s11(1) individual eligibility ----------
need(1, '(1) A mineral right may be granted to or be held by a person who—')
need(1, '(a) is of sound mind;'); need(1, '(b) has attained the age of eighteen years;')
need(1, '(c) is an undischarged bankrupt;')
need(1, '(d) has the required technical capacity, expertise, experience and financial resources, however this shall not be a requirement for artisanal and small scale mining operations wholly owned by Kenyans; and')
need(1, '(e) is not otherwise disqualified under any written law.')
need(1, '(e) is adjudged bankrupt or in the case of a company it is declare insolvent.')
sound, ub, adj, cap, art, disq = z.Bools('sound_mind undischarged_bankrupt adjudged_bankrupt capacity artisanal_ke disqualified_other')
age = z.Real('age')
# Modelling: an undischarged bankrupt has been adjudged bankrupt; ages are non-negative reals.
D1 = [age >= 0, z.Implies(ub, adj)]
base = [sound, age >= 18, z.Or(cap, art), z.Not(disq)]           # (a),(b),(d) with its artisanal proviso,(e)
printed = z.And(*base, ub)                                         # (c) as printed, joined by "; and"
purpose = z.And(*base, z.Not(ub))                                  # (c) as the rest of the Act treats bankruptcy
S1 = [sound, age, ub, adj, cap, art, disq]
r = w.compare_readings_memo(printed, purpose, D1, S1, [age], seed, J, 'ke-min-11-1', memo)
out('L1 equivalent', r['equivalent'], False)
out('L1 printed-only (bankrupt applicant)', r['strict_only'][0], 'sat')
out('L1 purpose-only (solvent applicant) = the question', r['loose_only'], ('sat', r['loose_only'][1]))
sat('L1 eligible under both readings', D1 + [printed, purpose], expected='unsat')
sat('L1 printed-eligible individual NOT meeting s147(1)(e) adjudged bankrupt', D1 + [printed, z.Not(adj)], expected='unsat')
ub_later = z.Bool('undischarged_after_discharge')
sat('L1 printed: still may hold after discharge', D1 + [printed, z.And(*base, ub_later), z.Not(ub_later)], expected='unsat')
# Mutations: delete (c) -> solvent applicants agree with purpose; negate (c) -> equivalent to purpose.
deleted = z.And(*base)
sat('M1 delete (c): solvent applicant still diverges', D1 + [z.Not(ub), z.Xor(deleted, purpose)], expected='unsat')
out('M1 insert not into (c): equivalent', w.compare_readings_memo(z.And(*base, z.Not(ub)), purpose, D1, S1, (), seed, J, 'ke-min-11-1-mut', memo)['equivalent'], True)

# ---------- Lead 2: s11(2) company eligibility ----------
need(2, '(2) A mineral right may be granted to or be held by a company which—')
need(2, '(a) is registered and established in Kenya;')
need(2, '(b) has not commenced voluntary winding up pursuant to the Companies Act (Cap. 486);')
need(2, '(c) is not subject to winding up by a court pursuant to the Companies Act (Cap. 486); or')
need(2, '(d) is not in liquidation.')
need(2, '(3) Subject to subsection (2), the directors of the company shall be required to demonstrate')
reg, vol, court, liq = z.Bools('registered_established_kenya voluntary_winding_up_commenced court_winding_up in_liquidation')
items = [reg, z.Not(vol), z.Not(court), z.Not(liq)]
L2 = z.Or(*items)      # as printed: "...; or (d)"
S2 = z.And(*items)     # cumulative, as s11(1)
S2s = [reg, vol, court, liq]
for tag, D2 in (('free', []), ('winding-up=>liquidation', [z.Implies(z.Or(vol, court), liq)])):
    r = w.compare_readings_memo(S2, L2, D2, S2s, (), seed, J, 'ke-min-11-2-' + tag, memo)
    out(f'L2[{tag}] equivalent', r['equivalent'], False)
    out(f'L2[{tag}] strict-only', r['strict_only'][0], 'unsat')
    sat(f'L2[{tag}] W1 Kenyan company in court winding up, in liquidation: printed admits, strict refuses', D2 + [L2, z.Not(S2), reg, court, liq], S2s)
    sat(f'L2[{tag}] W2 solvent foreign company: printed admits, strict refuses', D2 + [L2, z.Not(S2), z.Not(reg), z.Not(vol), z.Not(court), z.Not(liq)], S2s)
sat('L2 printed refuses exactly: foreign AND voluntary AND court winding up AND liquidation (negation of iff)',
    [z.Not(z.Not(L2) == z.And(z.Not(reg), vol, court, liq))], expected='unsat')
out('M2 "or"->"and": equivalent', w.compare_readings_memo(S2, z.And(*items), [], S2s, (), seed, J, 'ke-min-11-2-mut', memo)['equivalent'], True)

# ---------- Lead 3: s30(5) Board disqualification ----------
need(3, '(5) A person shall not be qualified for appointment as a Chairperson or member of the Mineral Rights Board, if that person—')
need(3, '(a) is an undischarged bankrupt;')
need(3, '(b) suffers from physical or mental infirmity which renders him or her incapable of discharging the function of the Mineral Rights Board; and')
need(3, '(c) has been convicted of an offence whose term of imprisonment exceeds six months.')
need(3, '(4) A person shall be qualified for appointment as a chairperson or member of the Mineral Rights Board if that person—')
need(3, '(d) is adjudged bankrupt;')
b3, inf, conv, cit, deg, ch6 = z.Bools('undischarged_bankrupt infirm convicted citizen degree chapter_six')
months, exp = z.Reals('imprisonment_months experience_years')
D3 = [months >= 0, z.Implies(z.Not(conv), months == 0), exp >= 0]
q4 = z.And(cit, deg, exp >= 5, ch6)                                # s30(4) for an ordinary member
g = [b3, inf, z.And(conv, months > 6)]
A_printed = z.And(q4, z.Not(z.And(*g)))                            # "; and" as printed: all grounds needed
A_any = z.And(q4, z.Not(z.Or(*g)))                                 # each ground disqualifies (s25(5), s147(1))
S3 = [b3, inf, conv, months, cit, deg, exp, ch6]
cnt = z.If(b3, 1, 0) + z.If(inf, 1, 0) + z.If(conv, 1, 0)
r = w.compare_readings_memo(A_any, A_printed, D3, S3, [cnt, months], seed, J, 'ke-min-30-5', memo)
out('L3 equivalent', r['equivalent'], False)
out('L3 any-ground-only appointable', r['strict_only'][0], 'unsat')
out('L3 printed-only appointable (minimal grounds) = the question', r['loose_only'], ('sat', r['loose_only'][1]))
for i, nm in enumerate(('bankrupt', 'infirm', 'convicted>6m')):
    others = [z.Not(x) for j, x in enumerate([b3, inf, conv]) if j != i]
    sat(f'L3 only ground {nm}: appointable as printed', D3 + [q4, g[i]] + others + [A_printed], S3)
out('M3 "and"->"or": equivalent', w.compare_readings_memo(A_any, z.And(q4, z.Not(z.Or(*g))), D3, S3, (), seed, J, 'ke-min-30-5-mut', memo)['equivalent'], True)
print('ALL ASSERTIONS HELD')
