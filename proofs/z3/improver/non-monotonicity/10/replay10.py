# proof-id: pf-6376a46a280c
"""IMPROVER #10 (19 Dec 2026). Comoros, Code électoral (loi n° 22-017/AU, promulgated by décret n° 23-027/PR of
8 March 2023), art. 209 al. 2-4. Official texts: justice.gouv.km/texte/code-electoral/ (HTML) and the promulgated scan
(same words, OCR): overspend "inférieur à 10% du plafond" -> fine x10; "se situe entre 11 et 50 % du plafond" -> fine x20;
"supérieur à 50% du plafond" -> file sent to the electoral chamber. The Section "inflige l'une des sanctions suivantes".
The original template ('bands', tenths of a percent, SAT at 10.0) is rebuilt as the whole table over every reading of
the measured quantity (real or whole percent) and of "entre" (inclusive or exclusive), plus money amounts.
Run: ../../venv/bin/python replay10.py"""
import os, sys, json
pass  # a local setup line (host or path) is not published
from z3 import *
from wll_z3 import check_sat, band_cover

out = {}
def rec(tag, res, expect, wit=None):
    out[tag] = {'result': res, 'expected': expect, 'ok': res == expect, 'witness': wit}
    print(f"{tag:46s} {res:6s} expected {expect:6s} {'OK' if res == expect else 'MISMATCH'} {wit if res == 'sat' else ''}")
def run(tag, asserts, expect, show=(), minimize=()):
    res, w = check_sat(asserts, show=show, minimize=minimize, job='IMPROVER', tag='imp10-' + tag)
    rec(tag, res, expect, w)

def table(k=11, incl=True):
    """bands as printed, 'entre k et 50' inclusive or exclusive; domain: an overspend (x > 0)"""
    return [(None, 10, False, True, 'fine10'),            # inférieur à 10%
            (k, 50, not incl, not incl, 'fine20'),         # entre k et 50 %
            (50, None, True, False, 'refer')]              # supérieur à 50%

# 1. gap / clash for each reading (least witness), domain x > 0
for integer in (False, True):
    for incl in (True, False):
        tag = f"{'int' if integer else 'real'}_{'incl' if incl else 'excl'}"
        r = band_cover(table(11, incl), dom_lo=0, dom_lo_strict=True, integer=integer, job='IMPROVER', tag='imp10-' + tag)
        rec('gap_' + tag, r['gap'][0], 'sat', r['gap'][1])
        for (i, j, res, w) in r['clash']:
            rec(f'clash_{tag}_{i}{j}', res, 'unsat', w)

# 2. exact gap sets (whole domain), real and whole-percent readings, inclusive "entre"
x = Real('x'); n = Int('n')
def covered(v, k=11, incl=True):
    b2 = And(v >= k, v <= 50) if incl else And(v > k, v < 50)
    return Or(And(v > 0, v < 10), b2, v > 50)
run('gap_real_incl_exactly_10_to_11', [x > 0, Not(covered(x)) != And(x >= 10, x < 11)], 'unsat')
run('gap_real_excl_exactly', [x > 0, Not(covered(x, 11, False)) != Or(And(x >= 10, x <= 11), x == 50)], 'unsat')
run('gap_int_incl_exactly_10', [n > 0, Not(covered(n)) != (n == 10)], 'unsat')
run('gap_int_excl_exactly', [n > 0, Not(covered(n, 11, False)) != Or(n == 10, n == 11, n == 50)], 'unsat')
run('ten_uncovered_every_reading', [Or(covered(RealVal(10)), covered(RealVal(10), 11, False))], 'unsat')

# 3. minimal pairs (inclusive real reading): band of each point
def band(v):
    return If(And(v > 0, v < 10), 1, If(And(v >= 11, v <= 50), 2, If(v > 50, 3, 0)))
pairs = {'9.99': (RealVal('9.99'), 1), '10': (RealVal(10), 0), '10.99': (RealVal('10.99'), 0), '11': (RealVal(11), 2),
         '50': (RealVal(50), 2), '50.01': (RealVal('50.01'), 3)}
for k, (v, b) in pairs.items():
    run(f'pair_{k}_band_{b}', [band(v) != b], 'unsat')

# 4. consequence: fine as a share of the ceiling P is not monotone (more overspend, smaller sanction)
def fine(v):   # in units of the ceiling: x% overspend -> x/100 of P, times 10 or 20; 0 in the gap
    return If(And(v > 0, v < 10), 10 * v / 100, If(And(v >= 11, v <= 50), 20 * v / 100, 0))
x1, x2 = Reals('x1 x2')
run('fine_not_monotone', [0 < x1, x1 < x2, x2 <= 50, fine(x1) > fine(x2)], 'sat', show=[x1, x2], minimize=[x2])
def fine_fix(v):  # repair "entre 10 et 50"
    return If(And(v > 0, v < 10), 10 * v / 100, If(And(v >= 10, v <= 50), 20 * v / 100, 0))
run('fine_fix_monotone', [0 < x1, x1 < x2, x2 <= 50, fine_fix(x1) > fine_fix(x2)], 'unsat')

# 5. repair search: 'entre k et 50' for k in 0..20: no gap AND no clash, per reading
for incl in (True, False):
    good = []
    for k in range(0, 21):
        r = band_cover(table(k, incl), dom_lo=0, dom_lo_strict=True, integer=False, job='IMPROVER', tag=f'imp10-k{k}-{incl}')
        if r['gap'][0] == 'unsat' and all(c[2] == 'unsat' for c in r['clash']):
            good.append(k)
    rec(f"repair_k_{'incl' if incl else 'excl'}", 'sat' if good else 'unsat', 'sat' if incl else 'unsat', {'k': good})

# 6. money amounts: for every ceiling P > 0 some spending D falls in the gap; whole francs: every P >= 100
P, D = Reals('P D')
gapD = lambda D, P: And(100 * (D - P) >= 10 * P, 100 * (D - P) < 11 * P)
run('every_ceiling_has_gap_spend', [P > 0, Not(Exists([D], gapD(D, P)))], 'unsat')
Pi, Di = Ints('Pi Di')
run('whole_francs_P_ge_100_has_gap', [Pi >= 100, Not(Exists([Di], gapD(Di, Pi)))], 'unsat')
run('whole_francs_smallest_P', [Pi > 0, Exists([Di], gapD(Di, Pi))], 'sat', show=[Pi], minimize=[Pi])

json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'replay10.json'), 'w'), indent=1)
print('all ok' if all(v['ok'] for v in out.values()) else 'MISMATCHES')
