# proof-id: pf-44a7f727922e
# IMPROVER #4 (Z3): Greece, π.δ. 80/2022 art. 341 (= ν. 1387/1983 art. 1 as replaced by ν. 3863/2010 art. 74)
# against Directive 98/59/EC art. 1(1)(a). Reuses lib wll_z3.check_sat (memoised).
import sys, json
pass  # a local setup line (host or path) is not published
import wll_z3 as W
from z3 import Int, Real, And, Or, Not, If, RealVal, ToReal, Q
J = 'IMPROVER-4'
N = Int('N'); p = Real('p')

def limit(N, p):            # art. 341(2): limit fixed by staff at the start of the month
    return If(N <= 150, RealVal(6), If(p * ToReal(N) < 30, p * ToReal(N), RealVal(30)))
def greek(N, months, p):    # art. 341(1): > 20 staff and some calendar month EXCEEDS the limit
    return And(N > 20, Or(*[RealVal(c) > limit(N, p) for c in months]))
def dir_i(N, c):            # Dir. art 1(1)(a)(i): over 30 days
    return Or(And(N > 20, N < 100, c >= 10), And(N >= 100, N < 300, 10 * c >= N), And(N >= 300, c >= 30))
def dir_ii(c):              # Dir. art 1(1)(a)(ii): over 90 days, at least 20, any size
    return c >= 20
pct = And(p > 0, p <= 1)    # art. 341(2)(b): the percentage may be reset each semester by ministerial decision
res = {}
def prove(name, hyp, concl):   # valid iff hyp ∧ ¬concl is UNSAT
    r, w = W.check_sat([hyp, Not(concl)], show=[N, p], job=J, tag=name)
    res[name] = r
def sat(name, *a):
    r, w = W.check_sat(list(a), show=[N, p], job=J, tag=name)
    res[name] = (r, w)

# T1: every staff size 21..99, ANY percentage: 5 dismissals on the last day of a month + 5 on the next day
prove('T1_option_i_not_contained_21_99', And(N > 20, N < 100, pct), And(dir_i(N, 10), Not(greek(N, [5, 5], p))))
# T2: every staff size 21..150, ANY percentage: 6/6/6/2 on 31 Jan, Feb, Mar, by 30 Apr (90 days, 4 months)
prove('T2_option_ii_not_contained_21_150', And(N > 20, N <= 150, pct), And(dir_ii(20), Not(greek(N, [6, 6, 6, 2], p))))
# T3: threshold edge, no calendar effect: 30 dismissals on ONE day, staff >= 600, printed 5%
prove('T3_option_i_edge_30_N600', And(N >= 600, p == Q(1, 20)), And(dir_i(N, 30), Not(greek(N, [30], p))))
# T4: 20 dismissals on ONE day, staff >= 400, printed 5%
prove('T4_option_ii_one_day_N400', And(N >= 400, p == Q(1, 20)), And(dir_ii(20), Not(greek(N, [20], p))))
# original witnesses
sat('orig_case1_N41_5_5', N == 41, pct, dir_i(N, 10), Not(greek(N, [5, 5], p)))
sat('orig_case2_N241_7_7_6_p5', N == 241, p == Q(1, 20), dir_ii(20), Not(greek(N, [7, 7, 6], p)))
sat('orig_case2_N241_7_7_6_p2', N == 241, p == Q(1, 50), Not(greek(N, [7, 7, 6], p)))   # minister sets 2%: unsat expected
sat('orig_case1_option_ii', N == 41, dir_ii(10))                                       # case 1 under option (ii): unsat expected
sat('orig_case2_option_i', N == 241, dir_i(N, 7))                                      # case 2 under option (i) (max 30-day count 7 when 7/7/6 a month apart): unsat expected
# minimal pairs
sat('pair_same_month_10_N41_greek', N == 41, pct, greek(N, [10], p))                    # sat expected (collective)
sat('pair_9_in_30_days_N41_dir_i', N == 41, dir_i(N, 9))                               # unsat expected
sat('pair_31_one_day_N600_greek', N == 600, p == Q(1, 20), greek(N, [31], p))           # sat expected
sat('pair_6_6_6_3_N100_greek', N == 100, pct, greek(N, [6, 6, 6, 3], p))               # unsat expected (21 still not collective)
# mutant: rolling 30-day window instead of calendar month (limit unchanged): 5+5 within 2 days counts as 10
prove('M1_rolling_closes_T1', And(N > 20, N < 100, pct), greek(N, [10], p))
print(json.dumps(res, default=str))
