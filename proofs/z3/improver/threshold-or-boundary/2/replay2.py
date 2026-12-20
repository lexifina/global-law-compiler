# proof-id: pf-307dd70364be
# IMPROVER #2 Z3 replay (décret 91-155 art. 42): reuses lib wll_z3.band_cover (memoised).
import sys, json
pass  # a local setup line (host or path) is not published
import wll_z3 as W
J = 'IMPROVER-2'
# seniority in days is not a fixed multiple of years; months used, real-valued (any fraction of a month)
printed = [(None, 6, False, True, '8 days'), (6, 24, False, False, '1 month'), (24, None, False, False, '2 months')]
mutant  = [(None, 6, False, True, '8 days'), (6, 24, False, True, '1 month'), (24, None, False, False, '2 months')]
orig    = [(0, 24, False, False, '1 month'), (24, None, False, False, '2 months')]   # original spec in months (0 years -> 0)
out = {}
for name, b in (('printed', printed), ('mutant_moins_de_deux_ans', mutant), ('original_spec', orig)):
    out[name] = W.band_cover(b, dom_lo=0, job=J, tag=name)
print(json.dumps(out, default=str))
