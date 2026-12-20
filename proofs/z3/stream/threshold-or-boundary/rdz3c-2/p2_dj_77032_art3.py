# proof-id: pf-b8705e1b1fe5
"""RDZ3-C lead 2: DJ Ordonnance 77-032/PR (foreign emblems and flags) art. 3: "un emprisonnement de 15 à 3 mois".
Usage: python p2_dj_77032_art3.py SEED [mutate]
Premises (held text, quoted): floor  t >= 15 months ("de 15 ...");  ceiling t <= 3 months ("... à 3 mois").
Model choices: prison term t is a real number of months; both bounds binding and inclusive ("de ... à ...").
General check: wll_z3.band_nonempty (pattern a). Readings: STRICT (as printed) vs UNORDERED (3..15 months).
mutate: lower bound 15 -> 1 (the result must flip to sat)."""
import sys, json
pass  # a local setup line (host or path) is not published
import wll_z3 as W
import z3
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
mut = len(sys.argv) > 2 and sys.argv[2] == 'mutate'
lo, hi = (1 if mut else 15), 3
res, wit, core = W.band_nonempty(lo, hi, seed=seed, job='RDZ3-C', tag='dj-77-032-art3' + ('-mut' if mut else ''), use_memo=(seed == 0))
t = z3.Real('t')
strict = z3.And(t >= lo, t <= hi)
loose = z3.And(t >= min(lo, hi), t <= max(lo, hi))
cmp = W.compare_readings([t], t >= 0, strict, loose, minimize=t, seed=seed)
print(json.dumps({'lo_months': lo, 'hi_months': hi, 'band_nonempty': res, 'witness': wit, 'core': core,
                  'readings_equivalent': cmp['equivalent'], 'unordered_not_strict': cmp['loose_not_strict'],
                  'strict_not_unordered': cmp['strict_not_loose']}))
