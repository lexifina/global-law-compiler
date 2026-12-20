/- One ordered pair of protected endpoints, with one slot for each OTHER
   possible intermediary. Each leg has its own mask of available labels. -/
namespace Fan
structure Input where
  direct : Nat
  legs : Array (Nat × Nat)
  kept : Nat

def usable (p : Input) (mask : Nat) : Prop :=
  ∃ c : Nat, p.kept.testBit c = true ∧ mask.testBit c = true

def via (p : Input) (z : Nat) : Prop :=
  ∃ h : z < p.legs.size, usable p p.legs[z].1 ∧ usable p p.legs[z].2

def safe (p : Input) (k : Nat) : Prop :=
  ∀ deleted : List Nat, deleted.length ≤ k →
    usable p p.direct ∨ ∃ z, z ∉ deleted ∧ via p z

def openLeg (p : Input) (m : Nat) := (p.kept &&& m) != 0

def candidates (p : Input) := (List.range p.legs.size).filter fun z =>
  let edge := p.legs[z]?.getD (0,0)
  openLeg p edge.1 && openLeg p edge.2

def survives (p : Input) (k : Nat) :=
  openLeg p p.direct || decide (k < (candidates p).length)

private theorem leg (p : Input) (m : Nat) : openLeg p m = true ↔ usable p m := by
  simp only [openLeg, bne_iff_ne, usable]
  constructor
  · intro ne
    apply Classical.byContradiction
    intro absent
    apply ne
    apply Nat.eq_of_testBit_eq
    intro i
    rw [Nat.testBit_and, Nat.zero_testBit, Bool.eq_false_iff]
    exact fun both => absent ⟨i,by simpa using both⟩
  · rintro ⟨c,hk,hm⟩ e
    have h := congrArg (fun n : Nat => n.testBit c) e
    simp [Nat.testBit_and,hk,hm] at h

private theorem membership (p : Input) (z : Nat) : z ∈ candidates p ↔ via p z := by
  simp only [candidates, List.mem_filter, List.mem_range, via]
  constructor
  · rintro ⟨h,b⟩
    exact ⟨h, by simpa [Array.getElem?_eq_getElem h,leg] using b⟩
  · rintro ⟨h,b⟩
    exact ⟨h, by simpa [Array.getElem?_eq_getElem h,leg] using b⟩

theorem exactBudget (p : Input) (k : Nat) : survives p k = true ↔ safe p k := by
  rw [survives, Bool.or_eq_true, leg, decide_eq_true_eq]
  constructor
  · intro ok deleted small
    rcases ok with live | enough
    · exact Or.inl live
    right
    apply Classical.byContradiction
    intro lost
    have sub : candidates p ⊆ deleted := by
      intro z hz
      exact Classical.byContradiction fun no => lost ⟨z,no,(membership p z).mp hz⟩
    have nd : (candidates p).Nodup := List.filter_sublist.nodup List.nodup_range
    exact Nat.not_lt_of_le (Nat.le_trans (nd.length_le_of_subset sub) small) enough
  · intro ok
    by_cases short : (candidates p).length ≤ k
    · rcases ok (candidates p) short with d | ⟨z,miss,hit⟩
      · exact Or.inl d
      · exact False.elim (miss ((membership p z).mpr hit))
    · exact Or.inr (Nat.lt_of_not_ge short)

#print axioms leg
#print axioms membership
#print axioms exactBudget
end Fan
