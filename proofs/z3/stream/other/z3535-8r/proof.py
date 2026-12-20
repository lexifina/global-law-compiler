# proof-id: pf-8c8ebc19b2b1
"""z3535-8r (supersedes z3535-8). FI Työntekijän eläkelaki 395/2006 (TyEL) §87(2) dead revision trigger.
Over EVERY history (integer month indices, arbitrary start, death, survivor-pension end and calendar
year), with EVERY one-off increase (kertakorotus) the act provides. Full-act scan of the held
laki/2006/395 (233 files): kertakorotus is ADDED only in §81(1) and §84 last paragraph (two branches);
§§34, 92, 94, 175 mention it without adding one; §84(3) adds nothing.
Run: PYTHONPATH=<lib/z3> python proof.py [seed]
"""
import sys, json
import z3
import wll_z3 as w

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
M = sys.argv[2:]  # mutant names, for the mutation test

I = z3.Int
s, d, e, t, Y, src, obj, basis = (I(n) for n in ['s', 'd', 'e', 't', 'Y', 'src', 'obj', 'basis'])
S81, S84_3, S84A, S84B = 81, 843, 8461, 8462       # source of the increase
DIS, SURV = 0, 1                                    # object the increase is added to
ACTUAL, NOTIONAL = 0, 1                             # §84(1) pension received vs §84(2) notional pension

def disInPayment(m):
    # §84(1) basis 'edunjättäjän kuollessaan saaman ... täyden työkyvyttömyyseläkkeen': received pension.
    # §113(1) 'Eläkettä maksetaan sen kalenterikuukauden loppuun, jonka aikana oikeus eläkkeen saamiseen
    # on lakannut': the worker's own pension is paid to the end of the month of death (right ends at death).
    # §84(2) notional pension ('olisi saanut') is never in payment.
    if 'M1' in M:                                    # M1: worker's pension paid past the death month
        return z3.And(basis == ACTUAL, s <= m)
    return z3.And(basis == ACTUAL, s <= m, m <= d)

def survInPayment(m):
    # §58 'Perhe-eläkettä maksetaan edunjättäjän kuolemaa seuraavan kuukauden alusta.'
    return z3.And(d + 1 <= m, m <= e)

rules = [
    ('domain', z3.And(s >= 0, d >= 0, e >= d + 1, z3.Or(basis == ACTUAL, basis == NOTIONAL),
                      z3.Or(obj == DIS, obj == SURV),
                      z3.Implies(basis == ACTUAL, s <= d),  # died while on the received pension
                      # exhaustive full-act scan: every kertakorotus addition has one of these sources
                      z3.Or(src == S81, src == S84_3, src == S84A, src == S84B))),
    # §81(1) 'Työntekijän työkyvyttömyyseläkkeeseen lisätään kertakorotus sen kalenterivuoden alusta,
    # johon mennessä eläkkeen alkamisesta on kulunut viisi kalenterivuotta.'
    ('s81', z3.Implies(src == S81, z3.And(obj == DIS, t == 12 * Y, 12 * Y >= 12 * (s / 12) + 60,
                                          disInPayment(t)))),
    # §84(3) 'Perhe-eläkkeen perusteessa ei oteta huomioon 92–94 §:n mukaista edunjättäjän eläkkeen
    # vähennystä.' No increase is added under it.
    ('s84_3', z3.Implies(src == S84_3, z3.BoolVal('M3' in M))),
    # §84 last para, first branch: 'Jos edunjättäjä oli kuollessaan työkyvyttömyyseläkkeellä, johon ei
    # sisältynyt 81 §:ssä tarkoitettua kertakorotusta, maksussa olevaan perhe-eläkkeeseen lisätään
    # kertakorotus sen kalenterivuoden alusta ...'
    ('s84_last_a', z3.Implies(src == S84A, z3.And(obj == (DIS if 'M2' in M else SURV), basis == ACTUAL,
                                                  t == 12 * Y, survInPayment(t)))),
    # second branch: 'Jos edunjättäjä ei ollut kuollessaan eläkkeellä, kertakorotus lisätään maksussa
    # olevaan perhe-eläkkeeseen sen kalenterivuoden alusta ...'
    ('s84_last_b', z3.Implies(src == S84B, z3.And(obj == (DIS if 'M2' in M else SURV), basis == NOTIONAL,
                                                  t == 12 * Y, survInPayment(t)))),
]

# §87(2) 'Perhe-eläkkeen määrä tarkistetaan myös, kun perhe-eläkkeen perusteena olevaan
# työkyvyttömyyseläkkeeseen lisätään 84 §:n 3 momentin mukaisesti kertakorotus. Tällöin perhe-eläke
# tarkistetaan samasta ajankohdasta kuin kertakorotus lisätään.' A revision of a survivor pension in
# payment at the time of the addition.
trigger = [('object_disability', obj == DIS), ('survivor_in_payment', survInPayment(t))]
cited = [('cited_84_3', src == S84_3)]
last = [('cited_84_last', z3.Or(src == S84A, src == S84B))]

def run(label, tracked):
    res, info = w.satisfiable_with_core(tracked, seed)
    key = w.formula_key([f for _, f in tracked], label)
    if not M and w.memo_get(key) is None:   # MEMOIZE: store the unmutated results once
        w.memo_put(key, res, info, 0, 'RDLN-I z3535-8r')
    print(json.dumps({'query': label, 'result': res, 'detail': info, 'key': key[:16]}, ensure_ascii=False))
    return res

out = {}
out['Q1_as_written'] = run('Q1 §87(2) as written (cited §84(3))', rules + trigger + cited)
out['Q2_any_source'] = run('Q2 reference deleted: any increase the act adds', rules + trigger)
out['Q3_reference_to_last'] = run('Q3 reference repaired to §84 last para only', rules + trigger + last)
# liveness controls: each addition rule fires on some history; survivor-pension increases do occur
out['L81'] = run('L81 §81 increase happens', rules + [('pick', src == S81)])
out['L84a'] = run('L84a §84 last para (a) happens', rules + [('pick', src == S84A)])
out['L84b'] = run('L84b §84 last para (b) happens', rules + [('pick', src == S84B)])
out['L_surv_revision'] = run('L revision with object survivor pension, source §84 last para',
                             rules + [('obj', obj == SURV), trigger[1]] + last)
print(json.dumps({'mutants': M, 'summary': out}))
expect = {'Q1_as_written': 'unsat', 'Q2_any_source': 'unsat', 'Q3_reference_to_last': 'unsat',
          'L81': 'sat', 'L84a': 'sat', 'L84b': 'sat', 'L_surv_revision': 'sat'}
sys.exit(0 if out == expect else 3)
