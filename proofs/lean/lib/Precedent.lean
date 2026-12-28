/-
  Precedent: the law as applied = the text plus dated overlays made by binding rulings.
  Claims frozen in CLAIMS.md (sha256 0f4ec181…22ed8ee) before the readings and before this file.
  General layer G1–G6 proved once for any rule; W1 (Colombia), W2 (Italy), W3 (France) are instances.
  Dates are integers in yyyymmdd form (order-preserving).
-/
namespace Precedent

/-- A rule says, for a case and a day, whether it applies. -/
abbrev Rule (C : Type) := C → Int → Prop

variable {C : Type}

/-- From `d0` the rule applies to no case (annulment). -/
def annul (r : Rule C) (d0 : Int) : Rule C := fun c d => r c d ∧ d < d0
/-- From `d0` the rule applies only where `cond` also holds (conditional constitutionality, narrowing reading). -/
def narrow (r : Rule C) (d0 : Int) (cond : C → Prop) : Rule C := fun c d => r c d ∧ (d0 ≤ d → cond c)
/-- From `d0` the rule also applies where `cls` holds (additive ruling). -/
def widen (r : Rule C) (d0 : Int) (cls : C → Prop) : Rule C := fun c d => r c d ∨ (d0 ≤ d ∧ cls c)
/-- From `d0` the rule is not applied to cases in `conflict` (a higher rule prevails there). -/
def disapply (r : Rule C) (d0 : Int) (conflict : C → Prop) : Rule C := fun c d => r c d ∧ (d0 ≤ d → ¬ conflict c)

/-! ### G1: before its date an overlay changes nothing -/
theorem annul_before (r : Rule C) {d0 d : Int} (h : d < d0) (c : C) : annul r d0 c d ↔ r c d :=
  ⟨fun x => x.1, fun x => ⟨x, h⟩⟩
theorem narrow_before (r : Rule C) (k : C → Prop) {d0 d : Int} (h : d < d0) (c : C) : narrow r d0 k c d ↔ r c d :=
  ⟨fun x => x.1, fun x => ⟨x, fun h' => absurd h' (by omega)⟩⟩
theorem widen_before (r : Rule C) (k : C → Prop) {d0 d : Int} (h : d < d0) (c : C) : widen r d0 k c d ↔ r c d :=
  ⟨fun x => x.elim id (fun y => absurd y.1 (by omega)), fun x => Or.inl x⟩
theorem disapply_before (r : Rule C) (k : C → Prop) {d0 d : Int} (h : d < d0) (c : C) : disapply r d0 k c d ↔ r c d :=
  ⟨fun x => x.1, fun x => ⟨x, fun h' => absurd h' (by omega)⟩⟩

/-! ### G2: an annulled rule is dead from its date, whatever is still printed -/
theorem annul_dead (r : Rule C) {d0 d : Int} (h : d0 ≤ d) (c : C) : ¬ annul r d0 c d :=
  fun x => absurd x.2 (by omega)

/-! ### G3: direction of each overlay -/
theorem narrow_le (r : Rule C) (d0 : Int) (k : C → Prop) (c : C) (d : Int) : narrow r d0 k c d → r c d := fun x => x.1
theorem disapply_le (r : Rule C) (d0 : Int) (k : C → Prop) (c : C) (d : Int) : disapply r d0 k c d → r c d := fun x => x.1
theorem annul_le (r : Rule C) (d0 : Int) (c : C) (d : Int) : annul r d0 c d → r c d := fun x => x.1
theorem le_widen (r : Rule C) (d0 : Int) (k : C → Prop) (c : C) (d : Int) : r c d → widen r d0 k c d := Or.inl

/-! ### G4: "never applies" survives every removing overlay, and need not survive an additive one -/
def Never (r : Rule C) : Prop := ∀ c d, ¬ r c d
theorem never_annul {r : Rule C} (h : Never r) (d0 : Int) : Never (annul r d0) := fun c d x => h c d x.1
theorem never_narrow {r : Rule C} (h : Never r) (d0 : Int) (k : C → Prop) : Never (narrow r d0 k) := fun c d x => h c d x.1
theorem never_disapply {r : Rule C} (h : Never r) (d0 : Int) (k : C → Prop) : Never (disapply r d0 k) := fun c d x => h c d x.1
/-- Counter-model: a rule that never applies on its words, alive after an additive ruling. -/
theorem never_not_widen : ∃ (r : Rule Unit) (d0 : Int) (k : Unit → Prop), Never r ∧ ¬ Never (widen r d0 k) :=
  ⟨fun _ _ => False, 0, fun _ => True, fun _ _ x => x, fun h => h () 0 (Or.inr ⟨Int.le_refl 0, trivial⟩)⟩

/-! ### G5: a clash on the text, as applied -/
/-- Some case is commanded by `a` and forbidden by `b` on day `d`. -/
def Clash (a b : Rule C) (d : Int) : Prop := ∃ c, a c d ∧ b c d
theorem clash_disapply_iff (a b : Rule C) (d0 d : Int) (k : C → Prop) (h : d0 ≤ d) :
    Clash (disapply a d0 k) b d ↔ ∃ c, a c d ∧ b c d ∧ ¬ k c :=
  ⟨fun ⟨c, x, y⟩ => ⟨c, x.1, y, x.2 h⟩, fun ⟨c, x, y, z⟩ => ⟨c, ⟨x, fun _ => z⟩, y⟩⟩
/-- Cured: every witness of the clash lies in the class where the rule is disapplied. -/
theorem clash_cured (a b : Rule C) (d0 d : Int) (k : C → Prop) (h : d0 ≤ d)
    (all : ∀ c, a c d → b c d → k c) : ¬ Clash (disapply a d0 k) b d :=
  fun ⟨c, x, y⟩ => x.2 h (all c x.1 y)
/-- Converse: if the disapplication cures the clash, every witness was in the disapplied class. -/
theorem cured_only_if (a b : Rule C) (d0 d : Int) (k : C → Prop)
    (cured : ¬ Clash (disapply a d0 k) b d) : ∀ c, a c d → b c d → k c :=
  fun c x y => Classical.byContradiction fun nk => cured ⟨c, ⟨x, fun _ => nk⟩, y⟩
/-- A clash survives a narrowing exactly when a witness meets the condition. -/
theorem clash_narrow_iff (a b : Rule C) (d0 d : Int) (k : C → Prop) (h : d0 ≤ d) :
    Clash (narrow a d0 k) b d ↔ ∃ c, a c d ∧ b c d ∧ k c :=
  ⟨fun ⟨c, x, y⟩ => ⟨c, x.1, y, x.2 h⟩, fun ⟨c, x, y, z⟩ => ⟨c, ⟨x, fun _ => z⟩, y⟩⟩

/-! ### G6: a gap is cured only by an additive ruling -/
theorem gap_narrow {r : Rule C} {c : C} {d : Int} (g : ¬ r c d) (d0 : Int) (k : C → Prop) : ¬ narrow r d0 k c d := fun x => g x.1
theorem gap_annul {r : Rule C} {c : C} {d : Int} (g : ¬ r c d) (d0 : Int) : ¬ annul r d0 c d := fun x => g x.1
theorem gap_disapply {r : Rule C} {c : C} {d : Int} (g : ¬ r c d) (d0 : Int) (k : C → Prop) : ¬ disapply r d0 k c d := fun x => g x.1
theorem gap_widen_iff {r : Rule C} {c : C} {d : Int} (g : ¬ r c d) (d0 : Int) (k : C → Prop) :
    widen r d0 k c d ↔ d0 ≤ d ∧ k c :=
  ⟨fun x => x.elim (fun y => absurd y g) id, Or.inr⟩

/-! ## W1 Colombia: Código Penal art. 122 with C-355/2006 (resolutivo tercero) -/
structure CaseCO where
  conduct : Bool   -- the conduct art. 122 describes, with the woman's will
  g1 : Bool        -- danger to the woman's life or health
  f1 : Bool        -- certified by a physician
  g2 : Bool        -- grave malformation making life unviable
  f2 : Bool        -- certified by a physician
  g3 : Bool        -- pregnancy resulting from the listed conduct
  f3 : Bool        -- duly reported

def groundsCO (c : CaseCO) : Prop :=
  (c.g1 = true ∧ c.f1 = true) ∨ (c.g2 = true ∧ c.f2 = true) ∨ (c.g3 = true ∧ c.f3 = true)
def textCO : Rule CaseCO := fun c _ => c.conduct = true
/-- As applied: the text narrowed, from the ruling's date, to cases outside the three grounds. -/
def appliedCO (D : Int) : Rule CaseCO := narrow textCO D (fun c => ¬ groundsCO c)

/-- The overlay form equals the frozen formula of CLAIMS.md. -/
theorem co_frozen_form (D : Int) (c : CaseCO) (d : Int) :
    appliedCO D c d ↔ (c.conduct = true ∧ ¬ (D ≤ d ∧ groundsCO c)) :=
  ⟨fun x => ⟨x.1, fun y => x.2 y.1 y.2⟩, fun x => ⟨x.1, fun h g => x.2 ⟨h, g⟩⟩⟩
/-- C1: the ruling only removes punishable cases. -/
theorem co_C1 (D : Int) (c : CaseCO) (d : Int) : appliedCO D c d → textCO c d := narrow_le _ _ _ _ _
/-- C2: text and law as applied differ exactly on the three grounds, from the ruling's date. -/
theorem co_C2 (D : Int) (c : CaseCO) (d : Int) :
    (textCO c d ∧ ¬ appliedCO D c d) ↔ (c.conduct = true ∧ D ≤ d ∧ groundsCO c) := by
  constructor
  · intro ⟨t, na⟩
    refine ⟨t, ?_⟩
    apply Classical.byContradiction
    intro h
    exact na ⟨t, fun hd g => h ⟨hd, g⟩⟩
  · intro ⟨t, hd, g⟩
    exact ⟨t, fun x => x.2 hd g⟩
/-- C3a: a concrete case punishable on the text and not as applied. -/
theorem co_C3a (D d : Int) (h : D ≤ d) :
    let c : CaseCO := ⟨true, true, true, false, false, false, false⟩
    textCO c d ∧ ¬ appliedCO D c d :=
  ⟨rfl, fun x => x.2 h (Or.inl ⟨rfl, rfl⟩)⟩
/-- C3b: the ground without its formality: punishable both ways. -/
theorem co_C3b (D d : Int) :
    let c : CaseCO := ⟨true, true, false, false, false, false, false⟩
    textCO c d ∧ appliedCO D c d :=
  ⟨rfl, rfl, fun _ g => by rcases g with ⟨_, h⟩ | ⟨h, _⟩ | ⟨h, _⟩ <;> cases h⟩

/-! ## W2 Italy: legge 40/2004 arts. 4(1), 4(3), 5 with sentenze 162/2014 and 96/2015 -/
structure CaseIT where
  a5 : Bool    -- the couple conditions of art. 5
  ster : Bool  -- sterility or infertility as art. 4(1) requires
  het : Bool   -- technique of the heterologous type
  abs : Bool   -- diagnosed pathology causing absolute and irreversible sterility or infertility
  car : Bool   -- fertile couple carrying a serious transmissible genetic disease, as 96/2015 describes

def textIT : Rule CaseIT := fun c _ => c.a5 = true ∧ c.ster = true ∧ c.het = false
def appliedIT (D162 D96 : Int) : Rule CaseIT := fun c d =>
  c.a5 = true ∧ (c.ster = true ∨ (D96 ≤ d ∧ c.car = true)) ∧ (c.het = false ∨ (D162 ≤ d ∧ c.abs = true))

/-- The frozen formula is the text's two limbs under two overlays: access widened, the ban narrowed. -/
theorem it_overlay_form (D162 D96 : Int) (c : CaseIT) (d : Int) :
    appliedIT D162 D96 c d ↔
      (c.a5 = true ∧ widen (fun c _ => c.ster = true) D96 (fun c => c.car = true) c d
        ∧ ¬ narrow (fun c _ => c.het = true) D162 (fun c => ¬ c.abs = true) c d) := by
  unfold appliedIT widen narrow
  constructor
  · intro ⟨a, s, b⟩
    refine ⟨a, s, ?_⟩
    intro ⟨h, k⟩
    rcases b with b | ⟨hd, ha⟩
    · have h' : c.het = true := h
      rw [b] at h'; cases h'
    · exact k hd ha
  · intro ⟨a, s, nb⟩
    refine ⟨a, s, ?_⟩
    cases hh : c.het
    · exact Or.inl rfl
    · refine Or.inr ?_
      apply Classical.byContradiction
      intro n
      exact nb ⟨hh, fun hd ha => n ⟨hd, ha⟩⟩
/-- I1: the rulings only widen access. -/
theorem it_I1 (D162 D96 : Int) (c : CaseIT) (d : Int) : textIT c d → appliedIT D162 D96 c d :=
  fun ⟨a, s, h⟩ => ⟨a, Or.inl s, Or.inl h⟩
/-- I2: before the first ruling the law as applied is the text. -/
theorem it_I2 (D162 D96 : Int) (hD : D162 ≤ D96) (c : CaseIT) (d : Int) (h : d < D162) :
    appliedIT D162 D96 c d ↔ textIT c d := by
  constructor
  · intro ⟨a, s, b⟩
    refine ⟨a, ?_, ?_⟩
    · rcases s with s | ⟨hd, _⟩
      · exact s
      · omega
    · rcases b with b | ⟨hd, _⟩
      · exact b
      · omega
  · exact it_I1 D162 D96 c d
/-- I3: access never shrinks over time. -/
theorem it_I3 (D162 D96 : Int) (c : CaseIT) (d d' : Int) (h : d ≤ d') :
    appliedIT D162 D96 c d → appliedIT D162 D96 c d' := by
  intro ⟨a, s, b⟩
  refine ⟨a, ?_, ?_⟩
  · rcases s with s | ⟨hd, k⟩
    · exact Or.inl s
    · exact Or.inr ⟨by omega, k⟩
  · rcases b with b | ⟨hd, k⟩
    · exact Or.inl b
    · exact Or.inr ⟨by omega, k⟩
/-- Days after publication in the Gazzetta Ufficiale (18 June 2014; 10 June 2015). -/
def D162 : Int := 20140619
def D96 : Int := 20150611
/-- I4a: donor gametes for a couple with absolute sterility: allowed as applied in 2016, not on the text. -/
theorem it_I4a : let c : CaseIT := ⟨true, true, true, true, false⟩
    appliedIT D162 D96 c 20160101 ∧ ¬ textIT c 20160101 :=
  ⟨⟨rfl, Or.inl rfl, Or.inr ⟨by decide, rfl⟩⟩, fun x => by cases x.2.2⟩
/-- I4b: a fertile carrier couple: allowed as applied in 2016, not on the text. -/
theorem it_I4b : let c : CaseIT := ⟨true, false, false, false, true⟩
    appliedIT D162 D96 c 20160101 ∧ ¬ textIT c 20160101 :=
  ⟨⟨rfl, Or.inr ⟨by decide, rfl⟩, Or.inl rfl⟩, fun x => by cases x.2.1⟩
/-- I5: the printed ban of art. 4(3) is not dead: a class of couples is still refused. -/
theorem it_I5 : ∃ c : CaseIT, ∃ d : Int, D96 ≤ d ∧ c.a5 = true ∧ c.ster = true ∧ c.het = true ∧ c.abs = false
    ∧ ¬ appliedIT D162 D96 c d :=
  ⟨⟨true, true, true, false, false⟩, 20160101, by decide, rfl, rfl, rfl, rfl,
    fun x => by rcases x.2.2 with h | ⟨_, h⟩ <;> cases h⟩

/-! ## W3 France: art. 12 al. 2 and L55 once L173's period is not applied after a dissolution -/
/-- F2: whatever the weekday of the dissolution (`w`, Sunday = 0), three Sundays fall 20 to 40 days later. -/
theorem fr_F2 (w : Nat) : ∃ p : Nat, 20 ≤ p ∧ p + 14 ≤ 40 ∧ (w + p) % 7 = 0 ∧ (w + (p + 7)) % 7 = 0 ∧ (w + (p + 14)) % 7 = 0 :=
  ⟨20 + (7 - (w + 20) % 7) % 7, by omega, by omega, by omega, by omega, by omega⟩
/-- Planted fault: a window of 20 to 25 days leaves a Tuesday dissolution with no Sunday. -/
theorem fr_planted : ∃ w : Nat, w < 7 ∧ ∀ p : Nat, 20 ≤ p → p ≤ 25 → (w + p) % 7 ≠ 0 :=
  ⟨2, by omega, fun p h1 h2 => by omega⟩

end Precedent
