# proof-id: pf-496f2dbf5b3f
"""inside-z3-v1-26 (supersedes inside-v1-26): date 2008-04-28, stated weekday 1 (0=Monday), computed 0. Claim check weekday_claim(2008,4,28,1) must be unsat; mutation weekday_claim(2008,4,28,0) must be sat.
"""
import sys, os
pass  # a local setup line (host or path) is not published
import inside_z3 as Q
def ev(e):
    out = eval("Q." + e); return (out[0], (out[1],)) if isinstance(out, tuple) else (out, ())
r1 = Q.run(*ev('weekday_claim(2008,4,28,1)')[:1], show=ev('weekday_claim(2008,4,28,1)')[1], memo=False)[0]
r2 = Q.run(*ev('weekday_claim(2008,4,28,0)')[:1], show=ev('weekday_claim(2008,4,28,0)')[1], memo=False)[0]
assert (r1, r2) == ('unsat', 'sat'), (r1, r2)
print("OK", r1, r2)
