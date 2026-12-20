# proof-id: pf-a0d8fe2607be
"""inside-z3-v1-28 (supersedes inside-v1-28): date 2007-04-29, stated weekday 3 (0=Monday), computed 6. Claim check weekday_claim(2007,4,29,3) must be unsat; mutation weekday_claim(2007,4,29,6) must be sat.
"""
import sys, os
pass  # a local setup line (host or path) is not published
import inside_z3 as Q
def ev(e):
    out = eval("Q." + e); return (out[0], (out[1],)) if isinstance(out, tuple) else (out, ())
r1 = Q.run(*ev('weekday_claim(2007,4,29,3)')[:1], show=ev('weekday_claim(2007,4,29,3)')[1], memo=False)[0]
r2 = Q.run(*ev('weekday_claim(2007,4,29,6)')[:1], show=ev('weekday_claim(2007,4,29,6)')[1], memo=False)[0]
assert (r1, r2) == ('unsat', 'sat'), (r1, r2)
print("OK", r1, r2)
