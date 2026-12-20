# proof-id: pf-901098f46d86
"""inside-z3-v1-24 (supersedes inside-v1-24): date 2007-06-07, stated weekday 0 (0=Monday), computed 3. Claim check weekday_claim(2007,6,7,0) must be unsat; mutation weekday_claim(2007,6,7,3) must be sat.
"""
import sys, os
pass  # a local setup line (host or path) is not published
import inside_z3 as Q
def ev(e):
    out = eval("Q." + e); return (out[0], (out[1],)) if isinstance(out, tuple) else (out, ())
r1 = Q.run(*ev('weekday_claim(2007,6,7,0)')[:1], show=ev('weekday_claim(2007,6,7,0)')[1], memo=False)[0]
r2 = Q.run(*ev('weekday_claim(2007,6,7,3)')[:1], show=ev('weekday_claim(2007,6,7,3)')[1], memo=False)[0]
assert (r1, r2) == ('unsat', 'sat'), (r1, r2)
print("OK", r1, r2)
