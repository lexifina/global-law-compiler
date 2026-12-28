-- proof-id: pf-29a986e19d1b
/-! A body that starts with no members can never appoint a chair. A step may lose members, make a recommendation (only when
someone is in office) or appoint a batch. After an appointment the number in office must be odd (`odd`) and the council
members must be half of the members other than the chair (`half`); a chair needs a recommendation first. With both rules the
body stays empty for ever (`closed`, `noPanel`). Controls: with either rule alone, or with a recommendation already made,
a full body is reached (`provisional`, `seats`, `earlier`).
The record this came from does not name the provision, so the encoding has not been compared with a text, and no published
error record cites it. -/
-- A batch is its resulting roster. Allow even replacement of every incumbent.
structure S where
  council : Nat
  other : Nat
  chair : Nat
  ready : Bool

def S.n (s : S) := s.council + s.other + s.chair
def zero : S := ⟨0,0,0,false⟩
def Blank (s : S) := s.n = 0 ∧ s.ready = false
inductive Step (odd half : Bool) : S → S → Prop where
  | prepare (s) : Step odd half s s
  | lose (s t : S) (h : t.n ≤ s.n) (keep : t.ready = true → s.ready = true) : Step odd half s t
  | recommend (s : S) (h : 0 < s.n) : Step odd half s {s with ready := true}
  | appoint (s t : S) (cap : t.council + t.other ≤ 10) (c : t.chair ≤ 1)
      (gate : t.chair > s.chair → s.ready = true)
      (a : odd = true → t.n % 2 = 1)
      (b : half = true → 2*t.council = t.council + t.other)
      (keep : t.ready = true → s.ready = true) : Step odd half s t
inductive Path (o h : Bool) (start : S) : S → Prop where
  | nil : Path o h start start
  | add {s t} : Path o h start s → Step o h s t → Path o h start t

theorem closed {s : S} (p : Path true true zero s) : Blank s := by
  induction p with
  | nil => exact ⟨rfl,rfl⟩
  | @add s t p st ih =>
    unfold Blank S.n at ih ⊢
    cases st with
    | prepare => exact ih
    | lose t h keep =>
      unfold S.n at h
      simp [ih.2] at keep; exact ⟨by omega, keep⟩
    | recommend h => unfold S.n at h; omega
    | appoint t _ _ gate a b _ =>
      have hc : t.chair ≤ s.chair := by
        apply Nat.le_of_not_gt; intro k; have z := gate k; simp [ih.2] at z
      specialize a rfl; specialize b rfl; unfold S.n at a; omega

theorem noPanel {s : S} (p : Path true true zero s) : ¬ (s.n ≥ 1 ∨ s.n ≥ 3) := by
  have h := (closed p).1; omega

def full : S := ⟨2,2,1,false⟩
theorem provisional : Path false true zero full := by
  have a : Step false true zero ⟨2,2,0,false⟩ := by
    apply Step.appoint <;> decide
  exact .add (.add (.add .nil a) (.recommend _ (by decide)))
    (by apply Step.appoint <;> decide)
theorem seats : Path true false zero full := by
  have a : Step true false zero ⟨2,1,0,false⟩ := by
    apply Step.appoint <;> decide
  exact .add (.add (.add .nil a) (.recommend _ (by decide)))
    (by apply Step.appoint <;> decide)
theorem earlier : Path true true ⟨0,0,0,true⟩ full := by
  exact .add .nil (by apply Step.appoint <;> decide)
#print axioms closed
#print axioms noPanel
#print axioms provisional
#print axioms seats
#print axioms earlier
