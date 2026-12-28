-- proof-id: pf-1cc841203345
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

/-- `Robust` is sufficient but not necessary: three countries, each pair joined in one chapter of its own. Deleting any one
chapter leaves a link or a relay, but no pair is joined in two chapters. -/
theorem robust_not_needed : ∃ S : Fin 3 → Fin 3 → Fin 3 → Prop,
    Criterion (List.finRange 3) S 1 0 ∧ ¬ Robust (List.finRange 3) S 1 0 := by
  refine ⟨fun x y c => c ≠ x ∧ c ≠ y, ?_, ?_⟩
  · intro X small x _ y _ ne
    obtain ⟨c, hx, hy⟩ : ∃ c : Fin 3, c ≠ x ∧ c ≠ y := by
      revert x y; decide
    by_cases m : c ∈ X
    · have one : ∀ d ∈ X, d = c := by
        match X, small, m with
        | [_], _, m => intro d hd; rw [List.mem_singleton.1 hd, List.mem_singleton.1 m]
      refine .inr ⟨[c], by simp, by simp, fun z hz => ?_⟩
      rw [List.mem_singleton.1 hz]
      exact ⟨List.mem_finRange c, ⟨hx.symm, y, ⟨ne.symm, hy.symm⟩, fun q => hy (one y q).symm⟩,
        ⟨hy, x, ⟨hx.symm, ne⟩, fun q => hx (one x q).symm⟩⟩
    · exact .inl ⟨ne, c, ⟨hx, hy⟩, m⟩
  · intro h
    have no : ∀ x y : Fin 3, ¬ Stable (fun x y c : Fin 3 => c ≠ x ∧ c ≠ y) 1 x y := by
      rintro x y ⟨ne, l, nd, gt, ok⟩
      match l, nd, gt with
      | a :: b :: _, nd, _ =>
        have ab : a ≠ b := fun e => by simp [e] at nd
        have pa := ok a (by simp)
        have pb := ok b (by simp)
        clear ok gt nd
        simp only [ne_eq, Fin.ext_iff] at *
        omega
    rcases h 0 (List.mem_finRange 0) 1 (List.mem_finRange 1) (by decide) with s | ⟨l, _, gt, ok⟩
    · exact no 0 1 s
    · match l, gt with
      | z :: _, _ => exact no 0 z (ok z (by simp)).2.1

#print axioms robust_not_needed
#print axioms relay_bound
#print axioms exact_criterion
end Macro
