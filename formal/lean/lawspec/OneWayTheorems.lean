import PathTheorems

/-! glc-prov: method. Converses, and small examples where there is none, for the results of this package that were
proved in one direction. Nothing here is about a law. -/
open Juris
namespace Extra

/-- `liftVote` with its converse: the printed answer is right exactly when the computed one is. -/
theorem liftVote_iff (v b : Bool) (P : Prop) : (some v = some b ↔ (b = true ↔ P)) ↔ (v = true ↔ P) := by
  cases v <;> cases b <;> simp

/-- `nineOrdered` needs an interval that is not empty: the empty one lies inside every other, and the check refuses it. -/
theorem ordered_needed : vote [9,1,0,5,5] = some false ∧ ∀ x : Int, hit (1,0) x → hit (5,5) x :=
  ⟨by decide,fun x h => by unfold hit at h; omega⟩

/-- `positive` has no converse for a given list of steps: the walk is there and the steps offered do not follow it. -/
theorem steps_needed : Walk [(1,2)] 1 2 ∧ ¬ witness 0 1 2 [(1,2)] [] [] true :=
  ⟨.more (.head _) (.stay 2),by simp [witness,endCert,steps]⟩

/-- `positive` with its converse: a walk or a loop exists exactly when some list of steps is accepted. -/
theorem positive_iff (m i j : Int) (es : Links) (live : List Int) :
    (∃ ks, witness m i j es ks live true) ↔
    (m = 0 ∧ ∃ ks, steps es.toArray j i ks = true ∧ j ∉ live) ∨
    (m = 1 ∧ live = [] ∧ (i,j) ∈ es ∧ ∃ ks, steps es.toArray i j ks = true) := by
  unfold witness
  by_cases h : m = 0
  · subst h; simp [endCert,absent_spec]
  · simp [h,cycleCert]

/-- `routeSound` has no converse: the format asks for as many steps as links, so a walk that is shorter than the list of
links has no accepted entry. A refusal is therefore no evidence that there is no walk. -/
theorem route_no_converse : Walk [(1,2),(5,6)] 1 2 ∧
    ∀ a b : Int, vote [12,0,1,2,2,1,2,5,6,a,b] ≠ some true := by
  refine ⟨.more (.head _) (.stay 2),fun a b h => ?_⟩
  rw [twelve] at h
  obtain ⟨_,_,es,flat,_,_,_,w⟩ := h
  have e : es = [(1,2),(5,6)] := by
    have := (unique _ es).mpr flat; have k : edges ([1,2,5,6,a,b].take (2*(2:Int).toNat)) = some [(1,2),(5,6)] := rfl
    rw [k] at this; exact (Option.some.inj this).symm
  subst e
  have w : endCert [(1,2),(5,6)] 1 2 [a.toNat,b.toNat] [] = true := (by simpa [witness] using w : true = _).symm
  simp only [endCert,Bool.and_eq_true] at w
  have k := w.1
  rcases h1 : a.toNat with _|_|n <;> rcases h2 : b.toNat with _|_|l <;> simp [steps,h1,h2] at k
end Extra
