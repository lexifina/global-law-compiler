# proof-id: pf-c31f42816580
"""inside-z3-v1-46 (supersedes inside-v1-46): one quantity stated as 5 and as 4. Claim check equal_claim(5,4) must be unsat; mutation equal_claim(5,5) must be sat.
"""
import sys, os
pass  # a local setup line (host or path) is not published
import inside_z3 as Q
def ev(e):
    out = eval("Q." + e); return (out[0], (out[1],)) if isinstance(out, tuple) else (out, ())
r1 = Q.run(*ev('equal_claim(5,4)')[:1], show=ev('equal_claim(5,4)')[1], memo=False)[0]
r2 = Q.run(*ev('equal_claim(5,5)')[:1], show=ev('equal_claim(5,5)')[1], memo=False)[0]
assert (r1, r2) == ('unsat', 'sat'), (r1, r2)
print("OK", r1, r2)
