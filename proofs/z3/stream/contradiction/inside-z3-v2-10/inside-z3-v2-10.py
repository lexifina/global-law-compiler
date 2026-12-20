# proof-id: pf-88c4af73a74d
"""inside-z3-v2-10 (supersedes inside-v2-10): row 'up to 2.0' (inclusive) and row 'from 2.0' (inclusive). Claim check overlap_witness(2.0) must be sat; mutation overlap_witness(2.0, from_incl=False) must be unsat.
"""
import sys, os
pass  # a local setup line (host or path) is not published
import inside_z3 as Q
def ev(e):
    out = eval("Q." + e); return (out[0], (out[1],)) if isinstance(out, tuple) else (out, ())
r1 = Q.run(*ev('overlap_witness(2.0)')[:1], show=ev('overlap_witness(2.0)')[1], memo=False)[0]
r2 = Q.run(*ev('overlap_witness(2.0, from_incl=False)')[:1], show=ev('overlap_witness(2.0, from_incl=False)')[1], memo=False)[0]
assert (r1, r2) == ('sat', 'unsat'), (r1, r2)
print("OK", r1, r2)
