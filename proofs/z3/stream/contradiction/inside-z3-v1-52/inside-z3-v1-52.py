# proof-id: pf-c421a6a8350f
"""inside-z3-v1-52 (supersedes inside-v1-52): one quantity stated as 30 and as 40. Claim check equal_claim(30,40) must be unsat; mutation equal_claim(30,30) must be sat.
"""
import sys, os
pass  # a local setup line (host or path) is not published
import inside_z3 as Q
def ev(e):
    out = eval("Q." + e); return (out[0], (out[1],)) if isinstance(out, tuple) else (out, ())
r1 = Q.run(*ev('equal_claim(30,40)')[:1], show=ev('equal_claim(30,40)')[1], memo=False)[0]
r2 = Q.run(*ev('equal_claim(30,30)')[:1], show=ev('equal_claim(30,30)')[1], memo=False)[0]
assert (r1, r2) == ('unsat', 'sat'), (r1, r2)
print("OK", r1, r2)
