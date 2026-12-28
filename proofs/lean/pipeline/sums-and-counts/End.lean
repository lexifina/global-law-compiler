-- proof-id: pf-d4cc50160ac9
import Std

/-! A finite index set is needed by the checker, not the characterization.
Each clause either pins its result or takes the value (or negated value)
of exactly one other clause. The direction here runs FROM use TO source.
Multiple uses of one source are allowed. -/
namespace Dependency
variable {V : Type}
abbrev Book (V : Type) := V → Bool ⊕ (V × Bool)

def copy (s d : Bool) := if s then !d else d

def rhs (b : Book V) (v : V → Bool) (i : V) :=
  match b i with
  | .inl d => d
  | .inr (j,s) => copy s (v j)

def model (b : Book V) (v : V → Bool) := ∀ i, v i = rhs b v i

def unique (b : Book V) := ∃ v, model b v ∧ ∀ w, model b w → v = w

inductive Ends (b : Book V) : V → Bool → Prop where
  | base {i d} (e : b i = .inl d) : Ends b i d
  | step {i j s d} (e : b i = .inr (j,s)) (p : Ends b j d) : Ends b i (copy s d)

variable {b : Book V} {i : V} {d : Bool}

theorem det (p : Ends b i d) : ∀ {t}, Ends b i t → d = t := by
  induction p with
  | base e =>
    intro t q
    cases q with
    | base f => exact Sum.inl.inj (e.symm.trans f)
    | step f _ => simp [e] at f
  | step e _ ih =>
    intro t q
    cases q with
    | base f => simp [e] at f
    | step f r =>
      have h := Sum.inr.inj (e.symm.trans f)
      cases h
      rw [ih r]

theorem pinned {v : V → Bool} (p : Ends b i d) (m : model b v) : v i = d := by
  induction p with
  | base e => rw [m, rhs, e]
  | step e _ ih => rw [m, rhs, e]; dsimp; rw [ih]

def total (b : Book V) := ∀ i, ∃ d, Ends b i d

theorem determines (h : total b) : unique b := by
  let v i := Classical.choose (h i)
  have P (i : V) : Ends b i (v i) := Classical.choose_spec (h i)
  refine ⟨v, ?_, fun w hw => funext fun i => (pinned (P i) hw).symm⟩
  intro i
  apply det (P i)
  unfold rhs
  cases e : b i with
  | inl d => exact .base e
  | inr z => cases z; exact .step e (P _)

/-- A nonempty region disconnected in both directions and containing no constants. -/
def free (b : Book V) (f : V → Prop) :=
  (∃ i, f i) ∧ (∀ i d, b i = .inl d → ¬ f i) ∧
    ∀ i j s, b i = .inr (j,s) → (f i ↔ f j)

theorem flip {f : V → Prop} (h : free b f) : ¬ unique b := by
  classical
  rintro ⟨v,m,u⟩
  let w i := if f i then !(v i) else v i
  have mw : model b w := by
    intro i
    have e := m i
    unfold rhs at e ⊢
    cases a : b i with
    | inl d => simp [w,h.2.1 i d a]; simpa [a] using e
    | inr z =>
      obtain ⟨j,s⟩ := z
      have r : v i = copy s (v j) := by simpa [a] using e
      by_cases p : f j <;> cases s <;> simp [w, h.2.2 i j _ a, p, r, copy]
  obtain ⟨i,p⟩ := h.1
  have bad := congrFun (u w mw) i
  simp [w,p] at bad

theorem iff_total (b : Book V) : unique b ↔ total b := by
  refine ⟨fun h => ?_, determines⟩
  intro i
  apply Classical.byContradiction
  intro a
  refine flip (f := fun j => ¬ ∃ d, Ends b j d) ⟨⟨i,a⟩,?_,?_⟩ h
  · exact fun _ d e n => n ⟨d,.base e⟩
  · intro k j s e
    apply not_congr
    constructor
    · rintro ⟨_,p⟩
      cases p with
      | base g => simp [e] at g
      | step g t =>
        cases Sum.inr.inj (e.symm.trans g)
        exact ⟨_,t⟩
    · rintro ⟨_,p⟩; exact ⟨_,.step e p⟩

#print axioms det
#print axioms pinned
#print axioms determines
#print axioms flip
#print axioms iff_total
end Dependency

/-! Controls: a clause that only refers to itself is not unique; the same clause with a stated result is. -/
example : ¬ Dependency.unique (fun _ : Fin 1 => .inr (0, false)) :=
  Dependency.flip (f := fun _ => True) ⟨⟨0, trivial⟩, by simp, by simp⟩
example : Dependency.unique (fun _ : Fin 1 => .inl true) := Dependency.determines fun _ => ⟨true, .base rfl⟩
