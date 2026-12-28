-- proof-id: pf-e7a6c6ed48c6
import WllLemmas.StaleThreshold
/-
IMPROVER #8 (19 Dec 2026). Senegal, Code de la famille (loi n° 72-61 du 12 juin 1972), art. 335 al. 2 with art. 276.
The first version said only: a minor is under 18, the route is open to a minor of at least 18, so to no one.
That has one hidden premise: that art. 335 al. 2 is law in force alongside the 1999 art. 276.
Here the code is modelled in its two texts and the status is a parameter.
  v1973: loi 72-61 as in force 1 Jan 1973 to 2 Sept 1999 (majority 21: arts 276, 340).
  v1999: after loi n° 99-82 du 3 septembre 1999 (JO n° 5883, 25 Sept 1999): arts 276 al. 1 and 340 read 18.
Text: the same words in the Ministry of Justice consolidation justice.sec.gouv.sn/wp-content/uploads/2021/01/CODE-DE-LA-FAMILLE.pdf.
-/
namespace Improver8
open WllLemmas.StaleThreshold

inductive Ver | v1973 | v1999
  deriving DecidableEq, Repr

/-- art. 276 al. 1 "n'a pas encore l'âge de [21 | 18] ans accomplis"; art. 340 "A [21 | 18] ans accomplis ... majeures" -/
def majority : Ver → Nat
  | .v1973 => 21
  | .v1999 => 18

/-- art. 335 al. 2 "s'il a atteint l'âge de 18 ans" (same words in both texts) -/
def emancAge (_ : Ver) : Nat := 18

def minor (v : Ver) (a : Nat) : Prop := a < majority v
def major (v : Ver) (a : Nat) : Prop := majority v ≤ a

/-- art. 335 al. 2: voluntary emancipation by father, mother or family council -/
def route335 (v : Ver) (a : Nat) : Prop := minor v a ∧ emancAge v ≤ a
/-- art. 337 al. 1: "Le mineur en tutelle pourra également à l'âge de 18 ans accomplis être émancipé" -/
def route337 (v : Ver) (a : Nat) : Prop := minor v a ∧ 18 ≤ a

/-- arts 276 and 340 are exact complements in both texts (no age is both or neither) -/
theorem complement (v : Ver) (a : Nat) : minor v a ↔ ¬ major v a := Nat.not_le.symm

theorem route_is_band (v : Ver) (a : Nat) : route335 v a ↔ openAt (majority v) 18 a := Iff.rfl

/-- 1973 text: the route served exactly the 18, 19 and 20 year olds (whole domain) -/
theorem served_1973 (a : Nat) : route335 .v1973 a ↔ a = 18 ∨ a = 19 ∨ a = 20 := by
  show (a < 21 ∧ 18 ≤ a) ↔ _
  constructor
  · rintro ⟨h1, h2⟩; omega
  · intro h; constructor <;> omega

/-- 1999 text: dead for every age (the original theorem, now one instance) -/
theorem dead_1999 : ∀ a, ¬ route335 .v1999 a := (dead_iff 18 18).2 (Nat.le_refl 18)

/-- the 1999 lowering is exactly what killed it -/
theorem killed_1999 : (∃ a, route335 .v1973 a) ∧ ∀ a, ¬ route335 .v1999 a :=
  killed_by_lowering 21 18 18 (by decide) (Nat.le_refl 18)

/-- exact, any two majority ages: the change kills the route open from 18 iff the new age is at most 18 and the old one
above it -/
theorem killed_iff_lowered (M M' : Nat) :
    ((∃ a, openAt M 18 a) ∧ ∀ a, ¬ openAt M' 18 a) ↔ M' ≤ 18 ∧ 18 < M := killed_iff M M' 18
#print axioms killed_iff_lowered

/-- sibling art. 337 has the same open set in both texts -/
theorem sibling_337 (v : Ver) (a : Nat) : route337 v a ↔ route335 v a := Iff.rfl

/-- minimal pairs over the majority age M (route age 18): dead exactly when M ≤ 18 -/
theorem flip_exactly (M : Nat) : (∀ a, ¬ openAt M 18 a) ↔ M ≤ 18 := dead_iff M 18
theorem pair_M19 (a : Nat) : openAt 19 18 a ↔ a = 18 := by
  unfold openAt; constructor
  · rintro ⟨h1, h2⟩; omega
  · intro h; constructor <;> omega
theorem pair_M18 : ∀ a, ¬ openAt 18 18 a := (dead_iff 18 18).2 (Nat.le_refl 18)
/-- mutant repair (French 1974 pattern, route at 16 under majority 18): serves 16 and 17 -/
theorem mutant_E16 (a : Nat) : openAt 18 16 a ↔ a = 16 ∨ a = 17 := by
  unfold openAt; constructor
  · rintro ⟨h1, h2⟩; omega
  · intro h; constructor <;> omega
/-- route age 17 under majority 18 serves exactly 17 -/
theorem mutant_E17 (a : Nat) : openAt 18 17 a ↔ a = 17 := by
  unfold openAt; constructor
  · rintro ⟨h1, h2⟩; omega
  · intro h; constructor <;> omega

/-- boundaries as decided checks on a finite window -/
example : (List.range 25).filter (fun a => decide (a < 21 ∧ 18 ≤ a)) = [18, 19, 20] := by decide
example : (List.range 25).filter (fun a => decide (a < 18 ∧ 18 ≤ a)) = [] := by decide

/-- the claimed defect at a version: the provision is in force there and applies to no one -/
def defect (inForce : Ver → Prop) (v : Ver) : Prop := inForce v ∧ ∀ a, ¬ route335 v a

/-- for EVERY status map: a defect exists iff the provision is in force in the 1999 text -/
theorem defect_iff_inForce_1999 (inForce : Ver → Prop) : (∃ v, defect inForce v) ↔ inForce .v1999 := by
  constructor
  · rintro ⟨v, hi, hd⟩
    cases v with
    | v1973 => exact absurd killed_1999.1 (fun ⟨a, ha⟩ => hd a ha)
    | v1999 => exact hi
  · intro h; exact ⟨.v1999, h, dead_1999⟩

/-- status as recorded by the dated consolidation (abrogated by loi 99-82): in force only in 1973 -/
def inForceDated : Ver → Prop
  | .v1973 => True
  | .v1999 => False
/-- status as printed by the undated consolidations (no note): in force in both -/
def inForcePrinted : Ver → Prop := fun _ => True

theorem no_defect_dated : ¬ ∃ v, defect inForceDated v :=
  fun h => (defect_iff_inForce_1999 inForceDated).1 h
theorem defect_printed : ∃ v, defect inForcePrinted v :=
  (defect_iff_inForce_1999 inForcePrinted).2 trivial

#print axioms complement
#print axioms served_1973
#print axioms killed_1999
#print axioms flip_exactly
#print axioms mutant_E16
#print axioms defect_iff_inForce_1999
#print axioms no_defect_dated
#print axioms defect_printed
end Improver8
