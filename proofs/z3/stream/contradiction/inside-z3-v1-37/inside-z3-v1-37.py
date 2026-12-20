# proof-id: pf-315c64e393e5
"""inside-z3-v1-37 (supersedes inside-v1-37): written year '12008'. Claim check year_digits_claim('12008') must be unsat; mutation year_digits_claim('1999') must be sat.
"""
import sys, os
pass  # a local setup line (host or path) is not published
import inside_z3 as Q
def ev(e):
    out = eval("Q." + e); return (out[0], (out[1],)) if isinstance(out, tuple) else (out, ())
r1 = Q.run(*ev("year_digits_claim('12008')")[:1], show=ev("year_digits_claim('12008')")[1], memo=False)[0]
r2 = Q.run(*ev("year_digits_claim('1999')")[:1], show=ev("year_digits_claim('1999')")[1], memo=False)[0]
assert (r1, r2) == ('unsat', 'sat'), (r1, r2)
print("OK", r1, r2)
