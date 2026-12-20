# proof-id: pf-a5d6b8f799e3
"""inside-z3-v1-31 (supersedes inside-v1-31): date 2006-04-01, stated weekday 6 (0=Monday), computed 5. Claim check weekday_claim(2006,4,1,6) must be unsat; mutation weekday_claim(2006,4,1,5) must be sat.
"""
import sys, os
pass  # a local setup line (host or path) is not published
import inside_z3 as Q
def ev(e):
    out = eval("Q." + e); return (out[0], (out[1],)) if isinstance(out, tuple) else (out, ())
r1 = Q.run(*ev('weekday_claim(2006,4,1,6)')[:1], show=ev('weekday_claim(2006,4,1,6)')[1], memo=False)[0]
r2 = Q.run(*ev('weekday_claim(2006,4,1,5)')[:1], show=ev('weekday_claim(2006,4,1,5)')[1], memo=False)[0]
assert (r1, r2) == ('unsat', 'sat'), (r1, r2)
print("OK", r1, r2)
