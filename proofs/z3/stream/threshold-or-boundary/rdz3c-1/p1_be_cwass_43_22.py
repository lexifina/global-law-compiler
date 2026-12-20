# proof-id: pf-d5956b00eb4a
"""RDZ3-C lead 1: BE (Wallonia) decree 8 Nov 2018 art. 25 = CWASS art. 43/22, 3°: "une amende de 500 à 125 euros
par attestation de soins établie erronément". Usage: python p1_be_cwass_43_22.py SEED [mutate]
Premises (held text, quoted):
  floor  : fine x >= 500   ("de 500 ...")
  ceiling: fine x <= 125   ("... à 125 euros")
Model choices: fine per certificate is a real number of euros; both bounds binding and inclusive ("de ... à ...").
General check: wll_z3.band_nonempty (pattern a). Readings: STRICT (as printed: 500 <= x <= 125) vs
UNORDERED (125 <= x <= 500); witness = an amount on which they differ.
mutate: lower bound 500 -> 50 (the result must flip to sat)."""
import sys, json
pass  # a local setup line (host or path) is not published
import wll_z3 as W
import z3
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
mut = len(sys.argv) > 2 and sys.argv[2] == 'mutate'
lo, hi = (50 if mut else 500), 125
res, wit, core = W.band_nonempty(lo, hi, seed=seed, job='RDZ3-C', tag='be-cwass-43/22-3' + ('-mut' if mut else ''), use_memo=(seed == 0))
x = z3.Real('x')
strict = z3.And(x >= lo, x <= hi)
loose = z3.And(x >= min(lo, hi), x <= max(lo, hi))
cmp = W.compare_readings([x], x >= 0, strict, loose, minimize=x, seed=seed)
print(json.dumps({'lo': lo, 'hi': hi, 'band_nonempty': res, 'witness': wit, 'core': core,
                  'readings_equivalent': cmp['equivalent'], 'unordered_not_strict': cmp['loose_not_strict'],
                  'strict_not_unordered': cmp['strict_not_loose']}))
