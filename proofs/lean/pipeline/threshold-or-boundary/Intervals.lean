-- proof-id: pf-f947f33547f5
import Std
namespace Juris
abbrev Band := Int × Int
def hit (p : Band) (x : Int) := p.1 ≤ x ∧ x ≤ p.2
def uncovered (d : Band) (ps : List Band) (x : Int) := hit d x ∧ ∀ p ∈ ps, ¬hit p x

def pivots (d : Band) (ps : List Band) := d.1 :: ps.map (fun p => p.2 + 1)

/-- Accumulate the first possible integer after the last exclusion, never crossing x. -/
theorem left_shift (lo x : Int) (ps : List Band) (h : lo ≤ x) (out : ∀ p ∈ ps, ¬hit p x) :
    ∃ y, lo ≤ y ∧ y ≤ x ∧ (y = lo ∨ ∃ p ∈ ps, y = p.2 + 1) ∧
      ∀ p ∈ ps, ∀ z, y ≤ z → z ≤ x → ¬hit p z := by
  induction ps with
  | nil => exact ⟨lo, (by omega), h, .inl rfl, by simp⟩
  | cons a ps ih =>
    obtain ⟨y,l,u,m,s⟩ := ih (fun p hp => out p (List.mem_cons_of_mem _ hp))
    have e := out a (by simp)
    by_cases below : a.2 < y ∨ x < a.1
    · refine ⟨y,l,u,?_,?_⟩
      · simp only [List.mem_cons]; grind
      · intro p hp z hz uz; rcases List.mem_cons.mp hp with rfl | k
        · unfold hit; omega
        · exact s p k z hz uz
    · unfold hit at e
      refine ⟨a.2 + 1,by omega,by omega,.inr ⟨a,by simp,rfl⟩,?_⟩
      intro p hp z hz uz; rcases List.mem_cons.mp hp with rfl | k
      · unfold hit; omega
      · exact s p k z (by omega) uz

theorem gap_cuts (d : Band) (ps : List Band) :
    (∃ x, uncovered d ps x) ↔ ∃ x ∈ pivots d ps, uncovered d ps x := by
  constructor
  · rintro ⟨x,⟨l,u⟩,out⟩
    obtain ⟨y,h,g,m,s⟩ := left_shift _ _ _ l out
    exact ⟨y,by simp [pivots]; grind,⟨h,Int.le_trans g u⟩,fun p hp => s p hp y (by omega) g⟩
  · rintro ⟨x,_,w⟩; exact ⟨x,w⟩

def miss (p : Band) (x : Int) := decide (p.2 < x ∨ x < p.1)
def gapTest (d : Band) (ps : List Band) :=
  (pivots d ps).any fun x => !miss d x && ps.all (fun p => miss p x)

theorem miss_spec (p : Band) (x : Int) : miss p x = true ↔ ¬hit p x := by
  simp only [miss,decide_eq_true_eq,hit]; omega

theorem gap_verified (d : Band) (ps : List Band) :
    gapTest d ps = true ↔ ∃ x, uncovered d ps x := by
  have mt (x : Int) : miss d x = false ↔ hit d x := by rw [← Bool.not_eq_true, miss_spec]; simp
  rw [gap_cuts]; simp [gapTest, uncovered, miss_spec, mt]

theorem greatest_lower (a : Band) (ps : List Band) :
    ∃ p ∈ a::ps, ∀ q ∈ a::ps, q.1 ≤ p.1 := by
  induction ps generalizing a with
  | nil => exact ⟨a,by simp,by simp⟩
  | cons b ps ih =>
    obtain ⟨p,h,m⟩ := ih b
    by_cases d : a.1 ≤ p.1
    · exact ⟨p,List.mem_cons_of_mem _ h,fun q k => (List.mem_cons.mp k).elim (fun e => e ▸ d) (m q)⟩
    · exact ⟨a,by simp,fun q k => (List.mem_cons.mp k).elim (fun e => by rw [e]; omega)
        (fun n => Int.le_trans (m q n) (by omega))⟩

/-- Includes pairs of a band with itself. Empty lists impose no constraints. -/
theorem helly1 (ps : List Band) :
    (∀ p ∈ ps, ∀ q ∈ ps, ∃ x, hit p x ∧ hit q x) ↔ ∃ x, ∀ p ∈ ps, hit p x := by
  constructor
  · intro h; cases ps with
    | nil => exact ⟨0,by simp⟩
    | cons a ps =>
      obtain ⟨p,hp,m⟩ := greatest_lower a ps
      refine ⟨p.1,fun q hq => ⟨m q hq,?_⟩⟩
      obtain ⟨x,⟨l,_⟩,_,u⟩ := h p hp q hq
      exact Int.le_trans l u
  · rintro ⟨x,h⟩; exact fun p hp q hq => ⟨x,h p hp,h q hq⟩

/-- Three half planes; boxes would still be safe coordinate by coordinate. -/
theorem not_halfplanes :
    (∃ x y : Int, 1 ≤ x ∧ 1 ≤ y) ∧ (∃ x y : Int, 1 ≤ x ∧ x+y ≤ 1) ∧
    (∃ x y : Int, 1 ≤ y ∧ x+y ≤ 1) ∧ ¬∃ x y : Int, 1 ≤ x ∧ 1 ≤ y ∧ x+y ≤ 1 := by
  exact ⟨⟨1,1,by decide⟩,⟨1,0,by decide⟩,⟨0,1,by decide⟩,by rintro ⟨x,y,h⟩;omega⟩
end Juris
