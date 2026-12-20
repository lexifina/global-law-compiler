-- proof-id: pf-af0c33395ce2
import WllLemmas.VaryingLimit
/-
IMPROVER #6 (19 Dec 2026). Canada, SOR/2007-128, s. 240(2), EN vs FR.

sha256 59a5ae4e...): one input (passengers), EN p ≤ 25, FR p < 25, witness 25. It drops the words
"or 1 passenger for every 3 m of the vessel's overall length, whichever is greater" (FR "ou 1 passager pour chaque
tranche de 3 m de longueur hors tout, selon la plus grande de ces valeurs").
Here: every vessel length and any reading of "for every 3 m" (t : length → whole passengers, left open).
-/
namespace Improver6
open WllLemmas.VaryingLimit

/-- s. 240(2) limit: the greater of 25 and the per-length count t L. -/
def limit (t : Nat → Nat) (L : Nat) : Nat := max 25 (t L)
/-- EN "carries not more than 25 passengers or 1 passenger for every 3 m ..., whichever is greater" -/
def allowEN (t : Nat → Nat) (L p : Nat) : Prop := p ≤ limit t L
/-- FR "transporte moins de 25 passagers ou 1 passager pour chaque tranche de 3 m ..., selon la plus grande" -/
def allowFR (t : Nat → Nat) (L p : Nat) : Prop := p < limit t L
/-- s. 142 "passenger vessel" (EN "carrying at least (a) the greater of 25 passengers and 1 passenger for each 3 m";
    FR "transporte au moins 25 passagers ou 1 passager par tranche de 3 m ..., selon la plus grande"), DG other than explosives. -/
def passengerVessel (t : Nat → Nat) (L p : Nat) : Prop := limit t L ≤ p

/-! ## Whole domain: every length, every tranche reading -/

theorem fr_within_en : ∀ t L p, allowFR t L p → allowEN t L p := fun t L p => never_reverse (limit t) L p

theorem differ_exactly_at_limit : ∀ t L p, (allowEN t L p ∧ ¬ allowFR t L p) ↔ p = max 25 (t L) :=
  fun t L p => differ_exactly (limit t) L p

/-- The original witness (25 passengers) separates the versions exactly for vessels whose per-length count is at most 25. -/
theorem witness25_iff : ∀ t L, (allowEN t L 25 ∧ ¬ allowFR t L 25) ↔ t L ≤ 25 := by
  intro t L
  have h := fixed_witness (limit t) 25 L
  simp only [allowEN, allowFR]; rw [h]; simp only [limit]; omega

/-- Sibling s. 142: the French allowance is exactly "not a passenger vessel"; the English one also admits
    every passenger vessel carrying exactly the limit. -/
theorem fr_is_complement_of_s142 : ∀ t L p, allowFR t L p ↔ ¬ passengerVessel t L p :=
  fun t L p => fewer_is_not_atleast (limit t) L p
theorem en_overlaps_s142_at_limit : ∀ t L p, (allowEN t L p ∧ passengerVessel t L p) ↔ p = limit t L := by
  intro t L p; simp only [allowEN, passengerVessel]; omega

/-! ## Minimal pairs, length in cm, "every 3 m" read as complete 3 m lengths (t L = L / 300) -/

def tf (L : Nat) : Nat := L / 300
instance (L p : Nat) : Decidable (allowEN tf L p) := inferInstanceAs (Decidable (_ ≤ _))
instance (L p : Nat) : Decidable (allowFR tf L p) := inferInstanceAs (Decidable (_ < _))

-- 60 m vessel: 24 / 25 / 26 passengers
theorem p60_24 : allowEN tf 6000 24 ∧ allowFR tf 6000 24 := by decide
theorem p60_25 : allowEN tf 6000 25 ∧ ¬ allowFR tf 6000 25 := by decide
theorem p60_26 : ¬ allowEN tf 6000 26 ∧ ¬ allowFR tf 6000 26 := by decide
-- 120 m vessel: the original witness no longer separates; the limit 40 does
theorem p120_25 : allowEN tf 12000 25 ∧ allowFR tf 12000 25 := by decide
theorem p120_39 : allowEN tf 12000 39 ∧ allowFR tf 12000 39 := by decide
theorem p120_40 : allowEN tf 12000 40 ∧ ¬ allowFR tf 12000 40 := by decide
theorem p120_41 : ¬ allowEN tf 12000 41 ∧ ¬ allowFR tf 12000 41 := by decide
-- length edge: 26 passengers on 77.99 m vs 78.00 m
theorem p7799_26 : ¬ allowEN tf 7799 26 ∧ ¬ allowFR tf 7799 26 := by decide
theorem p7800_26 : allowEN tf 7800 26 ∧ ¬ allowFR tf 7800 26 := by decide
-- "every 3 m" read as started 3 m lengths (ceiling): same law, the separator moves with the reading
def tc (L : Nat) : Nat := (L + 299) / 300
theorem ceil_reading_7801 : max 25 (tc 7801) = 27 ∧ max 25 (tf 7801) = 26 := by decide

end Improver6

#print axioms Improver6.differ_exactly_at_limit
#print axioms Improver6.witness25_iff
#print axioms Improver6.fr_is_complement_of_s142
#print axioms Improver6.en_overlaps_s142_at_limit
#print axioms Improver6.p120_25
#print axioms Improver6.p7800_26
#print axioms Improver6.ceil_reading_7801
