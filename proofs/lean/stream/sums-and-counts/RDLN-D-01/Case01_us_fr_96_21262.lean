-- proof-id: pf-485e74aeee8c
import WllLemmas.Sums
/-!
RDLN-D case 01 (verify-sums). United States, Federal Register 61 FR 43160 (21 Aug 1996), FCC,
"Open Video Systems", doc. 96-21262, paperwork burden statement (preamble).
Held: p:027v9pq21 (nat2/us-fr-r1 1996/96-21262#pre), text sha256 0df913e4616e9ec9d34fd9b3f7d69ad4590bf35ce079baaeb5715f416c08751c.
Official: https://www.govinfo.gov/content/pkg/FR-1996-08-21/html/96-21262.htm (same words; no FR correction listed).
-/
namespace RDLND.Case01
open WllLemmas.Sums
-- "Burden to television stations to make notifications: .5 hours per notification; therefore 1200 x .5=600 hours."
def item1 : Nat := 1200 * 5 / 10
-- "Burden to programming providers to make notifications: .5 hours per notification; therefore 100 x .5 hours=50 hours."
def item2 : Nat := 100 * 5 / 10
-- "Burden for OVS operator to make notifications ... 1 hour per notification x 1100 occurrences=1100 hours."
def item3 : Nat := 1 * 1100
-- "Total burden for all respondents: 600+150+100=1750 hours."
def statedTotal : Nat := 1750
def writtenAddends : List Nat := [600, 150, 100]

/-- The written addition is false: 600+150+100 is not 1750. -/
theorem written_sum_wrong : writtenAddends.sum ≠ statedTotal :=
  total_ne_sum statedTotal writtenAddends (by decide)
/-- The gap is 900 hours (1750 stated, 850 added). -/
theorem gap_900 : gap statedTotal writtenAddends = 900 := by decide
/-- The paragraph's own three computed burdens (600, 50, 1100) do make 1750, so the total stands and the written addends are wrong. -/
theorem own_items_make_total : [item1, item2, item3].sum = statedTotal ∧ [item1, item2, item3] = [600, 50, 1100] := by decide
theorem conflict : writtenAddends.sum ≠ statedTotal ∧ [item1, item2, item3].sum = statedTotal ∧ [item1, item2, item3] ≠ writtenAddends :=
  ⟨written_sum_wrong, own_items_make_total.1, by decide⟩
/-- Exact: a stated total agrees with the written addends iff it is 850 (the control figure). -/
theorem total_iff (T : Nat) : writtenAddends.sum = T ↔ T = 850 := eq_comm
end RDLND.Case01
#print axioms RDLND.Case01.conflict
#print axioms WllLemmas.Sums.total_ne_sum
#print axioms WllLemmas.Sums.overflow_of_minimums
#print axioms RDLND.Case01.total_iff
