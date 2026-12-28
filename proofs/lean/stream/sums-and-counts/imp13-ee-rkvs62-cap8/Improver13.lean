-- proof-id: pf-8cd618c48778
import WllLemmas.CappedFill
import WllLemmas.QuotaFloor
/-!
IMPROVER #13 (19 Dec 2026). Estonia, Riigikogu valimise seadus § 62(2)-(8) (held text, version
RT I 24.05.2024, 10; amendment history 2002-2026 checked by the lead). Lead
lns-fo0530l08-190620-ee-rkvs62: § 62(4) orders the mandates left after the district stage to be
distributed among the parties with at least 5 % nationwide; on one constructed poll (21 parties,
12 independents) that class is empty.

This version replaces the single poll with an exact condition over every poll:
* complete_iff: a lawful completion of (4) under (8) ('Erakond ei või saada rohkem mandaate, kui on
  tema nimekirjas kandidaate') exists iff the remaining mandates R do not exceed the spare list
  capacity of the parties at or above the gate; (7) makes every remaining list candidate usable.
* two faces: the empty eligible class (the lead) and a short eligible list (sibling (8)).
* the gate's denominator: counting only party votes, the class can be empty only with at least
  21 parties (pigeonhole), so the lead's 21 is the minimum; counting all votes, one party is enough.
* boundary: exactly 5 % passes ('vähemalt'), one vote less does not.
Core Lean only, no sorry.
-/
namespace Improver13

/-- 'vähemalt 5 protsenti häältest' of a national total T: 100 v ≥ 5 T, i.e. T ≤ 20 v. -/
def gate (T v : Nat) : Bool := decide (T ≤ 20 * v)

structure Party where
  votes : Nat      -- votes for its candidates nationwide
  listLen : Nat    -- candidates on its list ((8))
  district : Nat   -- mandates it already holds after the district stage ((2),(3))
  deriving Repr

/-- Compensation mandates the party may still take: (4) gate, (8) cap, (7) no personal floor. -/
def cap (T : Nat) (p : Party) : Nat := if gate T p.votes then p.listLen - p.district else 0

def spare (T : Nat) : List Party → Nat
  | [] => 0
  | p :: ps => cap T p + spare T ps

/-- xs assigns compensation mandates to the parties in order and uses up exactly R. -/
def completes (T : Nat) : List Party → List Nat → Nat → Prop
  | [], [], R => R = 0
  | p :: ps, x :: xs, R => x ≤ cap T p ∧ x ≤ R ∧ completes T ps xs (R - x)
  | _, _, _ => False

/-- The Estonian completion is the shared "fill up to each cap" problem on the parties' caps. -/
theorem completes_iff_fills (T : Nat) : ∀ (ps : List Party) (xs : List Nat) (R : Nat),
    completes T ps xs R ↔ WllLemmas.CappedFill.fills (ps.map (cap T)) xs R
  | [], [], _ | [], _ :: _, _ | _ :: _, [], _ => Iff.rfl
  | _ :: ps, x :: _, R => and_congr_right fun _ => and_congr_right fun _ => completes_iff_fills T ps _ (R - x)

theorem spare_eq (T : Nat) : ∀ ps : List Party, spare T ps = (ps.map (cap T)).sum
  | [] => rfl
  | p :: ps => by rw [spare, spare_eq T ps, List.map_cons, List.sum_cons]

theorem complete_iff (T : Nat) (ps : List Party) (R : Nat) :
    (∃ xs, completes T ps xs R) ↔ R ≤ spare T ps := by
  simp only [completes_iff_fills, WllLemmas.CappedFill.fills_iff, spare_eq]

/-- Face 1 (the lead): no party at the gate, so no completion for any R > 0. -/
theorem empty_class (T : Nat) (ps : List Party) (none : ∀ p ∈ ps, gate T p.votes = false)
    (R : Nat) (hR : 0 < R) : ¬ ∃ xs, completes T ps xs R := by
  simp only [completes_iff_fills]
  refine WllLemmas.CappedFill.empty_class _ (fun c hc => ?_) R hR
  obtain ⟨p, hp, rfl⟩ := List.mem_map.1 hc
  simp [cap, none p hp]

/-- Face 2 (sibling (8)): a party passes the gate but its list is short. 1000 valid votes;
A has 100 (10 %), 12 candidates, 2 district mandates; B has 30 (3 %), 125 candidates.
Mandates left: 50. Spare capacity 10, so no lawful completion although the class is not empty. -/
def A : Party := ⟨100, 12, 2⟩
def B : Party := ⟨30, 125, 0⟩
theorem short_list : gate 1000 A.votes = true ∧ spare 1000 [A, B] = 10 ∧
    ¬ ∃ xs, completes 1000 [A, B] xs 50 := by
  refine ⟨by decide, by decide, ?_⟩
  rw [complete_iff]; decide
/-- Minimal pair: the same poll with 10 mandates left completes. -/
theorem short_list_pair : ∃ xs, completes 1000 [A, B] xs 10 := by
  rw [complete_iff]; decide

/-- Face 2 on the lead's own poll (12 districts of 9 or 8 seats, 2520 + 30 valid papers each, one
independent with 420, 20 parties with 100, party A with 130 instead of 100; every list has the 12
candidates the lead gave it). National valid votes 30600 (party votes only: 25560). A passes the
gate under both readings, wins no district mandate, and 89 mandates are left. -/
def A' : Party := ⟨1560, 12, 0⟩
def other : Party := ⟨1200, 12, 0⟩
def poll (lenA : Nat) : List Party := ⟨1560, lenA, 0⟩ :: List.replicate 20 other
theorem lead_poll_district : 9 * 420 ≥ 2550 ∧ 8 * 420 ≥ 2550 ∧   -- independent reaches each quota
    4 * 9 * 130 < 3 * 2550 ∧ 4 * 9 * 100 < 3 * 2550 := by decide  -- lists below 75 % of the quota
theorem lead_poll_face2 :
    (gate 30600 1560 = true ∧ gate 25560 1560 = true) ∧
    (gate 30600 1200 = false ∧ gate 25560 1200 = false) ∧
    spare 30600 (poll 12) = 12 ∧ (¬ ∃ xs, completes 30600 (poll 12) xs 89) ∧
    spare 25560 (poll 12) = 12 ∧ (¬ ∃ xs, completes 25560 (poll 12) xs 89) := by
  refine ⟨by decide, by decide, by decide, ?_, by decide, ?_⟩ <;> rw [complete_iff] <;> decide
/-- Minimal pair: the same poll with a full 125-candidate list for A completes. -/
theorem lead_poll_full_list : ∃ xs, completes 30600 (poll 125) xs 89 := by
  rw [complete_iff]; decide

/-- Pigeonhole helper: all below the gate gives 20·sum + n ≤ n·T. -/
theorem below_sum (T : Nat) (vs : List Nat) (h : ∀ v ∈ vs, gate T v = false) :
    20 * vs.sum + vs.length ≤ vs.length * T := by
  have := WllLemmas.QuotaFloor.sum_bound 20 T vs (fun v hv => by have := h v hv; simp [gate] at this; omega)
  omega

theorem gate_false_iff (vs : List Nat) :
    (∀ v ∈ vs, gate vs.sum v = false) ↔ WllLemmas.QuotaFloor.allBelow 20 vs := by
  unfold WllLemmas.QuotaFloor.allBelow
  refine forall_congr' fun v => forall_congr' fun _ => ?_
  simp [gate]; omega

/-- Party-votes reading (T = the parties' own total, T > 0), exact: n parties can all stay below the gate iff n ≥ 21. -/
theorem party_only_iff (n : Nat) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, gate vs.sum v = false) ↔ 21 ≤ n := by
  simp only [gate_false_iff]
  exact WllLemmas.QuotaFloor.all_below_iff 20 n

/-- With at most 20 parties some party passes the gate. -/
theorem party_only_needs_21 (vs : List Nat) (hn : vs.length ≤ 20) (hT : 0 < vs.sum) :
    ∃ v ∈ vs, gate vs.sum v = true := by
  apply Classical.byContradiction
  intro hno
  have := (party_only_iff vs.length).1 ⟨vs, rfl, hT, fun v hv => by
    cases hg : gate vs.sum v
    · rfl
    · exact absurd ⟨v, hv, hg⟩ hno⟩
  omega

/-- ... and 21 equal parties are all below it, for any positive vote: 21 is the minimum. -/
theorem party_only_21_equal (v : Nat) (hv : 0 < v) : gate (21 * v) v = false := by
  simp [gate]; omega

/-- All-votes reading: one party is enough when independents hold the rest (here 20/21). -/
theorem all_votes_one_party (v : Nat) (hv : 0 < v) : gate (21 * v) v = false :=
  party_only_21_equal v hv

/-- Boundary: exactly 5 % passes, one vote less does not ('vähemalt'). -/
theorem boundary : gate 2000 100 = true ∧ gate 2000 99 = false := by decide

#print axioms complete_iff
#print axioms empty_class
#print axioms short_list
#print axioms party_only_needs_21
#print axioms party_only_iff
#print axioms boundary
#print axioms lead_poll_face2
#print axioms lead_poll_full_list
end Improver13
