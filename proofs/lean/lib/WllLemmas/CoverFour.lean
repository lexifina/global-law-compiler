import WllLemmas.RankMass
namespace WllLemmas
/-- A union bound for weighted blocks with four possibly overlapping sources
of coverage; used by fo1130l027. -/
theorem coverFour {α : Type} (xs : List α) (n a b c d : α → Nat)
    (h : ∀ i ∈ xs, n i ≤ a i + b i + c i + d i) :
    (xs.map n).sum ≤ (xs.map a).sum + (xs.map b).sum + (xs.map c).sum + (xs.map d).sum := by
  let f := fun i => a i + b i + c i + d i
  have e : (xs.map f).sum = (xs.map a).sum + (xs.map b).sum + (xs.map c).sum + (xs.map d).sum := by
    clear h
    induction xs with
    | nil => rfl
    | cons x xs ih =>
      simp only [List.map_cons, List.sum_cons, ih]
      unfold f
      omega
  rw [← e]
  simpa only [Nat.mul_one] using rankMass xs f n 1 1 (by simpa only [Nat.mul_one] using h)
end WllLemmas
