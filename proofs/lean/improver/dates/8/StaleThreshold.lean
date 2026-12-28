-- proof-id: pf-8cbe233ffc58
import WllLemmas.StaleThreshold
/-! The shared lemmas of `proofs/lean/lib/WllLemmas/StaleThreshold.lean`, restated; the proofs are there. -/
namespace StaleThresholdResults
open WllLemmas.StaleThreshold

theorem open_iff (M E a : Nat) : openAt M E a ↔ E ≤ a ∧ a < M := by
  first | exact WllLemmas.StaleThreshold.open_iff | (apply WllLemmas.StaleThreshold.open_iff <;> assumption)

/-- dead for every age exactly when the majority age is at or below the route's age -/
theorem dead_iff (M E : Nat) : (∀ a, ¬ openAt M E a) ↔ M ≤ E := by
  first | exact WllLemmas.StaleThreshold.dead_iff | (apply WllLemmas.StaleThreshold.dead_iff <;> assumption)

/-- the youngest person served when the route is live -/
theorem open_witness (M E : Nat) (h : E < M) : openAt M E E := by
  first | exact WllLemmas.StaleThreshold.open_witness | (apply WllLemmas.StaleThreshold.open_witness <;> assumption)

/-- lowering the majority from M to M' (E unchanged) kills a live route iff M' ≤ E < M -/
theorem killed_by_lowering (M M' E : Nat) (hlive : E < M) (hdead : M' ≤ E) :
    (∃ a, openAt M E a) ∧ ∀ a, ¬ openAt M' E a := by
  first | exact WllLemmas.StaleThreshold.killed_by_lowering | (apply WllLemmas.StaleThreshold.killed_by_lowering <;> assumption)

/-- exact: the change from M to M' kills a live route iff M' ≤ E < M -/
theorem killed_iff (M M' E : Nat) : ((∃ a, openAt M E a) ∧ ∀ a, ¬ openAt M' E a) ↔ M' ≤ E ∧ E < M := by
  first | exact WllLemmas.StaleThreshold.killed_iff | (apply WllLemmas.StaleThreshold.killed_iff <;> assumption)

/-- "a provision in force that applies to no one" at some version, for any status map:
    it holds exactly at the versions where the route is dead and the status says in force -/
theorem defect_iff {V : Type} (inForce : V → Prop) (M E : V → Nat) :
    (∃ v, inForce v ∧ ∀ a, ¬ openAt (M v) (E v) a) ↔ ∃ v, inForce v ∧ M v ≤ E v := by
  first | exact WllLemmas.StaleThreshold.defect_iff | (apply WllLemmas.StaleThreshold.defect_iff <;> assumption)

end StaleThresholdResults

#print axioms StaleThresholdResults.open_iff
#print axioms StaleThresholdResults.dead_iff
#print axioms StaleThresholdResults.open_witness
#print axioms StaleThresholdResults.killed_by_lowering
#print axioms StaleThresholdResults.killed_iff
#print axioms StaleThresholdResults.defect_iff
