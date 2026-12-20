# proof-id: pf-c7fd52d00471
"""inside-z3-v1-30 (supersedes inside-v1-30): date 1945-02-19, stated weekday 4 (0=Monday), computed 0. Claim check weekday_claim(1945,2,19,4) must be unsat; mutation weekday_claim(1945,2,19,0) must be sat.
"""
import sys, os
pass  # a local setup line (host or path) is not published
import inside_z3 as Q
def ev(e):
    out = eval("Q." + e); return (out[0], (out[1],)) if isinstance(out, tuple) else (out, ())
r1 = Q.run(*ev('weekday_claim(1945,2,19,4)')[:1], show=ev('weekday_claim(1945,2,19,4)')[1], memo=False)[0]
r2 = Q.run(*ev('weekday_claim(1945,2,19,0)')[:1], show=ev('weekday_claim(1945,2,19,0)')[1], memo=False)[0]
assert (r1, r2) == ('unsat', 'sat'), (r1, r2)
print("OK", r1, r2)
