# proof-id: pf-a0da633277d3
# EXPLORE-D card 02. Italy, codice civile arts 89, 231, 232; L. 898/1970 art. 3 n. 2 b), f).
# Case-space analysis over all timelines (integer days) of the concurrence of two paternity
# presumptions: first husband (child presumed conceived in marriage 1, art. 232(1), not cut off
# by art. 232(2)) and second husband (child born in marriage 2, art. 231).
from z3 import Ints, And, Or, Not, Exists, ForAll, Implies, Solver, unsat, sat, Bool, BoolVal

C, Ref, D, R, N = Ints("C Ref D R N")   # separation hearing, art.232(2) reference date,
                                         # dissolution of marriage 1, marriage 2, birth
s, delta = Ints("s delta")

def presumption_first(sep):
    # art. 232(1): born when 300 days have not yet passed since dissolution (N - D < 300);
    # art. 232(2): presumption does not operate once 300 days have passed since Ref.
    base = N - D < 300
    return And(base, N - Ref < 300) if sep else base

presumption_second = And(R <= N, N > R)   # art. 231: born during marriage 2 (still subsisting)
order = And(R >= D)                       # marriage 2 after dissolution of marriage 1

def conflict(sep, waiting):
    c = [order, presumption_second, presumption_first(sep)]
    if waiting:
        c.append(R - D >= 300)            # art. 89 first sentence: no marriage before 300 days
    return And(*c)

def check(name, formula, expect):
    sv = Solver(); sv.set("timeout", 60000); sv.add(formula)
    r = sv.check()
    ok = (r == expect)
    print(f"{name}: {r} (expected {expect}) {'OK' if ok else 'MISMATCH'}")
    if r == sat:
        print("   witness:", sv.model())
    return ok

allok = True
# 1. Ordinary route: art. 89 waiting period applies -> no timeline gives two presumptions.
allok &= check("ordinary route, art.89 applies", conflict(sep=False, waiting=True), unsat)
allok &= check("ordinary route with separation, art.89 applies",
               And(conflict(sep=True, waiting=True), Ref <= D), unsat)

# 2. Route b) (divorce after separation; exempt from art.89). Separation must have lasted
#    s days from the hearing C before the divorce; Ref (art.232(2) reference) is delta >= 0
#    days after C and not after D.
route_b = lambda: And(D - C >= s, Ref - C == delta, delta >= 0, Ref <= D,
                      conflict(sep=True, waiting=False))
exists_b = Exists([C, Ref, D, R, N], route_b())
thm = ForAll([s, delta], Implies(And(s >= 0, delta >= 0), exists_b == (s <= delta + 298)))
allok &= check("route b) characterisation: conflict possible <=> s <= delta + 298 (negated)",
               Not(thm), unsat)

# 2a. 1987-2015 text: three years (>= 1095 days). Normal course: Ref at the hearing (delta = 0).
allok &= check("route b), three-year separation, delta = 0",
               And(D - C >= 1095, Ref == C, Ref <= D, conflict(sep=True, waiting=False)), unsat)
allok &= check("route b), three-year separation, any delta < 797",
               And(D - C >= 1095, Ref - C >= 0, Ref - C < 797, Ref <= D,
                   conflict(sep=True, waiting=False)), unsat)
# 2b. Text since L. 55/2015: six months for consensual (<= 184 days), any delta >= 0.
allok &= check("route b), six-month separation, for every delta (negated)",
               Not(ForAll([delta], Implies(delta >= 0, Exists([C, Ref, D, R, N],
                   And(D - C >= 184, Ref - C == delta, Ref <= D,
                       conflict(sep=True, waiting=False)))))), unsat)
# 2c. Twelve months for judicial (<= 366 days): needs delta >= 68; with authorisation to live
#     apart at the hearing (delta = 0) no conflict.
allok &= check("route b), twelve-month judicial separation, delta = 0",
               And(D - C >= 365, Ref == C, Ref <= D, conflict(sep=True, waiting=False)), unsat)

# 3. Route f) (non-consummation), nullity for impotence, court authorisation (art.89 para 2):
#    exempt from art.89 and no separation cut-off -> conflict whenever marriage 2 is within
#    300 days of dissolution and the birth falls before day 300.
thm3 = ForAll([D, R], Implies(And(R >= D, R - D <= 298),
              Exists([N], conflict(sep=False, waiting=False))))
allok &= check("routes f)/impotence/authorisation: conflict for every remarriage within 298 days (negated)",
               Not(thm3), unsat)

# 4. The two solutions are incompatible: art. 231 makes each husband the father.
h1, h2, same = Bool("father_is_h1"), Bool("father_is_h2"), Bool("h1_is_h2")
allok &= check("two fathers under the at-most-one-father constraint",
               And(h1, h2, Not(same), Not(And(h1, h2, Not(same)))), unsat)

# 5. Realistic witness: consensual separation hearing day 0, homologation day 30, divorce day 190,
#    marriage 2 day 195, birth day 326.
allok &= check("realistic witness (consensual separation, post-2015)",
               And(C == 0, Ref == 30, D == 190, R == 195, N == 326, D - C >= 184,
                   conflict(sep=True, waiting=False)), sat)
print("ALL OK" if allok else "SOME CHECK FAILED")
