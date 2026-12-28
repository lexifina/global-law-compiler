import FMA
import arrows.Bounds
import roots.Rank
import orders.Link
import orders.Reason
import ladder.Check
import stages.Choice

/-! Premises that can be met. Each theorem below takes a conditional theorem of this package and applies it to
concrete values, so its premises hold together somewhere; where the conclusion could be true for any input, the
values are chosen so that it says something. Nothing here is about a law. glc-prov: method -/

namespace Inhabited

/- Rankings and priority. The chain 0 attacks 1 attacks 2 is `Priority.three`. -/
open Priority

theorem ranked : Ranked three (fun v => v.val) := by unfold Ranked; decide

theorem enough_at : round three 3 2 = round three 7 2 :=
  enough ranked 2 3 7 (by decide) (by decide)

theorem bounded_at : Agrees three (round three 4) ∧ ∀ x, Agrees three x → x = round three 4 :=
  bounded ranked 2 (by decide)

theorem stop_at : Agrees three (round three 4) ∧ ∀ x, Agrees three x → x = round three 4 :=
  stop three 2 restored.2.2

theorem sandwich_at : Below (round three 2) (round three 4) ∧ Below (round three 4) (round three 3) :=
  sandwich bounded_at.1 1

theorem reverses_at : Below (step three (round three 1)) (step three (round three 0)) :=
  reverses three (by intro v h; cases h)

theorem monotoneTwo_at : Below (step three (step three (round three 0))) (step three (step three (round three 1))) :=
  monotoneTwo three (by intro v h; cases h)

theorem reason_at : Reason three (round three 4) (fun v => v.val) := rankedReason ranked bounded_at.1

theorem forced_at {y : Val (Fin 3)} (h : Agrees three y) : y = round three 4 := forced reason_at h

/-- The part {0} is closed under attackers; the two parts are put together from different values. -/
theorem stitch_at : Agrees three (fun v => if (v.val == 0) then true else round three 4 v) := by
  refine stitch (g := three) (s := fun v => v.val == 0) (x := fun _ => true) (y := round three 4) ?_ ?_ ?_ ?_
  · unfold closed; decide
  · unfold ValidOn; decide
  · unfold ValidOn; decide
  · decide

def star : Graph (Fin 3) := fun v => if v.val = 0 then [] else if v.val = 1 then [0] else [0, 1]

theorem ranks_at : Direct star :=
  ranks (score := fun v => 2 - (v.val : Int)) (0 : Fin 3) (by decide) (by decide)

/-- `Direct` is not free: the chain of three does not have it. -/
theorem ranks_needed : ¬ Direct three := by unfold Direct; decide

/- Chains of clauses: 0 is fixed, 1 copies 0, 2 negates 1. -/
open Dependency

def chain : Lines 3 := fun i => if i.val = 0 then .inl true else if i.val = 1 then .inr (0, false) else .inr (1, true)
def loop : Lines 3 := fun i => if i.val = 0 then .inl true else if i.val = 1 then .inr (2, false) else .inr (1, false)

theorem ends_two : Ends chain 2 false := .step (s := true) (d := true) rfl (.step (s := false) (d := true) rfl (.base rfl))
theorem det_at {t : Bool} (h : Ends chain 2 t) : false = t := det ends_two h
theorem down_at : unique chain := down_ok (r := fun i => i.val) (by decide)
theorem total_at : total chain := by
  intro i; match i with
  | 0 => exact ⟨_, .base rfl⟩
  | 1 => exact ⟨_, .step rfl (.base rfl)⟩
  | 2 => exact ⟨_, ends_two⟩
theorem determines_at : unique chain := determines total_at
theorem model_at : model chain (fun i => i.val != 2) := by
  intro i; match i with | 0 | 1 | 2 => rfl
theorem pinned_at : (fun i : Fin 3 => i.val != 2) 2 = false := pinned (v := fun i : Fin 3 => i.val != 2) ends_two model_at
theorem region_at : ¬ unique loop := region_ok (r := fun i => i.val != 0) (by decide)
theorem flip_at : ¬ unique loop := by
  refine flip (f := fun i => i.val ≠ 0) ⟨⟨1, by decide⟩, ?_, ?_⟩
  · intro i d; match i with | 0 | 1 | 2 => simp [loop]
  · intro i j s; match i with
    | 0 => simp [loop]
    | 1 | 2 => simp only [loop]; intro h; injection h with h; injection h with h _; subst h; simp

/-- Cutting the last clause loose keeps the other ends. -/
theorem shorten_at : ∃ t, Ends (fun i : Fin 3 => if i.val = 2 then .inl true else chain i) 2 t :=
  Bounds.shorten (c := chain) (by
    intro i t; match i with
    | 0 | 1 => exact id
    | 2 => intro h; simp at h) ends_two

/-- Two points with an edge one way only: the cut is the point that cannot be left. -/
theorem cut_at : ∃ M : Bool → Prop, M true ∧ ¬ M false ∧ ∀ a b, M a → (a = false ∧ b = true) → M b := by
  refine (Bounds.cut (fun a b : Bool => a = false ∧ b = true) (by decide)).mp ?_
  intro t
  cases t with
  | edge e => exact absurd e.1 (by decide)
  | first e _ => exact absurd e.1 (by decide)

/- Tables of rates. -/
open Schedule

def low : Row := ⟨0, [⟨10, 0, 0, 1, 1, 0⟩]⟩      -- ten for each unit
def high : Row := ⟨5, [⟨10, 0, 0, 1, 1, 7⟩]⟩     -- the same and seven more

theorem valid : Valid low [high] 9 := by unfold Valid Valid; decide
theorem inside_at : low.start < 9 := inside valid
theorem initial_at : select low [high] low.start = low := initial valid
theorem rising_at : bill low.links 2 0 2 ≤ bill low.links 3 0 3 := rising _ _ (by decide) (by decide)
theorem inRow_at : fee (select low [high]) 1 0 ≤ fee (select low [high]) 4 0 := inRow 0 (by decide) rfl

/-- Fees in tens never equal 25: the whole range is excluded by one cut. -/
theorem range_at : AbsentIn low 4 25 1 0 := range_sound [3] 0 (by decide)
theorem range_back : ∃ xs, xs.length = 1 ∧ validCuts low 4 25 xs 0 = true := range_complete (by decide) 1 0 range_at
theorem gap_at : gap (fun n => 2 * n) 0 9 7 4 := by unfold gap; decide
theorem absent_at : ∀ z, 0 ≤ z → z ≤ 9 → (fun n => 2 * n) z ≠ 7 :=
  absent (by intro i j _ h _; exact Nat.mul_le_mul_left 2 h) gap_at
theorem exists_at : ∃ q, gap (fun n => 2 * n) 0 9 7 q := certExists (by decide) absent_at
/-- The value 8 is reached, so no cut excludes it. -/
theorem exact_at : ¬ ∃ q, gap (fun n => 2 * n) 0 9 8 q := fun h =>
  (exactGap (by decide) (by intro i j _ h _; exact Nat.mul_le_mul_left 2 h)).mpr h 4 (by decide) (by decide) rfl

/- Choice among answers. -/
open Choice

theorem slide_at : ∃ y ∈ (0 : Int) :: [3, 8], 0 ≤ y ∧ y ≤ 5 ∧ ∀ e ∈ [(3 : Int), 8], e ≤ 5 → e ≤ y := slide 0 5 [3, 8] (by decide)
theorem preserve_at : [(⟨[1], (3, 8)⟩ : Timed)].map (seen · (some (1, 5))) = [(⟨[1], (3, 8)⟩ : Timed)].map (seen · (some (1, 3))) :=
  preserve _ 1 5 3 (by decide) (by decide)
theorem refusal_at : ∃ qs : List Timed, qs.length ≤ 2 ∧ (∀ p ∈ qs, p ∈ [(⟨[1], (0, 9)⟩ : Timed), ⟨[2], (0, 9)⟩]) ∧
    ∀ a ∈ [1, 2], ∃ p ∈ qs, ¬ a ∈ p.actions :=
  refusal_cover [1, 2] [⟨[1], (0, 9)⟩, ⟨[2], (0, 9)⟩] (by decide)
/-- A shorter signing period inside a longer due period: some reply is outside. -/
theorem distinction_at : ¬ ∀ r, legalMove [1] (0, 9) r → enacted ⟨[1], (0, 4)⟩ ⟨[1], (0, 9)⟩ r = true := by
  rw [distinction ⟨[1], (0, 4)⟩ ⟨[1], (0, 9)⟩ [1] (0, 9) (by
    intro a _ t _ h; obtain ⟨m, l, u⟩ := h; exact ⟨m, l, by simp only [] at u ⊢; omega⟩)]
  intro h
  have := (h 1 (by decide) 7 ⟨by decide, by decide⟩).mpr ⟨by decide, by decide, by decide⟩
  exact absurd this.2.2 (by decide)

/- Formulas and slices. -/
open Compose

def one : Env := ⟨fun _ => 1, fun _ => true⟩
def two : Env := ⟨fun i => if i = 0 then 1 else 2, fun _ => true⟩

theorem agree : Agree one two [0] := by intro i h; simp at h; subst h; exact ⟨rfl, rfl⟩
theorem term_at : Term.eval one (.var 0) = Term.eval two (.var 0) := Term.locality _ _ _ agree
theorem formula_at (c : Nat → Prop) : Formula.sat one c (.cmp (.var 0) (.lit 1)) ↔ Formula.sat two c (.cmp (.var 0) (.lit 1)) :=
  Formula.locality _ _ _ _ agree
/-- Without agreement on the variable used the value does change. -/
theorem term_needed : Term.eval one (.var 1) ≠ Term.eval two (.var 1) := by decide

/-- Dropping a condition on another variable changes nothing, here because the kept one can be met. -/
theorem slice_at (c : Nat → Prop) : (∃ a : Env, ∀ f ∈ [Formula.cmp (.var 0) (.lit 1)] ++ [Formula.cmp (.lit 5) (.var 1)], f.sat a c) :=
  (slice c [.cmp (.var 0) (.lit 1)] [.cmp (.lit 5) (.var 1)] (fun i => i == 0) (by decide) (by decide)
    ⟨⟨fun _ => 5, fun _ => true⟩, by intro f h; simp at h; subst h; simp [Formula.sat, Term.eval]⟩).mpr
    ⟨one, by intro f h; simp at h; subst h; simp [Formula.sat, Term.eval, one]⟩

end Inhabited
