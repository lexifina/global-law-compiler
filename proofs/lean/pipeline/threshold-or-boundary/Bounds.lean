-- proof-id: pf-54c0ba044150
import roots.End

/-! Two readings can certify a whole interval of readings, but only when
both extremes are themselves admissible and the order is appropriate. -/
namespace Bounds
variable {α : Type} {le : α → α → Prop} {x y : α} {P : α → Prop}

def Up (le : α → α → Prop) (p : α → Prop) := ∀ a b, le a b → p a → p b
def Between (le : α → α → Prop) (a b z : α) := le a z ∧ le z b

theorem bounds (r : ∀ a, le a a) (h : le x y) (m : Up le P) :
    ((∀ z, Between le x y z → P z) ↔ P x) ∧
    ((∃ z, Between le x y z ∧ P z) ↔ P y) := by
  constructor
  · exact ⟨fun a => a x ⟨r x,h⟩, fun a z t => m x z t.1 a⟩
  · constructor
    · rintro ⟨z,t,a⟩
      exact m z y t.2 a
    · exact fun a => ⟨y,⟨h,r y⟩,a⟩

abbrev Edges (V : Type) := V → V → Prop
variable {V : Type}

def sub (E F : Edges V) := ∀ i j, E i j → F i j

inductive Trail (E : Edges V) : V → V → Prop where
  | edge {i j} (e : E i j) : Trail E i j
  | first {i j k} (e : E i j) (p : Trail E j k) : Trail E i k

theorem lift (i j : V) : Up sub (fun E => Trail E i j) := by
  intro E F h t
  induction t with
  | edge e => exact .edge (h _ _ e)
  | first e _ ih => exact .first (h _ _ e) ih

theorem cycle : Up sub (fun E : Edges V => ∃ i, Trail E i i) := by
  rintro E F h ⟨i,p⟩; exact ⟨i,lift _ _ _ _ h p⟩

-- A witness of a missing route is a forward closed cut, not a failed search.
theorem cut (E : Edges V) {i j : V} (ne : i ≠ j) :
    (¬ Trail E i j) ↔ ∃ M : V → Prop, M i ∧ ¬ M j ∧ ∀ a b, M a → E a b → M b := by
  constructor
  · intro miss
    refine ⟨fun k => k ≠ j ∧ ¬ Trail E k j,⟨ne,miss⟩,fun h => h.1 rfl,?_⟩
    intro a b ha e
    constructor
    · intro h; subst b; exact ha.2 (.edge e)
    · exact fun t => ha.2 (.first e t)
  · rintro ⟨M,mi,mj,h⟩ p
    suffices hp : ∀ {a b}, Trail E a b → M a → M b from mj (hp p mi)
    intro a b t
    induction t with
    | edge e => exact fun u => h _ _ u e
    | first e _ ih => exact fun u => ih (h _ _ u e)

open Dependency

def ext (b c : Book V) := ∀ i t, b i = .inr t → c i = .inr t

theorem shorten {b c : Book V} (h : ext b c) {i d} (p : Ends c i d) : ∃ t, Ends b i t := by
  induction p with
  | @base i d e =>
    cases a : b i with
    | inl t => exact ⟨t,.base a⟩
    | inr y => simp [h _ _ a] at e
  | @step i j s d e _ ih =>
    cases a : b i with
    | inl t => exact ⟨t,.base a⟩
    | inr y =>
      have z : y = (j,s) := Sum.inr.inj ((h i y a).symm.trans e)
      obtain ⟨t,r⟩ := ih
      exact ⟨_,.step (z ▸ a) r⟩

theorem not_unique : Up ext (fun b : Book V => ¬ unique b) := by
  intro b c h n u
  exact n ((iff_total b).mpr (fun i => by
    obtain ⟨_,p⟩ := (iff_total c).mp u i
    exact shorten h p))

#print axioms bounds
#print axioms lift
#print axioms cycle
#print axioms cut
#print axioms shorten
#print axioms not_unique
end Bounds

/-! Controls: the order condition is needed. A property that holds at both ends of a range can fail inside it. -/
example : (0:Nat) ≠ 1 ∧ (2:Nat) ≠ 1 ∧ ¬ ∀ z, Bounds.Between (· ≤ ·) (0:Nat) 2 z → z ≠ 1 :=
  ⟨by decide, by decide, fun h => h 1 ⟨by decide, by decide⟩ rfl⟩
