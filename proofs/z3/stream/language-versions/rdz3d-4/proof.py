# proof-id: pf-704afb06b624
"""RDZ3-D proof 4, MT S.L. 9.22 reg 13(2) (lead rdz3d-4, prereg/4.md). Run: python3 proof.py SEED [nomemo] beside prereg/ and wll_z3.py.
The printed list is BUILT FROM THE QUOTED TEXT (wll_z3.parse_lettered_list/item_predicate: items, joiner and each item's own 'not');
the claim is tested under both joining words; facts range over the whole domain."""
import sys, re, hashlib, pathlib, z3 as z, wll_z3 as w
seed = int(sys.argv[1]); memo = not (len(sys.argv) > 2 and sys.argv[2] == 'nomemo'); J = 'RDZ3-D'
b = pathlib.Path('prereg/4.md').read_bytes(); T = b.decode(); print('prereg 4', hashlib.sha256(b).hexdigest())
t = re.search(r'\np:01kczs9b9 [^\n]*\n[^\n]*\n(?:  quote[^\n]*\n)*```\n(.*?)\n```\n', T, re.S).group(1)
def out(label, got, expected): print(label, got); assert got == expected, (label, got, expected)
HEAD = 'who has the effective control of the services to be provided by the person who is to be appointed as the authorised server:'
a_hom, a_prop, a_other, bank, prec, disch, pubof, conv_pp, within5 = z.Bools(
    'convicted_homicide_or_gbh aggravated_property_crime_over_2400 convicted_other_serious_or_public_trust declared_bankrupt precarious_finances '
    'discharged_police_forces_prison_for_misconduct public_officer_not_prescribed convicted_crime_against_person_or_property application_within_5y_of_crime')
SHOW = [a_hom, a_prop, a_other, bank, prec, disch, pubof, conv_pp, within5]
D = [z.Implies(a_prop, conv_pp), z.Implies(a_hom, conv_pp)]          # homicide/GBH and property crimes are crimes against the person or property
V = [(r'been convicted in Malta or elsewhere of any crime of wilful homicide', z.Or(a_hom, a_prop, a_other)),
     (r'been declared bankrupt or his financial position is precarious', z.Or(bank, prec)),   # (b) read as 'neither' (favourable to the drafters)
     (r'been discharged from the Police or armed forces or the prison services', disch),
     (r'a public officer other than one who belongs to a grade', pubof),
     (r'been convicted in Malta or elsewhere of a crime against the person or against property and the application is made within five years', z.And(conv_pp, within5))]
items, jp = w.parse_lettered_list(t, HEAD); preds = [w.item_predicate(x, V) for _, x in items]
print('items', [l for l, _ in items], 'joiner', jp, 'polarity', ['-' if z.is_not(p) else '+' for p in preds])
out('joiner as printed', jp, 'or')
E = preds[4]; meant = z.And(*preds[:4], z.Not(E))
P_or, P_and = w.list_rule(preds, 'or'), w.list_rule(preds, 'and')
weight = [z.If(x, 1, 0) for x in SHOW]; cnt = sum(weight)
# (1) cumulative reading
r1 = w.compare_readings_memo(P_and, meant, D, SHOW, [cnt], seed, J, 'mt922-and', memo)
out('AND: equivalent to meant', r1['equivalent'], False)
out('AND: someone passes both AND-printed and meant', w.check_sat(D + [P_and, meant], SHOW, seed, (), J, 'mt922-and|both', memo), ('unsat', None))
out('AND: someone passes without a recent conviction for a crime against person/property', w.check_sat(D + [P_and, z.Not(z.And(conv_pp, within5))], SHOW, seed, (), J, 'mt922-and|forced', memo), ('unsat', None))
out('AND: printed admits nobody at all', r1['empty_strict'], False)
# (2) printed 'or' reading
r2 = w.compare_readings_memo(meant, P_or, D, SHOW, [cnt], seed, J, 'mt922-or', memo)
out('OR: equivalent to meant', r2['equivalent'], False)
out('OR: meant passes someone OR refuses', r2['strict_only'][0], 'unsat')
fails_all = [a_hom, bank, disch, pubof]
out('OR: passes someone failing every one of (a)-(d)', w.check_sat(D + [P_or] + fails_all, SHOW, seed, (), J, 'mt922-or|failsall', memo)[0], 'sat')
out('OR: ... only through a recent conviction (without it UNSAT)', w.check_sat(D + [P_or, z.Not(z.And(conv_pp, within5))] + fails_all, SHOW, seed, (), J, 'mt922-or|failsall-noE', memo), ('unsat', None))
# minimal witnesses, certified (nothing lexicographically smaller UNSAT, exact point SAT)
def certify(f, wit, tag):
    M = {str(v): v for v in SHOW}; pt = [z.BoolVal(wit[str(v)] == 'True') for v in SHOW]
    pt = [z.If(p, 1, 0) for p in pt]; less, equal = w.lex_point_checks([cnt], [z.simplify(sum(pt))])
    out(tag + ' no smaller witness', w.check_sat(D + [f, less], SHOW, seed, (), J, tag + '|less', memo)[0], 'unsat')
    out(tag + ' exact witness', w.check_sat(D + [f, equal], SHOW, seed, (), J, tag + '|equal', memo)[0], 'sat')
res, wm = w.check_sat(D + [meant, z.Not(P_and)], SHOW, seed, [cnt], J, 'mt922-and|meant-min', memo); out('AND: meant-not-printed', res, 'sat'); certify(z.And(meant, z.Not(P_and)), wm, 'mt922-and|meant-min'); print('AND witness (clean person: passes as meant, not as printed):', wm)
res, wo = w.check_sat(D + [P_or, z.Not(meant), z.Not(z.Or(*[p for p in preds[:4]]))], SHOW, seed, [cnt], J, 'mt922-or|e-only-min', memo); out('OR: passes through (e) alone', res, 'sat')
certify(z.And(P_or, z.Not(meant), z.Not(z.Or(*preds[:4]))), wo, 'mt922-or|e-only-min'); print('OR witness (fails (a)-(d), passes by (e)):', wo)
# mutations from the text
tn = t.replace('(e) has been convicted in Malta', '(e) has not been convicted in Malta')
pn = [w.item_predicate(x, V) for _, x in w.parse_lettered_list(tn, HEAD)[0]]
out('M1 "not" in (e), joiner "and": equals meant', w.compare_readings_memo(w.list_rule(pn, 'and'), meant, D, SHOW, (), seed, J, 'mt922-mut-and', memo)['equivalent'], True)
out('M2 "not" in (e), joiner "or" kept: still differs (joiner)', w.compare_readings_memo(w.list_rule(pn, 'or'), meant, D, SHOW, (), seed, J, 'mt922-mut-or', memo)['equivalent'], False)
print('ALL ASSERTIONS HELD')
