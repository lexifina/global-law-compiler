# proof-id: pf-c0df4ea78e5f
"""inside-z3-v2b-6 (supersedes inside-v2b-6): row 'below 10000' (strict) and row 'above 10000' (strict). Claim check gap_witness(10000) must be sat; mutation gap_witness(10000, above_strict=False) must be unsat.
"""
import sys, os
pass  # a local setup line (host or path) is not published
import inside_z3 as Q
def ev(e):
    out = eval("Q." + e); return (out[0], (out[1],)) if isinstance(out, tuple) else (out, ())
r1 = Q.run(*ev('gap_witness(10000)')[:1], show=ev('gap_witness(10000)')[1], memo=False)[0]
r2 = Q.run(*ev('gap_witness(10000, above_strict=False)')[:1], show=ev('gap_witness(10000, above_strict=False)')[1], memo=False)[0]
assert (r1, r2) == ('sat', 'unsat'), (r1, r2)
print("OK", r1, r2)
