# proof-id: pf-fafdbbfcec61
"""IMPROVER #9 (19 Dec 2026). Norfolk Island, Bankruptcy Act 2006 (NI) s. 110(2), official compilation No. 4
(C2021Q00008, in force from 25 Dec 2020): "(2) Notwithstanding subsection (2) the trustee must, if funds are available
after allowing for the weights of administration, effect payment of child support payments due by a bankrupt after the
date of determination of bankruptcy."  s. 110(1): with the creditors' (or committee of inspection's) consent the trustee
MAY make an allowance "(c) for the support of the bankrupt and his or her family".
The original Z3 template ('circle': x in {0,1}, a self-citing rule returns 'copy', SAT both ways) read the slip as
'no unique decision'. Here the operative effect is modelled: what the trustee is bound to do for every input, under
every reading of s. 110(1), every conflict rule, and every target of the 'Notwithstanding' reference.
Run: ../../venv/bin/python replay9.py"""
import os, sys, json
pass  # a local setup line (host or path) is not published
from z3 import *
from wll_z3 import check_sat

consent = Bool('consent')      # creditors' resolution or committee of inspection consent (s. 110(1)(a)/(b))
avail   = Bool('avail')        # funds available after the weights of administration (s. 110(2))
fam     = Bool('fam')          # child support counts as "support of the bankrupt and his or her family" (s. 110(1)(c))
excl    = Bool('excl')         # reading X: s. 110(1) is the exclusive route for family support out of the estate
                               # (False = reading P: s. 110(1) only grants a power and bars nothing)
spec    = Bool('spec')         # conflict rule S: the specific mandatory s. 110(2) prevails (False = U: unresolved)

def bound(ref, must):
    """Constraints on 'must' (trustee bound to pay the post-determination child support) when the
    Notwithstanding clause of s. 110(2) points at subsection 'ref' (0 = no clause, 1 = intended, 2 = printed)."""
    bar1 = And(excl, fam, Not(consent))          # what s. 110(1) would forbid under reading X
    displaced = (ref == 1)                       # only s. 110(1) can bar; a clause naming (2) or (3) displaces nothing
    effbar = And(bar1, Not(displaced))
    conflict = And(avail, effbar)
    return [If(conflict,
               If(spec, must == True, And(must, Not(must))),   # S: mandatory duty wins; U: no consistent decision
               must == And(avail, Not(effbar)))]

out = {}
def run(tag, asserts, expect, show=()):
    res, w = check_sat(asserts, show=show, job='IMPROVER', tag='imp9-' + tag)
    out[tag] = {'result': res, 'expected': expect, 'ok': res == expect,
                'witness': {k: str(v) for k, v in (w or {}).items()}}
    print(f"{tag:42s} {res:6s} expected {expect:6s} {'OK' if res == expect else 'MISMATCH'} "
          f"{out[tag]['witness'] if res == 'sat' else ''}")

m1, m2, m2b, m0 = Bools('must_intended must_printed must_printed_b must_deleted')
V = [consent, avail, fam, excl, spec]
refv = Int('ref')

# 1. the template's claim: printed text gives two decisions for one input -> must be unsat (decision unique)
run('printed_two_decisions', bound(2, m2) + bound(2, m2b) + [m2 != m2b], 'unsat')
# 2. printed vs intended, readings P (excl False): never differ
run('printed_vs_intended_P', bound(2, m2) + bound(1, m1) + [Not(excl), m2 != m1], 'unsat')
# 3. reading X with conflict rule S: never differ
run('printed_vs_intended_X_S', bound(2, m2) + bound(1, m1) + [excl, spec, m2 != m1], 'unsat')
# 4. reading X with U: the printed text has no consistent decision where the intended one binds the trustee
run('printed_no_decision_X_U', bound(1, m1) + [excl, Not(spec), m1,
     Not(Exists([m2], And(bound(2, m2))))], 'sat', show=V)
# 4b. ... and exactly at consent False, fam True, avail True (whole domain: any other input decides)
run('printed_fails_only_there', bound(1, m1) + [Not(Exists([m2], And(bound(2, m2)))),
     Not(And(excl, Not(spec), Not(consent), fam, avail))], 'unsat')
# 5. the printed clause is inert: identical to deleting it, every input, every reading
run('printed_equals_deleted', [Exists([m2], And(bound(2, m2))) != Exists([m0], And(bound(0, m0)))], 'unsat')
run('printed_equals_deleted_value', bound(2, m2) + bound(0, m0) + [m2 != m0], 'unsat')
# 6. reference search: which targets restore the intended effect under X+U for every input -> only subsection (1)
def agrees_everywhere(ref):
    a = Bool('a')   # same consistent decisions for every input
    return ForAll([consent, avail, fam, a], And(bound(1, a)) == And(bound(ref, a)))
for k in range(0, 4):
    run(f'ref_{k}_agrees_with_intended', [excl, Not(spec), agrees_everywhere(k)], 'sat' if k == 1 else 'unsat')
# 7. minimal pairs under X+U (one condition flipped from the failing input)
base = [excl, Not(spec), fam, avail]
run('pair_consent_T_printed_binds', bound(2, m2) + base + [consent, m2], 'sat')
run('pair_fam_F_printed_binds', bound(2, m2) + [excl, Not(spec), Not(fam), avail, Not(consent), m2], 'sat')
run('pair_avail_F_printed_free', bound(2, m2) + [excl, Not(spec), fam, Not(avail), Not(consent), Not(m2)], 'sat')
run('pair_avail_F_intended_free', bound(1, m1) + [excl, Not(spec), fam, Not(avail), Not(consent), Not(m1)], 'sat')
# 8. mutant guard: if (1) barred everyone (fam forced True, excl True, U) and the clause named (1), the duty still binds
run('mutant_guard_intended_binds', bound(1, m1) + [excl, Not(spec), fam, avail, Not(consent), m1], 'sat')

json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'replay9.json'), 'w'), indent=1)
print('all ok' if all(v['ok'] for v in out.values()) else 'MISMATCHES')
