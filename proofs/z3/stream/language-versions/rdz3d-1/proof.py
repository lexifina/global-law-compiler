# proof-id: pf-280b348c51a6
"""RDZ3-D proof, TZ Political Parties Act Cap 258 s6B (lead rdz3d-1, prereg/1.md) and s10A (lead rdz3d-2, prereg/2.md).
Run: python3 proof.py SEED [nomemo] beside prereg/ and wll_z3.py. Both readings are BUILT FROM THE QUOTED LIST
(wll_z3.list_readings: items and joiner parsed from the held text, each item's own 'not' applied); the facts range over the
whole domain; nothing about the answer is asserted except the checks printed below."""
import sys, re, hashlib, pathlib, z3 as z, wll_z3 as w
seed = int(sys.argv[1]); memo = not (len(sys.argv) > 2 and sys.argv[2] == 'nomemo'); J = 'RDZ3-D'
def load(n):
    b = pathlib.Path(f'prereg/{n}.md').read_bytes(); print('prereg', n, hashlib.sha256(b).hexdigest()); return b.decode()
def node(T, key):  # the held node text registered under `key` in the prereg
    m = re.search(r'\n' + re.escape(key) + r' [^\n]*\n[^\n]*\n(?:  quote[^\n]*\n)*```\n(.*?)\n```\n', T, re.S); return m.group(1)
def out(label, got, expected): print(label, got); assert got == expected, (label, got, expected)
def minimal(D, f, weight, show, tag):  # minimal witness of f by Optimize, certified: exact point SAT, nothing lexicographically smaller (UNSAT)
    res, wit = w.check_sat(D + [f], show, seed, weight, J, tag + '|min', memo); assert res == 'sat'
    M = {str(t): t for t in show}; pt = [z.simplify(z.substitute(c, *[(M[k], z.RealVal(v) if z.is_real(M[k]) else z.BoolVal(v == 'True')) for k, v in wit.items()])) for c in weight]
    less, equal = w.lex_point_checks(weight, pt)
    out(tag + ' no smaller witness', w.check_sat(D + [f, less], show, seed, (), J, tag + '|less', memo)[0], 'unsat')
    out(tag + ' exact witness', w.check_sat(D + [f, equal], show, seed, (), J, tag + '|equal', memo)[0], 'sat')
    return wit
age = z.Real('age'); declared, discharged = z.Bools('declared_bankrupt_by_court discharged'); undis = z.Bool('undischarged_bankrupt')
cit_birth, parents, citizen, sound, literate, conv5, member, disq = z.Bools(
    'citizen_by_birth both_parents_citizens citizen sound_mind reads_writes_kiswahili_or_english convicted_or_sentenced_within_5y party_member disqualified_from_public_office')
D = [age >= 0, z.Implies(discharged, declared), undis == z.And(declared, z.Not(discharged)), z.Implies(cit_birth, citizen)]
SHOW = [age, declared, discharged, undis, cit_birth, parents, citizen, sound, literate, conv5, member, disq]
odd = lambda *xs: sum(z.If(x, 1, 0) for x in xs)

# ---- rdz3d-1: s6B ----
T1 = load(1); t = node(T1, 'p:0244szf91'); H1 = 'A person shall qualify to apply for registration of a political party if-'
V1 = [(r'citizen of the United Republic by birth and both parents of that person are citizens', z.And(cit_birth, parents)),
      (r'person of sound mind', sound), (r'undischarged bankrupt having been declared by the court', undis),
      (r'attained or is above the age of eighteen years', age >= 18), (r'read and write in Kiswahili or English', literate),
      (r'been convicted or sentenced for commission of an offence', conv5)]
r = w.list_readings(t, H1, V1, flip=('c',), domain=D, show=SHOW, seed=seed, job=J, tag='tz-6b', use_memo=memo)
print('items', [l for l, _ in r['items']], 'joiner', r['joiner_printed'])
out('6B joiner', r['joiner_printed'], 'and')
out('6B readings equivalent', r['equivalent'], False)
out('6B readings disjoint (nobody qualifies under both)', r['disjoint'], True)
out('6B printed admits someone who is not an undischarged bankrupt', r['forced']['c'], ('unsat', None))
out('6B printed admits someone never declared bankrupt', w.check_sat(D + [r['printed'], z.Not(declared)], SHOW, seed, (), J, 'tz-6b|never', memo), ('unsat', None))
out('6B printed admits a discharged bankrupt', w.check_sat(D + [r['printed'], discharged], SHOW, seed, (), J, 'tz-6b|disch', memo), ('unsat', None))
out('6B printed admits nobody at all', r['empty_strict'], False)
wit = minimal(D, z.And(r['repaired'], z.Not(r['printed'])), [age, odd(declared, discharged, conv5)], SHOW, 'tz-6b|meant-not-printed')
print('6B minimal witness (may apply as meant, not as printed):', wit)
# mutations from the text: (c) with 'not' inserted -> printed equals the meant reading; (c) deleted -> no person differs
tm = t.replace('(c) that person is undischarged bankrupt', '(c) that person is not an undischarged bankrupt')
rm = w.list_readings(tm, H1, V1, domain=D, show=SHOW, seed=seed, job=J, tag='tz-6b-mut-not', use_memo=memo)
out('M1 6B "not" inserted: printed == meant', w.compare_readings_memo(rm['printed'], r['repaired'], D, SHOW, (), seed, J, 'tz-6b-mut-not-eq', memo)['equivalent'], True)
pd = z.And(*[p for (l, it), p in zip(r['items'], [w.item_predicate(it, V1) for _, it in r['items']]) if l != 'c'])
out('M2 6B (c) deleted: differs from meant only on undischarged bankrupts', w.check_sat(D + [z.Xor(pd, r['repaired']), z.Not(undis)], SHOW, seed, (), J, 'tz-6b-mut-del', memo)[0], 'unsat')

# ---- rdz3d-2: s10A ----
T2 = load(2); t2 = node(T2, 'p:0244sydec'); H2 = 'A person shall be qualified to contest for election or nomination as a leader of a political party if that person is-'
V2 = [(r'citizen of the United Republic who has attained or is above the age of twenty one years and who can read and write in Kiswahili or English', z.And(citizen, age >= 21, literate)),
      (r'member of the relevant political party', member), (r'been convicted of or sentenced for commission of an offence', conv5),
      (r'person of sound mind', sound), (r'undischarged bankrupt having been declared by a court', undis),
      (r'disqualified from holding public office under the Constitution', disq)]
r2 = w.list_readings(t2, H2, V2, flip=('e', 'f'), domain=D, show=SHOW, seed=seed, job=J, tag='tz-10a', use_memo=memo)
print('items', [l for l, _ in r2['items']], 'joiner', r2['joiner_printed'])
out('10A joiner', r2['joiner_printed'], 'and')
out('10A readings equivalent', r2['equivalent'], False)
out('10A readings disjoint (nobody qualifies under both)', r2['disjoint'], True)
out('10A printed admits someone not an undischarged bankrupt', r2['forced']['e'], ('unsat', None))
out('10A printed admits someone not disqualified from public office', r2['forced']['f'], ('unsat', None))
out('10A printed admits nobody at all', r2['empty_strict'], False)
wit2 = minimal(D, z.And(r2['repaired'], z.Not(r2['printed'])), [age, odd(declared, discharged, conv5, disq)], SHOW, 'tz-10a|meant-not-printed')
print('10A minimal witness (qualified as meant, not as printed):', wit2)
for lab, l in (('e', 'e'), ('f', 'f')):  # a person failing only one flipped item as printed is refused: each slip alone changes the outcome
    other = [p for (k, it), p in zip(r2['items'], [w.item_predicate(it, V2) for _, it in r2['items']]) if k != l]
    out(f'10A as printed, (%s) alone decides some case' % lab, w.check_sat(D + other + [z.Not(r2['printed'])], SHOW, seed, (), J, 'tz-10a|alone|' + l, memo)[0], 'sat')
t2m = t2.replace('(e) undischarged bankrupt', '(e) not an undischarged bankrupt').replace('(f) disqualified from', '(f) not disqualified from')
r2m = w.list_readings(t2m, H2, V2, domain=D, show=SHOW, seed=seed, job=J, tag='tz-10a-mut-not', use_memo=memo)
out('M3 10A "not" inserted in (e),(f): printed == meant', w.compare_readings_memo(r2m['printed'], r2['repaired'], D, SHOW, (), seed, J, 'tz-10a-mut-not-eq', memo)['equivalent'], True)
t2e = t2.replace('(e) undischarged bankrupt', '(e) not an undischarged bankrupt')
r2e = w.list_readings(t2e, H2, V2, domain=D, show=SHOW, seed=seed, job=J, tag='tz-10a-mut-e', use_memo=memo)
out('M4 10A "not" in (e) only: still not equivalent (f) alone', w.compare_readings_memo(r2e['printed'], r2['repaired'], D, SHOW, (), seed, J, 'tz-10a-mut-e-eq', memo)['equivalent'], False)
print('ALL ASSERTIONS HELD')
