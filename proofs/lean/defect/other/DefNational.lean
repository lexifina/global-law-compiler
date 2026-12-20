-- proof-id: pf-793c3c9d30f8
/-
  DefNational: the global theory run over whole national scopes, and DEFECT THEOREMS.
  Scope of each *_ages act: every sentence of the code (our corpus copy) that names a minor with an age
  in years (national/scan3 output; spans + sha in data/national.jsonl); rule 0 is the code's own
  definition of a minor; rule k = minor AND the sentence's age bound. The acts below are generated
  from the exact runner tokens (tok2lean.py). Check "defaults", 17 Dec 2026.
-/
import DefProof

namespace Defaults.National
open Defaults

/-- one lemma for every national statement: a computed list of never-applicable rules is exact -/
theorem never_exactly (A : Act) (L : List Nat) (h : (List.range A.n).filter A.neverB = L) :
    ∀ i, A.Never i ↔ i ∈ L := by
  intro i
  rw [← claim_never, ← h, List.mem_filter, List.mem_range]
  constructor
  · intro hb
    refine ⟨?_, hb⟩
    unfold Act.neverB at hb
    rw [Bool.and_eq_true, decide_eq_true_eq] at hb
    exact hb.1
  · exact fun h => h.2

/-- runner tokens of act SN:minor-ages -/
def SN_ages : Act := ⟨[⟨(some (0)), (some (120))⟩],
  [⟨(.atom 0 .lt (18)), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (18)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (17)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (18)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (18)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (16))), 0⟩],
  []⟩

/-- runner tokens of act FR:minor-ages -/
def FR_ages : Act := ⟨[⟨(some (0)), (some (120))⟩],
  [⟨(.atom 0 .lt (18)), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (18))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (18))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (16))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (13)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (15))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (18))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .le (13)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .le (13)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .le (13)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.atom 0 .lt (16))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩],
  []⟩

/-- runner tokens of act TG:minor-ages -/
def TG_ages : Act := ⟨[⟨(some (0)), (some (120))⟩],
  [⟨(.atom 0 .lt (18)), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (14)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (14)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (16)))), 0⟩],
  []⟩

/-- runner tokens of act TG1980:minor-ages -/
def TG80_ages : Act := ⟨[⟨(some (0)), (some (120))⟩],
  [⟨(.atom 0 .lt (21)), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.not (.atom 0 .le (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.atom 0 .lt (18))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.atom 0 .lt (18))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.not (.atom 0 .lt (18)))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.not (.atom 0 .lt (18)))), 0⟩],
  []⟩

/-- runner tokens of act GA:minor-ages -/
def GA_ages : Act := ⟨[⟨(some (0)), (some (120))⟩],
  [⟨(.atom 0 .lt (21)), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.atom 0 .lt (16))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.not (.atom 0 .lt (18)))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.not (.atom 0 .lt (18)))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.not (.atom 0 .lt (18)))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.not (.atom 0 .le (16)))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.not (.atom 0 .lt (18)))), 0⟩,
   ⟨(.and (.atom 0 .lt (21)) (.not (.atom 0 .lt (18)))), 0⟩],
  []⟩

/-- runner tokens of act SN:capacity -/
def SN_cap : Act := ⟨[⟨(some (0)), (some (120))⟩, ⟨(some (0)), (some (1))⟩, ⟨(some (0)), (some (1))⟩, ⟨(some (0)), (some (1))⟩],
  [⟨(.and (.or (.not (.atom 3 .eq (1))) (.or (.or (.and (.atom 1 .eq (1)) (.not (.atom 0 .lt (16)))) (.and (.not (.atom 1 .eq (1))) (.not (.atom 0 .lt (18))))) (.atom 2 .eq (1)))) (.atom 0 .lt (18))), 1⟩,
   ⟨(.and (.or (.not (.atom 3 .eq (1))) (.or (.or (.and (.atom 1 .eq (1)) (.not (.atom 0 .lt (16)))) (.and (.not (.atom 1 .eq (1))) (.not (.atom 0 .lt (18))))) (.atom 2 .eq (1)))) (.not (.atom 0 .lt (18)))), 0⟩,
   ⟨(.and (.or (.not (.atom 3 .eq (1))) (.or (.or (.and (.atom 1 .eq (1)) (.not (.atom 0 .lt (16)))) (.and (.not (.atom 1 .eq (1))) (.not (.atom 0 .lt (18))))) (.atom 2 .eq (1)))) (.and (.atom 3 .eq (1)) (.atom 0 .lt (18)))), 0⟩,
   ⟨(.and (.or (.not (.atom 3 .eq (1))) (.or (.or (.and (.atom 1 .eq (1)) (.not (.atom 0 .lt (16)))) (.and (.not (.atom 1 .eq (1))) (.not (.atom 0 .lt (18))))) (.atom 2 .eq (1)))) (.and (.atom 0 .lt (18)) (.not (.atom 0 .lt (18))))), 0⟩],
  [⟨.disapplies, 2, 0⟩, ⟨.disapplies, 3, 0⟩]⟩

/-- runner tokens of act MU-twin-stale-corpus:marriage -/
def MU_stale : Act := ⟨[⟨(some (0)), (some (120))⟩, ⟨(some (0)), (some (1))⟩, ⟨(some (0)), (some (1))⟩, ⟨(some (0)), (some (1))⟩],
  [⟨(.or (.and (.atom 1 .eq (1)) (.atom 0 .lt (18))) (.and (.not (.atom 1 .eq (1))) (.atom 0 .lt (18)))), 1⟩,
   ⟨(.and (.atom 2 .eq (1)) (.not (.atom 0 .lt (16)))), 0⟩,
   ⟨(.atom 0 .lt (18)), 1⟩],
  [⟨.except, 0, 1⟩]⟩

/-! ### national facts (each a statement about the whole scope of one code) -/

/-- Senegal, Code de la famille: of the five age rules for minors, exactly arts. 312, 335 al. 2 and 337
    (rules 1, 3, 4) can apply to no one; arts. 314 and 660 can. -/
theorem SN_national : ∀ i, SN_ages.Never i ↔ i ∈ [1, 3, 4] := never_exactly _ _ (by decide)
/-- France, Code civil: none of its nineteen age rules for minors is void. -/
theorem FR_national : ∀ i, FR_ages.Never i ↔ i ∈ ([] : List Nat) := never_exactly _ _ (by decide)
/-- Togo, Code des personnes et de la famille (in force): none of its four. -/
theorem TG_national : ∀ i, TG_ages.Never i ↔ i ∈ ([] : List Nat) := never_exactly _ _ (by decide)
/-- Togo, 1980 text (majority 21): none of its eight, including the emancipation at 18 (arts. 311, 312). -/
theorem TG80_national : ∀ i, TG80_ages.Never i ↔ i ∈ ([] : List Nat) := never_exactly _ _ (by decide)
/-- Gabon, Code civil (majority 21): none of its nine. -/
theorem GA_national : ∀ i, GA_ages.Never i ↔ i ∈ ([] : List Nat) := never_exactly _ _ (by decide)

/-! ### defect theorems (proved directly from the encoding, for every list of values, valid or not) -/

/-- Senegal art. 312: "par le mineur âgé de 18 ans révolus" — no minor (art. 276: under 18) is 18. -/
theorem sn_art312_never_applies : ∀ c, ¬ SN_ages.Applies c 1 := by
  rintro c ⟨_, h⟩
  simp [SN_ages, Act.rule, Cond.eval, Op.eval] at h <;> omega

/-- Senegal art. 335 al. 2: voluntary emancipation "s'il a atteint l'âge de 18 ans" never applies. -/
theorem sn_art335_never_applies : ∀ c, ¬ SN_ages.Applies c 3 := by
  rintro c ⟨_, h⟩
  simp [SN_ages, Act.rule, Cond.eval, Op.eval] at h <;> omega

/-- Senegal art. 337: emancipation of the minor in guardianship "à l'âge de 18 ans accomplis" never applies. -/
theorem sn_art337_never_applies : ∀ c, ¬ SN_ages.Applies c 4 := by
  rintro c ⟨_, h⟩
  simp [SN_ages, Act.rule, Cond.eval, Op.eval] at h <;> omega

/-- the same defect in z3-literature's capacity encoding (with the marriage rules as background):
    voluntary emancipation (rule 3) never meets minority (rule 0, art. 276) -/
theorem sn_art335_dead_capacity : ∀ c, ¬ (SN_cap.Applies c 3 ∧ SN_cap.Applies c 0) := by
  rintro c ⟨⟨_, h3⟩, _⟩
  simp [SN_cap, Act.rule, Cond.eval, Op.eval] at h3 <;> omega

/-- control twin: the same words in Togo's 1980 code, where majority is 21, do apply (age 18). -/
theorem tg80_art311_applies : TG80_ages.Valid [18] ∧ TG80_ages.Applies [18] 7 ∧ TG80_ages.Applies [18] 8 :=
  ⟨⟨rfl, by decide⟩, ⟨by decide, by decide⟩, ⟨by decide, by decide⟩⟩

theorem MU_beats {a b : Nat} (h : MU_stale.Beats a b) : a = 1 ∧ b = 0 := by
  induction h with
  | edge hm _ _ => simp [MU_stale, Act.prio, Mark.edge] at hm; omega
  | trans _ _ ih1 ih2 => omega

/-- Mauritius, code as our corpus still shows it (CCM art. 145 dispensation from 16) against Children's
    Act 2020 s. 12(1): a male aged 16 with a dispensation is allowed to marry by one and forbidden by the
    other, neither prevailing. A defect of the corpus record (art. 145 was repealed in 2020), not of the law. -/
theorem mu_stale_clash : ∃ c, MU_stale.Valid c ∧ MU_stale.Wins c 1 ∧ MU_stale.Wins c 2 ∧
    MU_stale.Out 1 ≠ MU_stale.Out 2 :=
  ⟨[16, 0, 1, 0], ⟨rfl, by decide⟩,
    ⟨⟨by decide, by decide⟩, fun _ _ hb => by have := MU_beats hb; omega⟩,
    ⟨⟨by decide, by decide⟩, fun _ _ hb => by have := MU_beats hb; omega⟩, by decide⟩

end Defaults.National
