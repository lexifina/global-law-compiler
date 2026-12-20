# proof-id: pf-8bebdc3c57d9
"""RDZ3-E lead 1: CV Código Penal (DL 4/2003, republished 2015 and 2021) art. 159 "pena de prisão de 6 a 4 anos".
Usage: python p1_cv_cp_art159.py SEED [mutate]
General encoding, nothing hard-coded: the bounds and unit are PARSED from the quoted words (asserted to be in the
held text); (1) a lemma quantified over ALL real lo, hi proves that a band 'de lo a hi' (both bounds binding,
inclusive) admits some term iff lo <= hi; (2) the shared wll_z3.band_nonempty (memoised) decides the instance with an
unsat core; (3) readings of the band are compared over every term t >= 0 (months) with wll_z3.compare_readings.
Model choices: term t real, in months; 'anos' = 12 months; 'de X a Y' = floor X, ceiling Y (as in art. 158 of the
same code); art. 159 has no alternative penalty. mutate: parsed lower bound -> 1 (the result must flip to sat)."""
import sys, os, re, json
pass  # a local setup line (host or path) is not published
import wll_z3 as W
import z3
HERE = os.path.dirname(os.path.abspath(__file__))
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
mut = len(sys.argv) > 2 and sys.argv[2] == 'mutate'
QUOTE = ("O médico, enfermeiro ou outro profissional da saúde que recusar, ilegitimamente, assistência em caso de "
         "efectivo perigo para a vida ou de perigo grave para o corpo ou a saúde outrem, será punido com pena de prisão de 6 a 4 anos.")
assert QUOTE in open(os.path.join(HERE, 'held_art159_158.md'), encoding='utf-8').read(), 'quote not in held text'
MONTHS = {'anos': 12, 'ano': 12, 'meses': 1, 'mês': 1}
m = re.search(r'pena de prisão de (\d+) a (\d+) (anos|ano|meses|mês)', QUOTE)
lo_n, hi_n, unit = int(m.group(1)), int(m.group(2)), m.group(3)
units_in_clause = sorted(set(re.findall(r'\b(anos|ano|meses|mês|dias)\b', QUOTE)))
alternative_penalty = bool(re.search(r'\bou (pena de )?multa\b', QUOTE))
if mut:
    lo_n = 1
lo, hi = lo_n * MONTHS[unit], hi_n * MONTHS[unit]

# (1) general lemma over all lo, hi
L, H, T = z3.Reals('L H T')
lemma = z3.ForAll([L, H], z3.Exists([T], z3.And(T >= L, T <= H)) == (L <= H))
qs = z3.Then(z3.Tactic('qe'), z3.Tactic('smt')).solver()
qs.set('random_seed', seed)
qs.add(z3.Not(lemma))
lemma_res = str(qs.check())            # 'unsat' = lemma valid for every lo, hi
# (2) the instance, shared memoised check
res, wit, core = W.band_nonempty(lo, hi, seed=seed, job='RDZ3-E', tag='cv-cp-art159' + ('-mut' if mut else ''), use_memo=(seed == 0))
# (3) readings over all terms t >= 0 (months)
t = z3.Real('t')
strict = z3.And(t >= lo, t <= hi)                                   # as printed
ellipsis = z3.And(t >= lo_n * MONTHS['meses'], t <= hi)              # lower number read in months (not in the words)
unordered = z3.And(t >= min(lo, hi), t <= max(lo, hi))              # bounds swapped
out = {'parsed': {'lo': lo_n, 'hi': hi_n, 'unit': unit, 'units_in_clause': units_in_clause,
                  'alternative_penalty_in_clause': alternative_penalty},
       'lo_months': lo, 'hi_months': hi, 'lemma_forall_lo_hi': 'valid' if lemma_res == 'unsat' else lemma_res,
       'band_nonempty': res, 'witness': wit, 'core': core}
for name, a, b in (('strict_vs_ellipsis', strict, ellipsis), ('strict_vs_unordered', strict, unordered),
                   ('ellipsis_vs_unordered', ellipsis, unordered)):
    c = W.compare_readings([t], t >= 0, a, b, minimize=t, seed=seed)
    out[name] = {'equivalent': c['equivalent'], 'second_not_first': c['loose_not_strict'], 'first_not_second': c['strict_not_loose']}
print(json.dumps(out, ensure_ascii=False))
