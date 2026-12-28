/-!
WllLemmas.CappedFill (IMPROVER #13). A rule 'the remaining R mandates are distributed among the
qualifying recipients' with a per-recipient cap (list length, gate, maximum) can be carried out iff
R ≤ sum of the caps. Non-qualifying recipients have cap 0, so an empty qualifying class is the case
'sum = 0, R > 0'. Any caps, any R; core Lean only.
-/
namespace WllLemmas.CappedFill

/-- xs gives each recipient at most its cap and uses up exactly R. -/
def fills : List Nat → List Nat → Nat → Prop
  | [], [], R => R = 0
  | c :: cs, x :: xs, R => x ≤ c ∧ x ≤ R ∧ fills cs xs (R - x)
  | _, _, _ => False

theorem fills_iff : ∀ (caps : List Nat) (R : Nat), (∃ xs, fills caps xs R) ↔ R ≤ caps.sum := by
  intro caps
  induction caps with
  | nil =>
    intro R; constructor
    · rintro ⟨xs, h⟩
      cases xs with
      | nil => simp [fills] at h; simp [h]
      | cons x xs => simp [fills] at h
    · intro h; exact ⟨[], by simp [fills] at h ⊢; omega⟩
  | cons c cs ih =>
    intro R; constructor
    · rintro ⟨xs, h⟩
      cases xs with
      | nil => simp [fills] at h
      | cons x xs =>
        simp only [fills] at h
        obtain ⟨h1, h2, h3⟩ := h
        have := (ih (R - x)).1 ⟨xs, h3⟩
        simp only [List.sum_cons]; omega
    · intro h
      simp only [List.sum_cons] at h
      refine ⟨min R c :: Classical.choose ((ih (R - min R c)).2 (by omega)), ?_⟩
      simp only [fills]
      exact ⟨by omega, by omega, Classical.choose_spec ((ih (R - min R c)).2 (by omega))⟩

/-- No qualifying recipient (all caps 0) and something left: the rule cannot be carried out. -/
theorem empty_class (caps : List Nat) (h0 : ∀ c ∈ caps, c = 0) (R : Nat) (hR : 0 < R) :
    ¬ ∃ xs, fills caps xs R := by
  rw [fills_iff]
  have : caps.sum = 0 := by
    induction caps with
    | nil => rfl
    | cons c cs ih =>
      simp only [List.sum_cons, h0 c (List.mem_cons_self ..)]
      simpa using ih (fun d hd => h0 d (List.mem_cons_of_mem _ hd))
  omega

end WllLemmas.CappedFill
