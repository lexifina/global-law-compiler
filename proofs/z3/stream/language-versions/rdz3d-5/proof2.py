# proof-id: pf-7068575aaa51
"""RDZ3-D proof, narrowed: TZ Cap 258 s6B (lead rdz3d-5, prereg/5.md) and s10A (lead rdz3d-6, prereg/6.md): LIST SATISFACTION ONLY.
Run: python3 proof2.py SEED [nomemo] beside prereg/ and wll_z3.py. The printed list is BUILT FROM THE QUOTED TEXT (wll_z3.list_readings:
items, joiner, each item's own 'not'); 'sat_list' below means 'meets every listed condition', not 'may apply/contest'."""
import sys, re, hashlib, pathlib, z3 as z, wll_z3 as w
seed = int(sys.argv[1]); memo = not (len(sys.argv) > 2 and sys.argv[2] == 'nomemo'); J = 'RDZ3-D'
def load(n):
    b = pathlib.Path(f'prereg/{n}.md').read_bytes(); print('prereg', n, hashlib.sha256(b).hexdigest()); return b.decode()
def node(T, key):
    return re.search(r'\n' + re.escape(key) + r' [^\n]*\n[^\n]*\n(?:  quote[^\n]*\n)*```\n(.*?)\n```\n', T, re.S).group(1)
def out(label, got, expected): print(label, got); assert got == expected, (label, got, expected)
def minimal(D, f, weight, show, tag):
    res, wit = w.check_sat(D + [f], show, seed, weight, J, tag + '|min', memo); assert res == 'sat'
    M = {str(t): t for t in show}
    pt = [z.simplify(z.substitute(c, *[(M[k], z.RealVal(v) if z.is_real(M[k]) else z.BoolVal(v == 'True')) for k, v in wit.items()])) for c in weight]
    less, equal = w.lex_point_checks(weight, pt)
    out(tag + ' no smaller case', w.check_sat(D + [f, less], show, seed, (), J, tag + '|less', memo)[0], 'unsat')
    out(tag + ' exact case', w.check_sat(D + [f, equal], show, seed, (), J, tag + '|equal', memo)[0], 'sat')
    return wit
age = z.Real('age'); declared, discharged, undis = z.Bools('declared_bankrupt_by_court discharged undischarged_bankrupt')
cit_birth, parents, citizen, sound, literate, conv5, member, disq = z.Bools(
    'citizen_by_birth both_parents_citizens citizen sound_mind reads_writes_kiswahili_or_english convicted_or_sentenced_within_5y party_member disqualified_from_public_office')
D = [age >= 0, z.Implies(discharged, declared), undis == z.And(declared, z.Not(discharged)), z.Implies(cit_birth, citizen)]
SHOW = [age, declared, discharged, undis, cit_birth, parents, citizen, sound, literate, conv5, member, disq]
odd = lambda *xs: sum(z.If(x, 1, 0) for x in xs)
# ---- rdz3d-5: s6B ----
T = load(5); t = node(T, 'p:0244szf91'); H = 'A person shall qualify to apply for registration of a political party if-'
V = [(r'citizen of the United Republic by birth and both parents of that person are citizens', z.And(cit_birth, parents)),
     (r'person of sound mind', sound), (r'undischarged bankrupt having been declared by the court', undis),
     (r'attained or is above the age of eighteen years', age >= 18), (r'read and write in Kiswahili or English', literate),
     (r'been convicted or sentenced for commission of an offence', conv5)]
r = w.list_readings(t, H, V, flip=('c',), domain=D, show=SHOW, seed=seed, job=J, tag='tz-6b', use_memo=memo)
print('items', [l for l, _ in r['items']], 'joiner', r['joiner_printed']); out('6B joiner', r['joiner_printed'], 'and')
out('6B list met by someone not an undischarged bankrupt', r['forced']['c'], ('unsat', None))
out('6B list met by someone never declared bankrupt', w.check_sat(D + [r['printed'], z.Not(declared)], SHOW, seed, (), J, 'tz-6b|never', memo), ('unsat', None))
out('6B list met by a discharged bankrupt', w.check_sat(D + [r['printed'], discharged], SHOW, seed, (), J, 'tz-6b|disch', memo), ('unsat', None))
out('6B printed list empty (UNSAT)', r['empty_strict'], False); out('6B comparison list empty (UNSAT)', r['empty_loose'], False)
out('6B printed and comparison lists disjoint', r['disjoint'], True)
wit = minimal(D, z.And(r['repaired'], z.Not(r['printed'])), [age, odd(declared, discharged, conv5)], SHOW, 'tz-6b|meant-not-printed')
print('6B minimal case meeting the comparison list, not the printed one:', wit)
tm = t.replace('(c) that person is undischarged bankrupt', '(c) that person is not an undischarged bankrupt')
rm = w.list_readings(tm, H, V, domain=D, show=SHOW, seed=seed, job=J, tag='tz-6b-mut-not', use_memo=memo)
out('M1 6B "not" in (c): printed list == comparison list', w.compare_readings_memo(rm['printed'], r['repaired'], D, SHOW, (), seed, J, 'tz-6b-mut-not-eq', memo)['equivalent'], True)
# ---- rdz3d-6: s10A ----
T2 = load(6); t2 = node(T2, 'p:0244sydec'); H2 = 'A person shall be qualified to contest for election or nomination as a leader of a political party if that person is-'
V2 = [(r'citizen of the United Republic who has attained or is above the age of twenty one years and who can read and write in Kiswahili or English', z.And(citizen, age >= 21, literate)),
      (r'member of the relevant political party', member), (r'been convicted of or sentenced for commission of an offence', conv5),
      (r'person of sound mind', sound), (r'undischarged bankrupt having been declared by a court', undis),
      (r'disqualified from holding public office under the Constitution', disq)]
r2 = w.list_readings(t2, H2, V2, flip=('e', 'f'), domain=D, show=SHOW, seed=seed, job=J, tag='tz-10a', use_memo=memo)
print('items', [l for l, _ in r2['items']], 'joiner', r2['joiner_printed']); out('10A joiner', r2['joiner_printed'], 'and')
out('10A list met by someone not an undischarged bankrupt', r2['forced']['e'], ('unsat', None))
out('10A list met by someone not disqualified from public office', r2['forced']['f'], ('unsat', None))
out('10A printed and comparison lists disjoint', r2['disjoint'], True)
t2m = t2.replace('(e) undischarged bankrupt', '(e) not an undischarged bankrupt').replace('(f) disqualified from', '(f) not disqualified from')
r2m = w.list_readings(t2m, H2, V2, domain=D, show=SHOW, seed=seed, job=J, tag='tz-10a-mut-not', use_memo=memo)
out('M2 10A "not" in (e),(f): printed list == comparison list', w.compare_readings_memo(r2m['printed'], r2['repaired'], D, SHOW, (), seed, J, 'tz-10a-mut-not-eq', memo)['equivalent'], True)
t2e = t2.replace('(e) undischarged bankrupt', '(e) not an undischarged bankrupt')
r2e = w.list_readings(t2e, H2, V2, domain=D, show=SHOW, seed=seed, job=J, tag='tz-10a-mut-e', use_memo=memo)
out('M3 10A "not" in (e) only: list still met only by persons disqualified from public office', w.check_sat(D + [r2e['printed'], z.Not(disq)], SHOW, seed, (), J, 'tz-10a-mut-e|f', memo)[0], 'unsat')
print('ALL ASSERTIONS HELD')
