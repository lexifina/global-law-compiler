#!/usr/bin/env python3
# proof-id: pf-4ab228547b3f
"""RDZ3-O (19 Dec 2026): PY Ley 6768/2021 art 1 - 30 Senate suplentes shared in proportion to the 45 titular seats
(b: t/45, c: x30), every list with a titular seat guaranteed >= 1 suplente; no rounding and no rule for a total other
than 30 (art 1 c, art 2, Const. art 223). Titular seats by D'Hondt (Codigo Electoral art 258).
(1) min-seat alone (general guaranteed_seats, k symbolic): impossible from 31 lists; the law allows up to 45.
(2) any rounding (floor or ceiling of each share, integer shares exact, >= 1): fewest lists with an impossible
    outcome, its D'Hondt reachability and an explicit certificate; one seat moved from the 2023 result.
(3) the table's own (nearest) rounding: reproduces the statute's 2018 table and the 2023 proclamation; for every outcome
    3*(total-30) = n1 - n2; one seat moved from 2023 gives a total other than 30.
Usage: python3 py_ley_6768.py [--replay]   (--replay re-solves without the memo, seed 1)."""
import sys, os, json
pass  # a local setup line (host or path) is not published
import z3
from wll_z3 import (check_sat, guaranteed_seats, guaranteed_split_explicit, guaranteed_seats_mutations, dhondt_outcome,
                    quota_terms, guaranteed_quota, guaranteed_quota_explicit)

JOB = 'RDZ3-O'; T = 45; S = 30
REPLAY = '--replay' in sys.argv; MEMO = not REPLAY; SEED = 1 if REPLAY else 0
TABLE_2018 = ([17, 13, 6, 3, 2, 2, 1, 1], [11, 9, 4, 2, 1, 1, 1, 1])     # Ley 6768 art 1 table (titulares -> suplentes)
RES_2023 = ([23, 12, 5, 2, 1, 1, 1], [15, 8, 3, 1, 1, 1, 1])             # ANR, ASP, PCN, AEN, PPQ, FG-N, CDN (proclaimed)

def near(ref, moved=1):
    """Outcomes reachable from `ref` by moving `moved` titular seats (to an existing or one new list); K = len(ref)+1."""
    r = sorted(ref, reverse=True) + [0]
    return lambda t: [z3.Sum([z3.If(a >= b, a - b, b - a) for a, b in zip(t, r)]) == 2 * moved] if len(t) == len(r) else [z3.BoolVal(False)]

def nearest_counts(t):
    return [max(1, (2 * S * v + T) // (2 * T)) for v in t]

def law(S=S, minimum=1, tag='base'):
    out = {}
    # (1) min-seat pigeonhole over every number k of lists with a titular seat (1..45)
    out['1_guaranteed_seats'] = guaranteed_seats(S, minimum, 0, 1, T, job=JOB, tag='py6768|' + tag, use_memo=MEMO)
    out['1_explicit_k30_k31'] = [guaranteed_split_explicit(S, k, minimum, job=JOB, tag='py6768|' + tag, use_memo=MEMO)[0] for k in (30, 31)]
    # (2) any rounding: fewest lists with an impossible outcome
    q = guaranteed_quota(T, S, minimum, K=T, seed=SEED, job=JOB, tag='py6768|' + tag, use_memo=MEMO)
    out['2_any_first'] = q
    if q['first'][0] == 'sat':
        w = [int(q['first'][1]['gq_py6768|%s_t__%d' % (tag, i)]) for i in range(T)]; w = [v for v in w if v > 0]
        out['2_any_witness'] = w
        out['2_any_witness_certificate'] = guaranteed_quota_explicit(w, T, S, minimum, seed=SEED, job=JOB, tag='py6768|' + tag, use_memo=MEMO)[0]
        h = z3.IntVector('dh_' + tag, len(w))   # votes proportional to seats: that outcome is the unique D'Hondt result
        out['2_any_witness_dhondt_unique'] = check_sat(dhondt_outcome(w, h, T, strict=True) + [z3.Or([a != b for a, b in zip(h, w)])],
                                                        job=JOB, tag='py6768|dh|' + tag, use_memo=MEMO)[0]
    # (2b) one seat moved from the 2023 result
    r = guaranteed_quota(T, S, minimum, K=len(RES_2023[0]) + 1, extra=near(RES_2023[0]), seed=SEED, job=JOB, tag='py6768|near23|' + tag, use_memo=MEMO)
    out['2b_near2023_any'] = r
    named = [24, 12, 5, 1, 1, 1, 1]   # AEN's second seat to ANR
    out['2b_named_24_12_5_1_1_1_1_certificate'] = guaranteed_quota_explicit(named, T, S, minimum, seed=SEED, job=JOB, tag='py6768|' + tag, use_memo=MEMO)[0]
    out['2b_actual2023_any_certificate'] = guaranteed_quota_explicit(RES_2023[0], T, S, minimum, seed=SEED, job=JOB, tag='py6768|' + tag, use_memo=MEMO)[0]
    # (3) nearest rounding as in the statute's table
    t = z3.IntVector('nr_' + tag, T)
    base = [v >= 0 for v in t] + [z3.Sum(t) == T]
    if S == 30 and minimum == 1:
        # per list (one variable): 3*count(t) - 2*t = e(t), e = +1 if t = 1 mod 3, -1 if t = 2 mod 3, 0 otherwise (t >= 1)
        u = z3.Int('nr1_' + tag); e = z3.If(u % 3 == 1, 1, z3.If(u % 3 == 2, -1, 0))
        out['3_identity_per_list'] = check_sat([u >= 1, u <= T, 3 * quota_terms(u, T, S, minimum, 'nearest') - 2 * u != e],
                                               seed=SEED, job=JOB, tag='py6768|id1|' + tag, use_memo=MEMO)[0]
        # summed over every outcome (linear): sum t = 45 and 3*c_i - 2*t_i = e_i give 3*(sum c - 30) = sum e = n1 - n2
        c = z3.IntVector('nrc_' + tag, T); ev = z3.IntVector('nre_' + tag, T)
        out['3_identity_3(total-30)=n1-n2'] = check_sat(base + [z3.Implies(v >= 1, 3 * a - 2 * v == x) for v, a, x in zip(t, c, ev)]
                                                        + [z3.Implies(v == 0, z3.And(a == 0, x == 0)) for v, a, x in zip(t, c, ev)]
                                                        + [3 * (z3.Sum(c) - 30) != z3.Sum(ev)], seed=SEED, job=JOB, tag='py6768|id|' + tag, use_memo=MEMO)[0]
    out['3_table2018_reproduced'] = nearest_counts(TABLE_2018[0]) == TABLE_2018[1] and sum(TABLE_2018[1]) == S
    out['3_table2018_cert'] = guaranteed_quota_explicit(TABLE_2018[0], T, S, minimum, 'nearest', seed=SEED, job=JOB, tag='py6768|' + tag, use_memo=MEMO)[0]
    out['3_proclaimed2023_reproduced'] = nearest_counts(RES_2023[0]) == RES_2023[1]
    r3 = guaranteed_quota(T, S, minimum, K=len(RES_2023[0]) + 1, extra=near(RES_2023[0]), rounding='nearest', seed=SEED, job=JOB, tag='py6768|near23n|' + tag, use_memo=MEMO)
    out['3_near2023_nearest'] = r3
    for v in ([22, 13, 5, 2, 1, 1, 1], [23, 13, 5, 1, 1, 1, 1], [23, 11, 6, 2, 1, 1, 1]):
        out['3_nearest_total_%s' % '_'.join(map(str, v))] = sum(nearest_counts(v))
    out['3_fewest_lists_nearest'] = guaranteed_quota(T, S, minimum, K=T, rounding='nearest', seed=SEED, job=JOB, tag='py6768|' + tag, use_memo=MEMO)['first']
    return out

if __name__ == '__main__':
    res = {'base': law()}
    # mutations: (a) no minimum: any rounding never impossible; (b) one suplente per titular (S = 45): never impossible;
    # (c) min-seat with 45 suplentes or a cap of 30 lists: never impossible
    res['mut_no_minimum'] = {'2_any_first': guaranteed_quota(T, S, 0, K=T, seed=SEED, job=JOB, tag='py6768|mut0', use_memo=MEMO)['first'][0]}
    res['mut_45_suplentes'] = {'2_any_first': guaranteed_quota(T, 45, 1, K=T, seed=SEED, job=JOB, tag='py6768|mut45', use_memo=MEMO)['first'][0],
                               # nearest with 45: per list the count equals t (1 variable), so the counts sum to 45 for every outcome
                               '3_nearest_per_list_differs': check_sat([z3.Int('m45') >= 1, z3.Int('m45') <= T,
                                    quota_terms(z3.Int('m45'), T, 45, 1, 'nearest') != z3.Int('m45')], seed=SEED, job=JOB, tag='py6768|mut45n', use_memo=MEMO)[0]}
    res['mut_min_seat'] = guaranteed_seats_mutations(S, 1, 0, 1, T, job=JOB, tag='py6768', use_memo=MEMO)
    b = res['base']
    ok = (b['1_guaranteed_seats']['step'] == 'unsat' and b['1_guaranteed_seats']['over'] == 'unsat' and b['1_guaranteed_seats']['within'] == 'unsat'
          and b['1_guaranteed_seats']['first_k'][0] == 'sat' and b['1_explicit_k30_k31'] == ['sat', 'unsat']
          and b['2_any_first']['first'][0] == 'sat' and b['2_any_first'].get('below_first') == 'unsat'
          and b.get('2_any_witness_certificate') == 'unsat' and b.get('2_any_witness_dhondt_unique') == 'unsat'
          and b['2b_named_24_12_5_1_1_1_1_certificate'] == 'unsat' and b['2b_actual2023_any_certificate'] == 'sat'
          and b['3_identity_3(total-30)=n1-n2'] == 'unsat' and b['3_identity_per_list'] == 'unsat' and b['3_table2018_reproduced'] and b['3_table2018_cert'] == 'sat'
          and b['3_proclaimed2023_reproduced'] and b['3_near2023_nearest']['first'][0] == 'sat'
          and res['mut_no_minimum']['2_any_first'] == 'unsat' and res['mut_45_suplentes']['2_any_first'] == 'unsat'
          and res['mut_min_seat']['no_minimum']['first_k'][0] == 'unsat' and res['mut_min_seat']['k_capped']['first_k'][0] == 'unsat')
    res['verdict'] = 'CONFLICT_PROVED' if ok else 'CHECK'
    print(json.dumps(res, default=str, sort_keys=True))
