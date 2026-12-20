import Permit
import MaskProof
namespace RuleSpan

theorem exactPermit (xs : List Piece) (allowed : List Nat) (v b n : Nat) :
    plan xs allowed v b ⊆ allowed ∧
    ((∃ cuts : List Nat, cuts ⊆ allowed ∧ cuts.length ≤ n ∧
       rejected (invalidate xs cuts) v b = none) ↔
      (plan xs allowed v b).length ≤ n ∧
       rejected (invalidate xs (plan xs allowed v b)) v b = none) := by
  have auth : plan xs allowed v b ⊆ allowed := by
    intro i hi
    obtain ⟨_,_,e⟩ := List.mem_filterMap.mp hi
    exact List.mem_of_find?_eq_some e
  refine ⟨auth, ?_, fun h => ⟨_,auth,h⟩⟩
  rintro ⟨cuts,sub,small,good⟩
  have bound := ((mask09 xs v b n).mp ⟨cuts,small,good⟩).1
  constructor
  · rw [dropPositive,List.length_map] at bound
    exact Nat.le_trans (List.length_filterMap_le _ _) bound
  · apply (mask07 xs _ v b).mpr
    intro h mem bad
    obtain ⟨i,mi,ei⟩ := List.mem_filterMap.mp ((mask07 xs cuts v b).mp good h mem bad)
    obtain ⟨_,lo,hi⟩ := (span07 xs i h).mp ei
    have pos : h.positive = true := decide_eq_true (Nat.lt_of_le_of_lt lo hi)
    let p := fun j => decide (atByte xs j = some h)
    cases f : allowed.find? p with
    | none =>
      have no := List.find?_eq_none.mp f i (sub mi)
      simp [p,ei] at no
    | some j =>
      have yes : p j = true := List.find?_some f
      apply List.mem_filterMap.mpr
      exact ⟨j,List.mem_filterMap.mpr ⟨h,List.mem_filter.mpr ⟨mem,by simp [pos,bad]⟩,f⟩,
        of_decide_eq_true yes⟩
end RuleSpan
#print axioms RuleSpan.exactPermit
