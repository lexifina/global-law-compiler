import Std
/- Uniform deletion bounds for a chapter-labelled relation. No symmetry needed.
   Instantiate S x y h by: some locator in h has both x and y marked. -/
namespace Repair39
variable {Country Chapter : Type} (roster : List Country)
  (S : Country → Country → Chapter → Prop) (t k : Nat)

def Many {α : Type} (n : Nat) (P : α → Prop) : Prop :=
  ∃ l : List α, l.Nodup ∧ n < l.length ∧ ∀ x ∈ l, P x

theorem survivor {α : Type} {n : Nat} {P : α → Prop}
    (h : Many n P) (X : List α) (small : X.length ≤ n) : ∃ x, P x ∧ x ∉ X := by
  obtain ⟨l, nd, gt, ok⟩ := h
  apply Classical.byContradiction
  intro bad
  have sub : l ⊆ X := by
    intro x hx
    exact Classical.byContradiction (fun hn => bad ⟨x, ok x hx, hn⟩)
  exact Nat.not_lt_of_le (Nat.le_trans (nd.length_le_of_subset sub) small) gt

def Link (X : List Chapter) (x y : Country) :=
  x ≠ y ∧ ∃ c, S x y c ∧ c ∉ X

def Stable (x y : Country) := x ≠ y ∧ Many t (S x y)

def Via (L : Country → Country → Prop) (x y z : Country) :=
  z ∈ roster ∧ L x z ∧ L z y

def Robust : Prop :=
  ∀ x ∈ roster, ∀ y ∈ roster, x ≠ y →
    Stable S t x y ∨ Many k (Via roster (Stable S t) x y)

def Criterion : Prop :=
  ∀ X : List Chapter, X.length ≤ t → ∀ x ∈ roster, ∀ y ∈ roster, x ≠ y →
    Link S X x y ∨ Many k (Via roster (Link S X) x y)

def TwoSteps : Prop :=
  ∀ X : List Chapter, X.length ≤ t → ∀ D : List Country, D.length ≤ k →
    ∀ x ∈ roster, x ∉ D → ∀ y ∈ roster, y ∉ D → x ≠ y →
    Link S X x y ∨ ∃ z, Via roster (Link S X) x y z ∧ z ∉ D

theorem robust_criterion (h : Robust roster S t k) : Criterion roster S t k := by
  intro X small x hx y hy ne
  have keeps : ∀ {a b}, Stable S t a b → Link S X a b := by
    intro a b hst
    exact ⟨hst.1, survivor hst.2 X small⟩
  rcases h x hx y hy ne with d | ⟨l, nd, gt, vl⟩
  · exact .inl (keeps d)
  · right
    refine ⟨l, nd, gt, ?_⟩
    intro z hz
    obtain ⟨mem, p, q⟩ := vl z hz
    exact ⟨mem, keeps p, keeps q⟩

theorem criterion_suffices (h : Criterion roster S t k) : TwoSteps roster S t k := by
  intro X hx D hd x mx _ y my _ ne
  exact (h X hx x mx y my ne).imp_right (fun m => survivor m D hd)

theorem relay_bound (h : Robust roster S t k) : TwoSteps roster S t k :=
  criterion_suffices roster S t k (robust_criterion roster S t k h)

private theorem support : ∃ R : List Country, R.Nodup ∧ ∀ z, z ∈ R ↔ z ∈ roster := by
    classical
    induction roster with
    | nil => exact ⟨[], by simp, by simp⟩
    | cons x xs ih =>
      obtain ⟨ys, uniq, same⟩ := ih
      by_cases present : x ∈ ys
      · refine ⟨ys, uniq, fun z => ?_⟩
        simp only [List.mem_cons, ← same]
        exact ⟨Or.inr, fun h => h.elim (fun e => by rw [e]; exact present) id⟩
      · exact ⟨x :: ys, List.nodup_cons.mpr ⟨present, uniq⟩, by intro z; simp only [List.mem_cons, same]⟩
theorem exact_any :
    TwoSteps roster S t k ↔ Criterion roster S t k := by
  classical
  refine ⟨?_, criterion_suffices roster S t k⟩
  intro ok X small x mx y my ne
  by_cases d : Link S X x y
  · exact Or.inl d
  right
  let P := Via roster (Link S X) x y
  obtain ⟨R, nr, eq⟩ := support roster
  let D := R.filter (fun z => decide (P z))
  have mem (z) : z ∈ D ↔ P z := by
    simp only [D, List.mem_filter, eq, decide_eq_true_eq]
    exact ⟨And.right, fun h => ⟨h.1, h⟩⟩
  have clean : D.Nodup := List.filter_sublist.nodup nr
  refine ⟨D, clean, ?_, fun z hz => (mem z).mp hz⟩
  have nx : x ∉ D := fun h => ((mem x).mp h).2.1.1 rfl
  have ny : y ∉ D := fun h => ((mem y).mp h).2.2.1 rfl
  apply Nat.lt_of_not_ge
  intro le
  obtain ⟨z, via, notin⟩ := (ok X small D le x mx nx y my ny ne).resolve_left d
  exact notin ((mem z).mpr via)


#print axioms exact_any
end Repair39
namespace Repair39
def majority (votes total : Nat) (strict : Bool) :=
 if strict then decide (votes ≥ total/2 + 1) else decide (votes ≥ (total+1)/2)
theorem majority_any (v t : Nat) (s : Bool) :
 majority v t s = true ↔ (if s then v > t-v else v ≥ t-v) := by
 cases s <;> simp [majority] <;> omega
#print axioms majority_any
-- Concrete omitted inputs not covered by the two prior domains.
example : ¬ ([0,0] : List Nat).Nodup := by simp
example : ¬ ((1 : Nat) ≤ 0) := by decide
end Repair39
