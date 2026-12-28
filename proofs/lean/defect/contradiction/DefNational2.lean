-- proof-id: pf-c7f2fbb17752
/-
  DefNational2: the national sweep extended to nine more codes (same scope and reading rules as
  DefNational; acts generated from the runner tokens). Check "defaults", 17 Dec 2026.
-/
import DefNational

namespace Defaults.National
open Defaults

/-- runner tokens of act BJ:minor-ages -/
def BJ_ages : Act := ⟨[⟨(some (0)), (some (120))⟩],
  [⟨(.atom 0 .lt (18)), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (18))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩],
  []⟩

/-- runner tokens of act GN:minor-ages -/
def GN_ages : Act := ⟨[⟨(some (0)), (some (120))⟩],
  [⟨(.atom 0 .lt (18)), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .le (13)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (13)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (16))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (16))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (16))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩],
  []⟩

/-- runner tokens of act ML:minor-ages -/
def ML_ages : Act := ⟨[⟨(some (0)), (some (120))⟩],
  [⟨(.atom 0 .lt (18)), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (15)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (15)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (15)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (15)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (16))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩],
  []⟩

/-- runner tokens of act MC:minor-ages -/
def MC_ages : Act := ⟨[⟨(some (0)), (some (120))⟩],
  [⟨(.atom 0 .lt (18)), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (18)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (15)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (16))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩],
  []⟩

/-- runner tokens of act DJ:minor-ages -/
def DJ_ages : Act := ⟨[⟨(some (0)), (some (120))⟩],
  [⟨(.atom 0 .lt (18)), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .le (13)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (18))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (18))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (16))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (16))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩],
  []⟩

/-- runner tokens of act MU:minor-ages -/
def MU_ages : Act := ⟨[⟨(some (0)), (some (120))⟩],
  [⟨(.atom 0 .lt (18)), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .le (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (16))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (12))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (12)))), 0⟩],
  []⟩

/-- runner tokens of act BI:minor-ages -/
def BI_ages : Act := ⟨[⟨(some (0)), (some (120))⟩],
  [⟨(.atom 0 .lt (21)), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.atom 0 .lt (18))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.not (.atom 0 .lt (16)))), 0⟩],
  []⟩

/-- runner tokens of act CD:minor-ages -/
def CD_ages : Act := ⟨[⟨(some (0)), (some (120))⟩],
  [⟨(.atom 0 .lt (18)), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (15)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (15)))), 0⟩],
  []⟩

/-- runner tokens of act KM:minor-ages -/
def KM_ages : Act := ⟨[⟨(some (0)), (some (120))⟩],
  [⟨(.atom 0 .lt (18)), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .le (15)))), 0⟩],
  []⟩

theorem BJ_national : ∀ i, BJ_ages.Never i ↔ i ∈ ([] : List Nat) := never_exactly _ _ (by decide)
theorem GN_national : ∀ i, GN_ages.Never i ↔ i ∈ ([] : List Nat) := never_exactly _ _ (by decide)
theorem ML_national : ∀ i, ML_ages.Never i ↔ i ∈ ([] : List Nat) := never_exactly _ _ (by decide)
/-- Monaco, Code civil: of its six age rules for minors exactly art. 349 (rule 2) can apply to no one. -/
theorem MC_national : ∀ i, MC_ages.Never i ↔ i ∈ [2] := never_exactly _ _ (by decide)
theorem DJ_national : ∀ i, DJ_ages.Never i ↔ i ∈ ([] : List Nat) := never_exactly _ _ (by decide)
theorem MU_national : ∀ i, MU_ages.Never i ↔ i ∈ ([] : List Nat) := never_exactly _ _ (by decide)
theorem BI_national : ∀ i, BI_ages.Never i ↔ i ∈ ([] : List Nat) := never_exactly _ _ (by decide)
theorem CD_national : ∀ i, CD_ages.Never i ↔ i ∈ ([] : List Nat) := never_exactly _ _ (by decide)
theorem KM_national : ∀ i, KM_ages.Never i ↔ i ∈ ([] : List Nat) := never_exactly _ _ (by decide)

/-- Monaco art. 349: the family council must be convened at the request of "le mineur âgé de dix-huit
    ans"; by art. 298 a minor has not reached eighteen, so the request can come from no one. -/
theorem mc_art349_never_applies : ∀ c, ¬ MC_ages.Applies c 2 := by
  rintro c ⟨_, h⟩
  simp [MC_ages, Act.rule, Cond.eval, Op.eval] at h <;> omega

/-- Controls: other rules of the same code do apply to a minor of 17, and the rule of art. 349 would too if it named
seventeen years. -/
theorem mc_control : MC_ages.Valid [17] ∧ MC_ages.Applies [17] 1 ∧ ¬ MC_ages.Applies [17] 2 :=
  ⟨⟨rfl, by decide⟩, ⟨by decide, by decide⟩, mc_art349_never_applies _⟩
example : ∀ i, (Act.mk [⟨some 0, some 120⟩] [⟨.atom 0 .lt 18, 0⟩, ⟨.and (.atom 0 .lt 18) (.not (.atom 0 .lt 17)), 0⟩] []).Never i ↔
    i ∈ ([] : List Nat) := never_exactly _ _ (by decide)

end Defaults.National
