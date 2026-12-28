-- proof-id: pf-c7b1a4d01c3b
/- No law is encoded here. What a claimed conflict between provisions means when a text has several readings: the exact form of a
collision, a finding that holds on every reading, and one that depends on a missing fact. `return_exception` shows that an exception to an
exception is not the same as two exceptions. -/
import Std
/-! Not merged with `GeneralTheorems.lean`: the same definitions stand twice in the formal packages, under the same names, once in
`formal/lean/lawspec/Library.lean` and once in `formal/lean/juris/Juris/Reading.lean`. Lean refuses to load both ("environment already
contains 'Juris.right' from Library"), and the packages are kept as published, so neither file can import the other. -/

namespace Juris

structure Event where
  actor : Nat
  act : Nat
  trigger : Nat
  place : Nat
  day : Int
  unit : Nat
  object : Nat
  deriving DecidableEq

inductive Ground where
  | higher | later | special | express

structure Provision where
  source : Nat
  version : Nat
  start : Int
  stop : Int
  scope : Event → Prop
  condition : Event → Prop
  effect : Bool
  references : List Nat
  exceptions : List (Event → Prop)
  terms : List Nat

structure Reading where
  liveVersion : Nat → Nat → Int → Prop
  binds : Provision → Event → Prop
  interprets : Nat → Event → Prop
  priority : Ground → Provision → Provision → Event → Prop
  appliesOrder : Ground → Event → Prop
  feasible : Event → Prop

def raw (r : Reading) (p : Provision) (e : Event) : Prop :=
  r.feasible e ∧ r.liveVersion p.source p.version e.day ∧ p.start ≤ e.day ∧ e.day ≤ p.stop ∧
  p.scope e ∧ p.condition e ∧ r.binds p e ∧ (∀ t ∈ p.terms, r.interprets t e) ∧
  ¬ ∃ x ∈ p.exceptions, x e

def active (L : List Provision) (r : Reading) (p : Provision) (e : Event) : Prop :=
  p ∈ L ∧ raw r p e ∧ ¬ ∃ other ∈ L, raw r other e ∧ ∃ g, r.appliesOrder g e ∧ r.priority g other p e

def collision (L : List Provision) (r : Reading) : Prop :=
  ∃ e p q, active L r p e ∧ active L r q e ∧ p.effect ≠ q.effect

/-- All pairs must be evaluated on the *same* viable event. -/
theorem join_exact (L : List Provision) (r : Reading) : collision L r ↔
    ∃ e f p q, active L r p e ∧ active L r q f ∧ decide (e = f) = true ∧ p.effect ≠ q.effect := by
  constructor
  · rintro ⟨e,p,q,h,k,d⟩; exact ⟨e,e,p,q,h,k,by simp,d⟩
  · rintro ⟨e,f,p,q,h,k,c,d⟩; have := of_decide_eq_true c; subst f; exact ⟨e,p,q,h,k,d⟩

variable {A : Type}
def robust (ok bad : A → Prop) := (∃ a, ok a) ∧ ∀ a, ok a → bad a
def lead (ok bad : A → Prop) := ∃ a, ok a ∧ bad a

theorem robust_lead {ok bad : A → Prop} (h : robust ok bad) : lead ok bad := by
  obtain ⟨⟨a,s⟩,k⟩ := h; exact ⟨a,s,k a s⟩

/-- This is relative to an independently justified exhaustive list; no empty-list success. -/
theorem finite_readings (rs : List A) (ok bad : A → Prop) (vote : A → Bool)
    (coverage : ∀ a, a ∈ rs ↔ ok a) (cert : ∀ a ∈ rs, vote a = true ↔ bad a) :
    (rs ≠ [] ∧ rs.all vote = true) ↔ robust ok bad := by
  rw [List.all_eq_true]
  constructor
  · rintro ⟨hn,h⟩
    obtain ⟨a,ha⟩ := List.exists_mem_of_ne_nil rs hn
    exact ⟨⟨a,(coverage a).mp ha⟩, fun b hb => (cert b ((coverage b).mpr hb)).mp (h b ((coverage b).mpr hb))⟩
  · rintro ⟨⟨a,ha⟩,h⟩
    have m := (coverage a).mpr ha
    exact ⟨fun e => by simp [e] at m, fun b mb => (cert b mb).mpr (h b ((coverage b).mp mb))⟩

/-- Two worlds with the same extract and opposite outcomes defeat every text-only decider. -/
theorem missing_fact {B : Type} (view : A → B) (bad : A → Prop) (a b : A)
    (same : view a = view b) (yes : bad a) (no : ¬bad b) :
    ¬ ∃ decideText : B → Bool, ∀ x, decideText (view x) = true ↔ bad x := by
  rintro ⟨d,s⟩; apply no; apply (s b).mp; rw [← same]; exact (s a).mpr yes

/-- Union the blockers only when each independently blocks a live base. -/
theorem flat (base : Prop) (xs ys : List Prop) :
    ((base ∧ ¬∃ p ∈ xs, p) ∧ ¬∃ p ∈ ys, p) ↔ (base ∧ ¬∃ p ∈ xs ++ ys, p) := by
  simp only [List.mem_append]; grind

theorem return_exception : (True ∧ ¬(True ∧ ¬True)) ∧ ¬ (True ∧ ¬True ∧ ¬True) := by simp

/-- Different highest ranks cannot both prevail. Ties still need a polarity test. -/
def top (xs : List (Int × Bool)) (r : Int × Bool) := r ∈ xs ∧ ∀ s ∈ xs, s.1 ≤ r.1

theorem tie_criterion (xs : List (Int × Bool)) (a : Int × Bool) (h : top xs a) :
    (∃ u v, top xs u ∧ top xs v ∧ u.2 ≠ v.2) ↔
      ∃ b ∈ xs, b.1 = a.1 ∧ b.2 ≠ a.2 := by
  have eq : ∀ u, top xs u → u.1 = a.1 := fun u hu => Int.le_antisymm (h.2 u hu.1) (hu.2 a h.1)
  constructor
  · rintro ⟨u,v,hu,hv,d⟩
    by_cases e : u.2 = a.2
    · exact ⟨v,hv.1,eq v hv,fun s => d (e.trans s.symm)⟩
    · exact ⟨u,hu.1,eq u hu,e⟩
  · rintro ⟨b,m,e,d⟩
    exact ⟨b,a,⟨m,by rw [e]; exact h.2⟩,h,d⟩
end Juris
