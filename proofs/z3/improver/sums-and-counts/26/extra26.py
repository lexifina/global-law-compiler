# proof-id: pf-9d09264bffba

# ===== IMPROVER #26 additions (19 Dec 2026). Replay above unchanged; below, reading attacks. =====
facts_core = facts[:-10]          # facts without the score order (residents 5,6 above all others)
assert len([0 for i in [5,6] for j in range(5)]) == 10
order_res = [v[i] > v[j] for i in [5, 6] for j in range(5)]            # lead's face: two residents on top
order_ngo = [v[i] > v[j] for i in [0, 1] for j in range(2, 7)]         # two NGO candidates on top
order_mix = [v[i] > v[j] for i in [0, 5] for j in [1, 2, 3, 4, 6]]     # one NGO, one resident on top
# §9(1) «O ile osoby, o których mowa w § 8 pkt. 6 nie wskażą lub wskażą mniejszą ilość członków niż wymieniona,
# wówczas wakujące miejsca uzupełnione zostaną ... przez Słuchaczy UTW»: the lead bounds the UTW fill by
# NOMINATIONS (n6 < 3). Broad reading: «członków» = members, so fill covers pkt-6 MEMBERS below 3.
broad9 = [fill >= 0, fill <= 3 - s]
narrow9 = [fill >= 0, fill <= If(n6 < 3, 3 - n6, 0)]
for split in [False, True]:
  duty = returns(split); tag = 'lists' if split else 'pool'
  test('broad9_' + tag + '_res_top', facts_core + order_res + broad9 + duty + composition,
       'sat' if split else 'unsat')
  test('broad9_' + tag + '_ngo_top', facts_core + order_ngo + broad9 + duty + composition, 'sat')
  test('broad9_' + tag + '_mix_top', facts_core + order_mix + broad9 + duty + composition,
       'sat' if split else 'unsat')
  test('narrow9_' + tag + '_ngo_top', facts_core + order_ngo + narrow9 + duty + composition, 'unsat')
# Exact under broad §9, pooled: a lawful return exists iff both of the two highest are pkt-5 candidates.
topNGO = And(*[count([v[k] > v[j] for k in C]) >= 2 for j in S])   # no resident among the two highest
test('broad9_pool_exact_needs_ngo_top', facts_core + broad9 + returns(False) + composition + [Not(topNGO)], 'unsat')
# §17(2) speaks of a «limit» in § 8 pkt 5-6: cap reading (at most 2 / 3) with the total «liczy 13» dropped.
cap = [g <= 2, s + fill <= 3]
test('cap_pool_res_top', facts_core + order_res + narrow9 + returns(False) + cap, 'sat')
# ... but with the total kept, caps force exactly 2 and 3 again:
test('cap_total_pool_res_top', facts_core + order_res + narrow9 + returns(False) + cap
     + [designated + g + s + fill == 13, clubs == 2], 'unsat')
test('broad9_pool_exact_converse', facts_core + broad9 + returns(False) + [topNGO, fill == 3 - s, clubs == 2, Not(And(*composition))], 'unsat')
print('EXTRA DONE')
