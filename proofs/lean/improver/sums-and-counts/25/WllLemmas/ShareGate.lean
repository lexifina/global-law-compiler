-- proof-id: pf-56dc1e5bd378
import WllLemmas.ShareGate
/-! The shared lemmas of `proofs/lean/lib/WllLemmas/ShareGate.lean`, restated; the proofs are there. -/
namespace ShareGateResults
open WllLemmas.ShareGate
open WllLemmas.QuotaFloor

/-- Some poll of n ≥ 1 lists, all votes on lists, leaves every list below num/den iff den < num*n. -/
theorem allFail_reachable_iff (num den n : Nat) (hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes num den vs.sum v)
      ↔ den < num * n := by
  first | exact WllLemmas.ShareGate.allFail_reachable_iff | (apply WllLemmas.ShareGate.allFail_reachable_iff <;> assumption)

theorem seats_zero {α : Type} : ∀ (ps : List (α × Nat)), (∀ e ∈ ps, e.2 = 0) → (ps.map Prod.snd).sum = 0 := by
  first | exact WllLemmas.ShareGate.seats_zero | (apply WllLemmas.ShareGate.seats_zero <;> assumption)

/-- Every recipient fails the gate and S > 0 seats must be used up: no award exists. -/
theorem no_award {α : Type} (gate : α → Prop) (ps : List (α × Nat)) (S : Nat) (hS : 0 < S)
    (hall : ∀ e ∈ ps, ¬ gate e.1) : ¬ Award gate ps S := by
  first | exact WllLemmas.ShareGate.no_award | (apply WllLemmas.ShareGate.no_award <;> assumption)

theorem fst_pad {α : Type} : ∀ rest : List α, (rest.map (fun w => (w, 0))).map Prod.fst = rest := by
  first | exact WllLemmas.ShareGate.fst_pad | (apply WllLemmas.ShareGate.fst_pad <;> assumption)

/-- Mutation guard: if the first recipient passes, all S seats can go to it. -/
theorem award_of_pass {α : Type} (gate : α → Prop) (a : α) (rest : List α) (S : Nat) (h : gate a) :
    Award gate ((a, S) :: rest.map (fun w => (w, 0))) S := by
  first | exact WllLemmas.ShareGate.award_of_pass | (apply WllLemmas.ShareGate.award_of_pass <;> assumption)

end ShareGateResults

#print axioms ShareGateResults.allFail_reachable_iff
#print axioms ShareGateResults.seats_zero
#print axioms ShareGateResults.no_award
#print axioms ShareGateResults.fst_pad
#print axioms ShareGateResults.award_of_pass
