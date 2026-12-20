#!/usr/bin/env python3
# proof-id: pf-59942107bd34
"""RDZ3-N (19 Dec 2026): AT ORF-G s20(1)Z1 six Stiftungsrat seats vs >=1 per Hauptausschuss party.
(1)/(3) quantified over EVERY Hauptausschuss outcome (any nonnegative seats for up to K parties) and every split;
(2) d'Hondt (GOG-NR s30(4), tie-inclusive) over every Hauptausschuss size S (s30(1)) for NR compositions of 183.
Usage: python3 orf_g_20.py [--replay]   (--replay re-solves without the memo)."""
import sys, os, json
pass  # a local setup line (host or path) is not published
import z3
from wll_z3 import check_sat

JOB = 'RDZ3-N'; K = 9; NR = 183
USE_MEMO = '--replay' not in sys.argv
EQUAL7 = [27, 26, 26, 26, 26, 26, 26]          # 183 seats, seven parties
FOURPCT7 = [52, 45, 30, 17, 14, 13, 12]        # 183 seats, seven parties each >= 12 seats (4% band, Klub >= 5)

def dhondt(n, h, S):
    """MODULAR: tie-inclusive d'Hondt outcome h of S seats on concrete sizes n: sum h = S, h >= 0,
    n_i * h_j <= n_j * (h_i + 1) whenever h_j > 0 (linear because n is concrete)."""
    c = [z3.Sum(h) == S] + [x >= 0 for x in h]
    return c + [z3.Implies(h[j] > 0, n[i] * h[j] <= n[j] * (h[i] + 1)) for i in range(len(n)) for j in range(len(n))]

def orf_split(h, x, seats, minimum):
    """ORF-G s20(1)Z1: `seats` members split among parties; every party with a Hauptausschuss seat gets >= minimum."""
    return [z3.Sum(x) == seats] + [v >= 0 for v in x] + [z3.Implies(a >= 1, b >= minimum) for a, b in zip(h, x)]

def represented(h):
    return z3.Sum([z3.If(a >= 1, 1, 0) for a in h])

def law(seats=6, minimum=1, tag='base'):
    h = z3.IntVector('h', K); x = z3.IntVector('x', K); S = z3.Int('S'); out = {}
    dom = [a >= 0 for a in h]
    # (1) every outcome with more represented parties than seats: no split meets both duties
    out['1_no_split_when_over'] = check_sat(dom + [represented(h) > seats] + orf_split(h, x, seats, minimum),
                                            job=JOB, tag=tag + '|1', use_memo=USE_MEMO)[0]
    # (3) every outcome with 1..seats represented parties: an explicit split meets both duties
    first = [z3.And([h[j] < 1 for j in range(i)] + [h[i] >= 1]) for i in range(K)]
    xs = [z3.If(h[i] >= 1, minimum, 0) + z3.If(first[i], seats - minimum * represented(h), 0) for i in range(K)]
    out['3_split_when_within'] = check_sat(dom + [represented(h) >= 1, minimum * represented(h) <= seats,
                                                  z3.Not(z3.And(orf_split(h, xs, seats, minimum)))],
                                           job=JOB, tag=tag + '|3', use_memo=USE_MEMO)[0]
    # (2a) equal seven-party NR: every Hauptausschuss size S >= 7 represents all seven (negation UNSAT)
    h7 = z3.IntVector('g', 7)
    out['2a_equal7_some_unrepresented_S>=7'] = check_sat(dhondt(EQUAL7, h7, S) + [S >= 7, S <= NR, z3.Or([a == 0 for a in h7])],
                                                         job=JOB, tag=tag + '|2a', use_memo=USE_MEMO)[0]
    # (2b) 4%-band seven-party NR: smallest S representing all seven, and every larger S as well
    r = check_sat(dhondt(FOURPCT7, h7, S) + [S >= 1, S <= NR] + [a >= 1 for a in h7], show=[S] + list(h7), minimize=[S],
                  job=JOB, tag=tag + '|2b', use_memo=USE_MEMO)
    out['2b_fourpct7_min_S'] = r
    if r[0] == 'sat':
        smin = int(r[1]['S'])
        out['2b_fourpct7_some_unrepresented_S>=min'] = check_sat(dhondt(FOURPCT7, h7, S) + [S >= smin, S <= NR, z3.Or([a == 0 for a in h7])],
                                                                job=JOB, tag=tag + '|2bb', use_memo=USE_MEMO)[0]
    return out

if __name__ == '__main__':
    res = {'base': law(), 'mut_seven_seats': law(seats=7, tag='mut7'), 'mut_no_minimum': law(minimum=0, tag='mut0')}
    b = res['base']
    res['verdict'] = 'CONFLICT_PROVED' if (b['1_no_split_when_over'] == 'unsat' and b['3_split_when_within'] == 'unsat'
        and b['2a_equal7_some_unrepresented_S>=7'] == 'unsat' and b.get('2b_fourpct7_some_unrepresented_S>=min') == 'unsat'
        and res['mut_seven_seats']['3_split_when_within'] == 'unsat' and res['mut_no_minimum']['1_no_split_when_over'] == 'sat') else 'CHECK'
    print(json.dumps(res, default=str))
