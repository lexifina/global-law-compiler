# proof-id: pf-099657db6496
# IMPROVER #23: NO Grunnloven 59(3) "godkjente stemmene" vs valgloven 11-7(2) "godkjente og partifordelte".
# Over every vote distribution (party votes v_i >= 0, blanks B >= 0): the two 4 % gates coincide under the
# enactment reading (June 2022: blank ballots could not be approved, old valgloven 10-3(1); Prop. 45 L p. 291:
# basis "videreført"), and differ only in an exact band under the dynamic literal reading (blanks approved by 10-3(2)).
import sys, os, z3
pass  # a local setup line (host or path) is not published
from wll_z3 import check_sat
memo = "--replay" not in sys.argv
JOB = "IMPROVER-23"
v, P, B = z3.Ints("v P B")      # party votes, all party-distributed votes, blank ballots
dom = [v >= 0, P >= v, B >= 0]
act = 25 * v >= P                  # 4 % of godkjente og partifordelte
approved_2022 = P                  # enactment reading: approved votes = party votes (blanks rejected)
const_2022 = 25 * v >= approved_2022
const_dyn = 25 * v >= P + B        # literal reading with blanks approved (10-3(2))
out = []
r = check_sat(dom + [act != const_2022], job=JOB, tag="no59-enact", use_memo=memo)[0]
out.append(("L1 enactment reading: gates differ for some distribution", r, "unsat"))
r = check_sat(dom + [z3.Not((act != const_dyn) == z3.And(B > 0, 25 * v >= P, 25 * v < P + B))], job=JOB, tag="no59-band", use_memo=memo)[0]
out.append(("L2 dynamic reading: gates differ iff B > 0 and P <= 25v < P + B", r, "unsat"))
r = check_sat(dom + [const_dyn, z3.Not(act)], job=JOB, tag="no59-mono", use_memo=memo)[0]
out.append(("L3 dynamic reading never admits a party the Act excludes", r, "unsat"))
r = check_sat(dom + [act, z3.Not(const_dyn)], job=JOB, tag="no59-wit", use_memo=memo)[0]
out.append(("L4 dynamic reading excludes some party the Act admits (P5: 400/10000, 10 blanks)", r, "sat"))
ok = all(g == e for _, g, e in out)
for n, g, e in out: print("OK " if g == e else "BAD", f"{n}: {g} (expected {e})")
print("ALL OK" if ok else "FAIL")
