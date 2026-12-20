# proof-id: pf-9719c1e8561e
"""RDZ3-D proof 3, PK Allied Health Professionals Council Act 2022 s23(1) with ss21(1), 22(1) (lead rdz3d-3, prereg/3.md).
Run: python3 proof.py SEED [nomemo] beside prereg/ and wll_z3.py. s23 is BUILT FROM THE QUOTED TEXT: grounds from its lettered list
(wll_z3.list_grounds, joiner and item polarity parsed), effect from its own lead-in words (printed) or its own heading (meant);
"disqualified under this Act" = what the Act's disqualifying lists disqualify (s23 is the only one, see prereg)."""
import sys, re, hashlib, pathlib, z3 as z, wll_z3 as w
seed = int(sys.argv[1]); memo = not (len(sys.argv) > 2 and sys.argv[2] == 'nomemo'); J = 'RDZ3-D'
b = pathlib.Path('prereg/3.md').read_bytes(); T = b.decode(); print('prereg 3', hashlib.sha256(b).hexdigest())
def node(key):
    return re.search(r'\n' + re.escape(key) + r' [^\n]*\n[^\n]*\n(?:  quote[^\n]*\n)*```\n(.*?)\n```\n', T, re.S).group(1)
def out(label, got, expected): print(label, got); assert got == expected, (label, got, expected)
def need(t, q): assert t.count(q) == 1, q
t23, t21, t22 = node('p:01q7hc39c'), node('p:01q7hc1ad'), node('p:01q7hc2c7')
HEAD = 'A person shall be qualified for registration in the register, if he:'
HEADING = re.match(r'23\. (.*?)\.—', t23).group(1)                # the section's own heading
need(t21, 'and who is not disqualified for registration under this Act'); need(t21, 'the Council shall register such person')
need(t22, 'become disqualified for such registration, remove the name of such person from the register')
conv, guilty, recog, exam, foreign = z.Bools('convicted_offence_defect_of_character found_guilty_derogatory_conduct recognized_qualification passed_licensing_exam recognized_foreign_licence')
SHOW = [conv, guilty, recog, exam, foreign]
V = [(r'been convicted of any offense under this Act or any other offense', conv), (r'been found guilty of such conduct', guilty)]
G, eff, items, jp = w.list_grounds(t23, HEAD, V)
print('heading', repr(HEADING), 'items', [l for l, _ in items], 'joiner', jp, 'effect as printed', eff, 'effect of heading', w.head_effect(HEADING))
out('s23 joiner', jp, 'or'); out('s23 lead-in effect', eff, 'qualifies'); out('s23 heading effect', w.head_effect(HEADING), 'disqualifies')
disq_p = w.disqualified_by(G, eff)                       # disqualified for registration under the Act, as printed
disq_m = w.disqualified_by(G, w.head_effect(HEADING))    # ... as the heading and ss21, 22 mean
reg = lambda d: z.And(recog, z.Or(exam, foreign), z.Not(d))   # s21(1): may apply and the Council shall register
D = []
out('as printed, anyone disqualified for registration under the Act', w.check_sat(D + [disq_p], SHOW, seed, (), J, 'pk23|disq-printed', memo), ('unsat', None))
out('as printed, s21 "not disqualified" refuses anyone holding the qualifications', w.check_sat(D + [recog, z.Or(exam, foreign), z.Not(reg(disq_p))], SHOW, seed, (), J, 'pk23|s21-refuses', memo), ('unsat', None))
out('as printed, s22(1) removal ground holds for anyone', w.check_sat(D + [disq_p], SHOW, seed, (), J, 'pk23|s22', memo)[0], 'unsat')
out('as meant, s22(1) removal ground can hold', w.check_sat(D + [disq_m], SHOW, seed, (), J, 'pk23|s22-meant', memo)[0], 'sat')
r = w.compare_readings_memo(reg(disq_m), reg(disq_p), D, SHOW, [z.If(conv, 1, 0) + z.If(guilty, 1, 0) + z.If(foreign, 1, 0)], seed, J, 'pk21', memo)
out('s21 readings equivalent', r['equivalent'], False)
out('registered as meant but not as printed', r['strict_only'][0], 'unsat')
res, wit = r['loose_only']; out('registered as printed but not as meant', res, 'sat'); print('minimal witness', wit)
weight = [z.If(conv, 1, 0) + z.If(guilty, 1, 0) + z.If(foreign, 1, 0)]
M = {str(v): v for v in SHOW}; pt = [z.simplify(z.substitute(weight[0], *[(M[k], z.BoolVal(v == 'True')) for k, v in wit.items()]))]
less, equal = w.lex_point_checks(weight, pt); f = z.And(reg(disq_p), z.Not(reg(disq_m)))
out('no witness with fewer grounds', w.check_sat(D + [f, less], SHOW, seed, (), J, 'pk21|less', memo)[0], 'unsat')
out('exact witness', w.check_sat(D + [f, equal], SHOW, seed, (), J, 'pk21|equal', memo)[0], 'sat')
for l, g in (('a', conv), ('b', guilty)):   # each ground alone flips the outcome
    out(f'ground ({l}) alone: printed registers, meant refuses', w.check_sat(D + [f, g] + [z.Not(x) for x in (conv, guilty) if x is not g], SHOW, seed, (), J, 'pk21|alone|' + l, memo)[0], 'sat')
# mutation from the text: 'not' inserted into the lead-in -> printed equals meant
Gm, effm, _, _ = w.list_grounds(t23.replace('shall be qualified for registration', 'shall not be qualified for registration'), HEAD.replace('shall be', 'shall not be'), V)
out('M1 "shall not be qualified": s21 printed == meant', w.compare_readings_memo(reg(w.disqualified_by(Gm, effm)), reg(disq_m), D, SHOW, (), seed, J, 'pk21-mut', memo)['equivalent'], True)
print('ALL ASSERTIONS HELD')
