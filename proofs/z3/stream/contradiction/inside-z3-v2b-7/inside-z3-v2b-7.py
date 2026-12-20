# proof-id: pf-1e9093037a4c
"""inside-z3-v2b-7 (supersedes inside-v2b-7): row 'below 5000.0' (strict) and row 'above 5000.0' (strict). Claim check gap_witness(5000.0) must be sat; mutation gap_witness(5000.0, above_strict=False) must be unsat.
"""
import sys, os
pass  # a local setup line (host or path) is not published
import inside_z3 as Q
def ev(e):
    out = eval("Q." + e); return (out[0], (out[1],)) if isinstance(out, tuple) else (out, ())
r1 = Q.run(*ev('gap_witness(5000.0)')[:1], show=ev('gap_witness(5000.0)')[1], memo=False)[0]
r2 = Q.run(*ev('gap_witness(5000.0, above_strict=False)')[:1], show=ev('gap_witness(5000.0, above_strict=False)')[1], memo=False)[0]
assert (r1, r2) == ('sat', 'unsat'), (r1, r2)
print("OK", r1, r2)
