# proof-id: pf-ab0fcd662d65
"""RDLN-K proof rdz3d-4r: Malta S.L. 9.22 reg 13(2), narrowed resubmission of rdz3d-4 (prereg/4r.md).

The held node is re-hashed; items, joiner and each item's own 'not' are PARSED FROM THE QUOTED TEXT
(wll_z3.parse_lettered_list / item_predicate / list_rule). Every check ranges over the whole domain: all values of
every status and BOTH grammatical scopes of 'not' in (b). No claim about intent, the repair, or who may be appointed."""
import sys, re, json, base64, hashlib, pathlib, z3 as z, wll_z3 as w
seed = int(sys.argv[1]); memo = not (len(sys.argv) > 2 and sys.argv[2] == 'nomemo'); J = 'RDLN-K'
h = lambda b: hashlib.sha256(b).hexdigest()
print('prereg 4r', h(pathlib.Path('prereg/4r.md').read_bytes()), 'z3', z.get_version_string(), 'seed', seed, 'memo', memo)
a = pathlib.Path('held.txt').read_text().splitlines(); H = {}
for j in range(0, len(a), 2):
    x = json.loads(a[j]); n = x['node']; l = base64.b64decode(a[j + 1]).splitlines(True)
    tb = b''.join(l[n['line_start'] - 1:n['line_end']]).rstrip(b'\n'); assert h(tb) == n['text_sha256']; H[n['provision_key']] = tb.decode()
t, t74 = H['p:01kczs9b9'], H['p:01kdchma0']
assert h(t.encode()) == 'd0bf1c90324ae9baae75a2107969e0a10b2a45ba1928b343e35315275fdfbd82'
assert t74.count('if there is any conflict between the Maltese and the English texts of any law, the Maltese text shall prevail') == 1
def out(label, got, expected): print(label, got); assert got == expected, (label, got, expected)
HEAD = 'who has the effective control of the services to be provided by the person who is to be appointed as the authorised server:'
hom_gbh, prop_aggr, trust_other, bank, prec, unsuit, disch, pubof, e_recent, b_scope, pa_recent = z.Bools(
    'convicted_wilful_homicide_or_gbh convicted_property_crime_aggravated_over_2400_or_violence convicted_public_trust_or_other_serious '
    'declared_bankrupt financial_position_precarious finances_otherwise_unsuitable discharged_police_forces_prison_for_offence_or_misbehaviour '
    'public_officer_not_prescribed convicted_crime_against_person_or_property_and_application_within_5y_of_commission '
    'b_not_governs_only_first_clause convicted_property_crime_aggravated_by_violence_and_application_within_5y_of_commission')
SHOW = [hom_gbh, prop_aggr, trust_other, bank, prec, unsuit, disch, pubof, e_recent, b_scope, pa_recent]
# (b) has two grammatical scopes of its 'not'; b_scope is left free, so every UNSAT below holds under both.
B_pos = z.If(b_scope, z.And(bank, z.Not(prec), z.Not(unsuit)), z.Or(bank, prec, unsuit))
V = [(r'been convicted in Malta or elsewhere of any crime of wilful homicide', z.Or(hom_gbh, prop_aggr, trust_other)),
     (r'been declared bankrupt or his financial position is precarious', B_pos),
     (r'been discharged from the Police or armed forces or the prison services', disch),
     (r'a public officer other than one who belongs to a grade', pubof),
     (r'been convicted in Malta or elsewhere of a crime against the person or against property and the application is made within five years', e_recent)]
# Only links taken from the items' own words: a crime against property aggravated by violence is within (a) ('any crime against
# property aggravated ... by violence') and, committed within five years before the application, satisfies (e)'s words.
D = [z.Implies(pa_recent, prop_aggr), z.Implies(pa_recent, e_recent)]
def parse(text):
    items, jp = w.parse_lettered_list(text, HEAD); return [l for l, _ in items], jp, [w.item_predicate(x, V) for _, x in items]
letters, jp, preds = parse(t)
out('items', letters, ['a', 'b', 'c', 'd', 'e']); out('joiner as printed', jp, 'or')
out('polarity as printed', ['-' if z.is_not(p) else '+' for p in preds], ['-', '-', '-', '-', '+'])
P_or, P_and = w.list_rule(preds, 'or'), w.list_rule(preds, 'and')
def chk(tag, fs): return w.check_sat(D + fs, SHOW, seed, (), J, 'rdz3d4r|' + tag, memo)
# (1) printed joiner 'or'
out('T1 or: violent property crime within 5y, list NOT met', chk('T1', [pa_recent, z.Not(P_or)]), ('unsat', None))
out('T1a: such a person meets (a)', chk('T1a', [pa_recent, preds[0]]), ('unsat', None))
for sc in (True, False):   # (e) carries him: without (e) a person of that description can fail (a)-(d), under each scope of (b)
    r, wt = chk('T1b|' + str(sc), [pa_recent, b_scope == sc, z.Not(w.list_rule(preds[:4], 'or'))]); out('T1b (b) scope first-clause-only=%s: fails (a)-(d)' % sc, r, 'sat'); print('   witness', wt)
# (2) cumulative joiner 'and'
out('T2 and: list met without a recent conviction (e)', chk('T2', [P_and, z.Not(e_recent)]), ('unsat', None))
never = [z.Not(v) for v in (hom_gbh, prop_aggr, trust_other, e_recent, pa_recent)]
out('T2a and: never-convicted person meets list', chk('T2a', [P_and] + never), ('unsat', None))
r, wt = chk('T2b', [P_and]); out('T2b and: list satisfiable at all', r, 'sat'); print('   witness (only via a recent conviction outside (a)):', wt)
out('T2c or: never-convicted person fails list', chk('T2c', [z.Not(P_or)] + never), ('unsat', None))
# mutations from the text
_, _, pm = parse(t.replace('(e) has been convicted in Malta', '(e) has not been convicted in Malta'))
out('M1 "not" in (e): T1 counterexample', chk('M1|T1', [pa_recent, z.Not(w.list_rule(pm, 'or'))])[0], 'sat')
out('M1 "not" in (e): T2 counterexample', chk('M1|T2', [w.list_rule(pm, 'and'), z.Not(e_recent)])[0], 'sat')
out('M2 (e) deleted: T1 counterexample', chk('M2|T1', [pa_recent, z.Not(w.list_rule(preds[:4], 'or'))])[0], 'sat')
out('M3 link (e) cut (pa_recent no longer satisfies (e)): T1 counterexample', w.check_sat(D[:1] + [pa_recent, z.Not(P_or)], SHOW, seed, (), J, 'rdz3d4r|M3', memo)[0], 'sat')
print('ALL ASSERTIONS HELD')
