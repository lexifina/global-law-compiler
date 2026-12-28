-- proof-id: pf-52705f0ed4f4
import WllLemmas.BarSum
import WllLemmas.CappedFill
/-!
IMPROVER #19. Act CCIII of 2011 (HU) ss 14, 16: the national-list seats left after the
preferential nationality mandates go only to lists at or above their bar
(14(1) single party list 5 %; 14(2) joint list of two parties 10 %, of more than two 15 %;
16 fb) nationality list holding a preferential mandate: 5 %), all of the same denominator
(valid votes on party and nationality lists). Exact: the qualifying class can be empty on a
poll with votes iff the lists' bars sum to more than 100 %, i.e. more than 20 'units'.
-/
open WllLemmas.BarSum
namespace Improver19

inductive Kind | single | joint2 | joint3 | nat
  deriving DecidableEq

def bar : Kind → Nat
  | .single => 5 | .joint2 => 10 | .joint3 => 15 | .nat => 5
def units : Kind → Nat
  | .single => 1 | .joint2 => 2 | .joint3 => 3 | .nat => 1

theorem bar_eq : ∀ ks : List Kind, (ks.map bar).sum = 5 * (ks.map units).sum
  | [] => rfl
  | k :: ks => by
    have ih := bar_eq ks
    cases k <;> simp only [List.map_cons, List.sum_cons, bar, units] at ih ⊢ <;> omega

theorem units_le : ∀ ks : List Kind, (ks.map units).sum ≤ 3 * ks.length
  | [] => by simp
  | k :: ks => by
    have ih := units_le ks
    cases k <;> simp only [List.map_cons, List.sum_cons, List.length_cons, units] at ih ⊢ <;> omega

/-- Exact over every poll: some vote vector (T > 0) leaves every list below its bar
iff the lists carry more than 20 units. -/
theorem empty_possible_iff (ks : List Kind) :
    (∃ xs : List (Nat × Nat), xs.map Prod.snd = ks.map bar ∧ 0 < votes xs ∧
      ∀ p ∈ xs, fails (votes xs) p) ↔ 20 < (ks.map units).sum := by
  have hpos : ∀ b ∈ ks.map bar, 0 < b := by
    intro b hb; rw [List.mem_map] at hb; obtain ⟨k, _, rfl⟩ := hb; cases k <;> decide
  rw [exists_all_fail_iff _ hpos, bar_eq]; omega

/-- At least 7 lists are needed (each carries at most 3 units). -/
theorem needs_seven (ks : List Kind) (h : ks.length ≤ 6) : ¬ 20 < (ks.map units).sum := by
  have := units_le ks; omega

/-- Exact: some choice of n lists can leave the class empty iff n ≥ 7 (seven joint lists of more than two parties). -/
theorem needs_seven_iff (n : Nat) : (∃ ks : List Kind, ks.length = n ∧ 20 < (ks.map units).sum) ↔ 7 ≤ n := by
  constructor
  · rintro ⟨ks, rfl, h⟩
    have := units_le ks; omega
  · intro h
    refine ⟨List.replicate n .joint3, by simp, ?_⟩
    simp only [List.map_replicate, units]
    rw [List.sum_replicate_nat]; omega

/-- With every list below its bar and any national-list seat left after the preferential mandates
(pref < 93; the law can fill at most 13: one per nationality list, one list per national
self-government, 13 nationalities in Annex 1 of Act CLXXIX of 2011): no completion of 16 gb). -/
theorem no_completion (xs : List (Nat × Nat)) (h : ∀ p ∈ xs, fails (votes xs) p)
    (pref : Nat) (hp : pref < 93) :
    ¬ ∃ a, WllLemmas.CappedFill.fills
      (xs.map fun p => if fails (votes xs) p then 0 else 279) a (93 - pref) := by
  apply WllLemmas.CappedFill.empty_class
  · intro c hc
    rw [List.mem_map] at hc
    obtain ⟨p, hp, rfl⟩ := hc
    rw [if_pos (h p hp)]
  · omega

def rep (n : Nat) (k : Kind) := List.replicate n k
def quota (T : Nat) := T / 93 / 4

-- Minimal pairs on the unit count (each flips exactly at 21 units).
example : 20 < ((rep 21 .single).map units).sum ∧ ¬ 20 < ((rep 20 .single).map units).sum := by decide
example : 20 < ((rep 7 .joint3).map units).sum ∧ ¬ 20 < ((rep 6 .joint3).map units).sum ∧
    ¬ 20 < ((rep 7 .joint2).map units).sum := by decide
example : 20 < ((rep 11 .joint2).map units).sum ∧ ¬ 20 < ((rep 10 .joint2).map units).sum := by decide
example : 20 < ((rep 8 .single ++ rep 13 .nat).map units).sum ∧
    ¬ 20 < ((rep 7 .single ++ rep 13 .nat).map units).sum := by decide

-- Concrete polls (T = 10 017 000, the lead's total).
def lead := List.replicate 21 ((477000 : Nat), 5)
def lead20 := List.replicate 20 ((500850 : Nat), 5)
def j3 := List.replicate 7 ((1431000 : Nat), 15)
def j2 := List.replicate 7 ((1431000 : Nat), 10)
def mixed := List.replicate 8 ((477000 : Nat), 5) ++ List.replicate 13 ((477000 : Nat), 5)

example : votes lead = 10017000 ∧ (∀ p ∈ lead, fails (votes lead) p) := by decide
example : votes lead20 = 10017000 ∧ (∀ p ∈ lead20, ¬ fails (votes lead20) p) := by decide
example : votes j3 = 10017000 ∧ (∀ p ∈ j3, fails (votes j3) p) ∧
    (∀ p ∈ j2, ¬ fails (votes j2) p) := by decide
-- 8 party lists + 13 nationality lists: all below 5 %, each nationality list reaches the
-- preferential quota (26927), so 13 preferential seats and 80 seats with no recipient.
example : (∀ p ∈ mixed, fails (votes mixed) p) ∧ quota (votes mixed) = 26927 ∧
    ((List.replicate 13 (477000 : Nat)).filter (fun v => decide (quota (votes mixed) ≤ v))).length = 13 ∧
    93 - 13 = 80 := by decide

theorem mixed_stuck : ¬ ∃ a, WllLemmas.CappedFill.fills
    (mixed.map fun p => if fails (votes mixed) p then 0 else 279) a (93 - 13) :=
  no_completion mixed (by decide) 13 (by decide)

end Improver19
#print axioms Improver19.empty_possible_iff
#print axioms Improver19.needs_seven
#print axioms Improver19.needs_seven_iff
#print axioms Improver19.no_completion
#print axioms Improver19.mixed_stuck
