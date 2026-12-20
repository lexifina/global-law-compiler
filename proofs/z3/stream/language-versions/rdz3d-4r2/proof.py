# proof-id: pf-f8e147f66064
"""RDLN-L proof rdz3d-4r2: Malta S.L. 9.22 reg 13(2); supersedes rdz3d-4r (RDLN-K), prereg/4r2.md.
Corrects the pfix-190645 findings on rdz3d-4r: (d) carries every class it names (public officer outside a prescribed grade,
member of the Police, of the armed forces, of the prison services) with both scopes of its 'not'; every person in a check
is one who HAS BEEN CONVICTED (the words of (a) and (e)), never one who merely committed a crime.

The held node is re-hashed; items, joiner and each item's own 'not' are PARSED FROM THE QUOTED TEXT
(wll_z3.parse_lettered_list / item_predicate / list_rule). Every check ranges over the whole domain: all values of every
status and BOTH grammatical scopes of 'not' in (b) and in (d). No claim about intent, the repair, or who may be appointed."""
import sys, json, base64, hashlib, pathlib, itertools, z3 as z, wll_z3 as w
seed = int(sys.argv[1]); memo = not (len(sys.argv) > 2 and sys.argv[2] == 'nomemo'); J = 'RDLN-L'
h = lambda b: hashlib.sha256(b).hexdigest()
print('prereg 4r2', h(pathlib.Path('prereg/4r2.md').read_bytes()), 'z3', z.get_version_string(), 'seed', seed, 'memo', memo)
a = pathlib.Path('held.txt').read_text().splitlines(); H = {}
for j in range(0, len(a), 2):
    x = json.loads(a[j]); n = x['node']; l = base64.b64decode(a[j + 1]).splitlines(True)
    tb = b''.join(l[n['line_start'] - 1:n['line_end']]).rstrip(b'\n'); assert h(tb) == n['text_sha256']; H[n['provision_key']] = tb.decode()
t, t74 = H['p:01kczs9b9'], H['p:01kdchma0']
assert h(t.encode()) == 'd0bf1c90324ae9baae75a2107969e0a10b2a45ba1928b343e35315275fdfbd82'
assert t74.count('if there is any conflict between the Maltese and the English texts of any law, the Maltese text shall prevail') == 1
# the domain of (d) and the conviction wording of (a) and (e), verbatim from the held node
D_WORDS = ('is not a public officer other than one who belongs to a grade or category as may be prescribed by the Minister, '
           'or a member of the Police, or armed forces, or the prison services')
E_WORDS = ('has been convicted in Malta or elsewhere of a crime against the person or against property and the application '
           'is made within five years from the commission of the crime')
A_WORDS = 'has not been convicted in Malta or elsewhere of any crime of wilful homicide'
for s in (D_WORDS, E_WORDS, A_WORDS, 'any crime against property aggravated by an amount exceeding', 'or by violence'):
    assert t.count(s) == 1, s
def out(label, got, expected): print(label, got); assert got == expected, (label, got, expected)
HEAD = 'who has the effective control of the services to be provided by the person who is to be appointed as the authorised server:'
(hom_gbh, prop_aggr, trust_other, bank, prec, unsuit, disch, pubof, police, armed, prison, e_recent, b_scope, d_scope,
 pa_recent) = z.Bools(
    'convicted_wilful_homicide_or_gbh convicted_property_crime_aggravated_over_2400_or_violence convicted_public_trust_or_other_serious '
    'declared_bankrupt financial_position_precarious finances_otherwise_unsuitable discharged_police_forces_prison_for_offence_or_misbehaviour '
    'public_officer_outside_prescribed_grade member_of_police member_of_armed_forces member_of_prison_services '
    'convicted_crime_against_person_or_property_and_application_within_5y_of_its_commission '
    'b_not_governs_only_first_clause d_not_governs_only_public_officer_words '
    'convicted_property_crime_aggravated_by_violence_and_application_within_5y_of_its_commission')
SHOW = [hom_gbh, prop_aggr, trust_other, bank, prec, unsuit, disch, pubof, police, armed, prison, e_recent, b_scope, d_scope, pa_recent]
# (b) and (d) each have two grammatical scopes of 'not'; both scopes are free, so every UNSAT below holds under all four combinations.
B_pos = z.If(b_scope, z.And(bank, z.Not(prec), z.Not(unsuit)), z.Or(bank, prec, unsuit))
member = z.Or(police, armed, prison)
D_pos = z.If(d_scope, z.And(pubof, z.Not(member)), z.Or(pubof, member))
V = [(r'been convicted in Malta or elsewhere of any crime of wilful homicide', z.Or(hom_gbh, prop_aggr, trust_other)),
     (r'been declared bankrupt or his financial position is precarious', B_pos),
     (r'been discharged from the Police or armed forces or the prison services', disch),
     (r'a public officer other than one who belongs to a grade', D_pos),
     (r'been convicted in Malta or elsewhere of a crime against the person or against property and the application is made within five years', e_recent)]
# Only links taken from the items' own words: a CONVICTION for a crime against property aggravated by violence is within (a)
# ('has not been convicted ... of ... any crime against property aggravated ... by violence'); with the application made
# within five years from the commission of that crime it satisfies (e)'s words.
D = [z.Implies(pa_recent, prop_aggr), z.Implies(pa_recent, e_recent)]
def parse(text):
    items, jp = w.parse_lettered_list(text, HEAD); return [l for l, _ in items], jp, [w.item_predicate(x, V) for _, x in items]
letters, jp, preds = parse(t)
out('items', letters, ['a', 'b', 'c', 'd', 'e']); out('joiner as printed', jp, 'or')
out('polarity as printed', ['-' if z.is_not(p) else '+' for p in preds], ['-', '-', '-', '-', '+'])
P_or, P_and = w.list_rule(preds, 'or'), w.list_rule(preds, 'and')
def chk(tag, fs): return w.check_sat(D + fs, SHOW, seed, (), J, 'rdz3d4r2|' + tag, memo)
# (1) printed joiner 'or'
out('T1 or: convicted of violent property crime, applies within 5y of its commission, list NOT met', chk('T1', [pa_recent, z.Not(P_or)]), ('unsat', None))
out('T1a: such a convicted person meets (a)', chk('T1a', [pa_recent, preds[0]]), ('unsat', None))
for bs, ds in itertools.product((True, False), repeat=2):   # (e) carries him: without (e) he can fail (a)-(d) under every scope pair
    r, wt = chk('T1b|%s|%s' % (bs, ds), [pa_recent, b_scope == bs, d_scope == ds, z.Not(w.list_rule(preds[:4], 'or'))])
    out('T1b scopes (b) first-clause-only=%s (d) officer-words-only=%s: fails (a)-(d)' % (bs, ds), r, 'sat'); print('   witness', wt)
# (2) cumulative joiner 'and'
out('T2 and: list met without a conviction applied for within 5y of commission (e)', chk('T2', [P_and, z.Not(e_recent)]), ('unsat', None))
never = [z.Not(v) for v in (hom_gbh, prop_aggr, trust_other, e_recent, pa_recent)]
out('T2a and: never-convicted person meets list', chk('T2a', [P_and] + never), ('unsat', None))
r, wt = chk('T2b', [P_and]); out('T2b and: list satisfiable at all', r, 'sat'); print('   witness (only via a conviction under (e) outside (a)):', wt)
out('T2c or: never-convicted person fails list', chk('T2c', [z.Not(P_or)] + never), ('unsat', None))
# mutations from the text
_, _, pm = parse(t.replace('(e) has been convicted in Malta', '(e) has not been convicted in Malta'))
out('M1 "not" in (e): T1 counterexample', chk('M1|T1', [pa_recent, z.Not(w.list_rule(pm, 'or'))])[0], 'sat')
out('M1 "not" in (e): T2 counterexample', chk('M1|T2', [w.list_rule(pm, 'and'), z.Not(e_recent)])[0], 'sat')
out('M2 (e) deleted: T1 counterexample', chk('M2|T1', [pa_recent, z.Not(w.list_rule(preds[:4], 'or'))])[0], 'sat')
out('M3 link (e) cut (pa_recent no longer satisfies (e)): T1 counterexample', w.check_sat(D[:1] + [pa_recent, z.Not(P_or)], SHOW, seed, (), J, 'rdz3d4r2|M3', memo)[0], 'sat')
print('ALL ASSERTIONS HELD')
