import Std
/- Uniform deletion bounds for a chapter-labelled relation. No symmetry needed.
   Instantiate S x y h by: some locator in h has both x and y marked. -/
namespace Macro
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

theorem exact_criterion (nd : roster.Nodup) :
    TwoSteps roster S t k ↔ Criterion roster S t k := by
  classical
  refine ⟨?_, criterion_suffices roster S t k⟩
  intro ok X small x mx y my ne
  by_cases d : Link S X x y
  · exact Or.inl d
  right
  let P := Via roster (Link S X) x y
  let D := roster.filter (fun z => decide (P z))
  have mem (z) : z ∈ D ↔ P z := by
    simp only [D, List.mem_filter, decide_eq_true_eq]
    exact ⟨And.right, fun h => ⟨h.1, h⟩⟩
  have clean : D.Nodup := List.filter_sublist.nodup nd
  refine ⟨D, clean, ?_, fun z hz => (mem z).mp hz⟩
  have nx : x ∉ D := fun h => ((mem x).mp h).2.1.1 rfl
  have ny : y ∉ D := fun h => ((mem y).mp h).2.2.1 rfl
  apply Nat.lt_of_not_ge
  intro le
  obtain ⟨z, via, notin⟩ := (ok X small D le x mx nx y my ny ne).resolve_left d
  exact notin ((mem z).mpr via)

#print axioms relay_bound
#print axioms exact_criterion
end Macro


open Macro
-- Two-country restriction to observed marked fields, not a claim of treaty status.
-- false=BR true=JP, chapter III only, No loss budget.
def shared (_ _ : Bool) (ch : Nat) := ch = 3
def marked : Many 0 (fun ch : Nat => ch = 3) := ⟨[3],by decide,by decide,by simp⟩
example := survivor marked [] (by decide)
def both : Robust [false,true] shared 0 0 := by
  intro x _ y _ ne; exact Or.inl ⟨ne,marked⟩
example := robust_criterion _ _ _ _ both
example := criterion_suffices _ _ _ _ (robust_criterion _ _ _ _ both)
example := relay_bound _ _ _ _ both
example := exact_criterion [false,true] shared 0 0 (by decide)

