/-
  Bhutan, Constitution 2008: Council of Regency (art 2(7),(8)) versus the
  Interim Government rule (art 19(1)-(3),(5),(6)).
  The Council "shall collectively exercise the Royal Prerogatives" and consists of
  (a) a senior royal nominated by the Privy Council, (b) the Prime Minister,
  (c) the Chief Justice, (d) the Speaker, (e) the Chairperson of the National Council,
  (f) the Leader of the Opposition Party.  No quorum rule is given.
  Every seat except (a) and (f) is filled by an act of the Druk Gyalpo, i.e. of the
  Council itself during a regency.  Art 19(3): on the appointment of the Interim
  Government (a duty of the Druk Gyalpo, art 19(2)) the Prime Minister resigns.
  Core Lean 4, no Mathlib, no sorry.
-/
namespace Cases.BhutanRegency

/-- How the Council "collectively" acts: all six seats filled; a majority of the six
    seats; a majority of the members in office (one member suffices). -/
inductive Q | all | majSeats | majInOffice
  deriving DecidableEq, Repr

/-- Open points.  S: the Speaker stays in office after the National Assembly is
    dissolved, until a new Speaker is elected.  L: the Leader of the Opposition Party
    stays a member through dissolution and exists from the declaration of results
    (art 15(8)), before the first sitting. -/
structure Sem where
  q : Q
  speakerSurvives : Bool
  oppSurvives : Bool

inductive Na | sitting | dissolved | elected
  deriving DecidableEq, Repr

structure St where
  royal : Bool
  pm : Bool
  cj : Bool
  speaker : Bool
  chair : Bool
  opp : Bool
  na : Na
  nc : Bool        -- National Council in its term (between first sitting and term end)
  interim : Bool   -- Interim Government in office
  deriving DecidableEq, Repr

def b (x : Bool) : Nat := if x then 1 else 0

theorem b_le (x : Bool) : b x ≤ 1 := by cases x <;> decide
theorem b_false : b false = 0 := rfl

def count (s : St) : Nat :=
  b s.royal + b s.pm + b s.cj + b s.speaker + b s.chair + b s.opp

def canAct (q : Q) (s : St) : Bool :=
  match q with
  | .all => decide (count s = 6)
  | .majSeats => decide (4 ≤ count s)
  | .majInOffice => decide (1 ≤ count s)

inductive Seat | royal | pm | cj | speaker | chair | opp

def vac (s : St) : Seat → St
  | .royal => { s with royal := false }
  | .pm => { s with pm := false }
  | .cj => { s with cj := false }
  | .speaker => { s with speaker := false }
  | .chair => { s with chair := false }
  | .opp => { s with opp := false }

/-- Events that need no act of the Druk Gyalpo. -/
inductive Env (sem : Sem) : St → St → Prop
  | vacate (s : St) (x : Seat) : Env sem s (vac s x)                 -- death, resignation, removal
  | privy (s : St) : Env sem s { s with royal := true }              -- art 2(8)(a), always possible (generous)
  | dissolve (s : St) (h : s.na = .sitting) :                         -- art 10(24): five-year term ends
      Env sem s { s with na := .dissolved,
                         speaker := sem.speakerSurvives && s.speaker,
                         opp := sem.oppSurvives && s.opp }
  | election (s : St) (h : s.na = .dissolved) :                       -- art 15(8): results declared
      Env sem s { s with na := .elected, opp := sem.oppSurvives || s.opp }
  | naSpeaker (s : St) (h : s.na = .sitting) : Env sem s { s with speaker := true }  -- art 12(3) vacancy
  | oppLeader (s : St) (h : s.na = .sitting) : Env sem s { s with opp := true }      -- party names a leader
  | ncEnd (s : St) (h : s.nc = true) : Env sem s { s with nc := false, chair := false } -- art 10(24)
  | ncChair (s : St) (h : s.nc = true) : Env sem s { s with chair := true }          -- art 11(4) vacancy

/-- Acts of the Druk Gyalpo, exercised by the Council of Regency (art 2(8)). -/
inductive Act : St → St → Prop
  | interim (s : St) (h : s.na ≠ .sitting) :                         -- art 19(1)-(3)
      Act s { s with interim := true, pm := false }
  | summonNA (s : St) (h : s.na = .elected) :                         -- art 10(5), 12(3)-(4)
      Act s { s with na := .sitting, speaker := true, opp := true }
  | pm (s : St) (h : s.na = .sitting) :                               -- art 17(1), 19(6)
      Act s { s with pm := true, interim := false }
  | cj (s : St) : Act s { s with cj := true }                         -- art 21(4)
  | summonNC (s : St) (h : s.nc = false) :                            -- art 10(5), 11(4)-(5)
      Act s { s with nc := true, chair := true }

inductive Step (sem : Sem) : St → St → Prop
  | env {s t : St} : Env sem s t → Step sem s t
  | act {s t : St} : canAct sem.q s = true → Act s t → Step sem s t

inductive Reach (sem : Sem) : St → St → Prop
  | refl (s : St) : Reach sem s s
  | tail {s t u : St} : Reach sem s t → Step sem t u → Reach sem s u

/-- The Council can never act again, whatever happens. -/
def Locked (sem : Sem) (s : St) : Prop := ∀ t, Reach sem s t → canAct sem.q t = false

/-- Generic lock lemma: an invariant that rules out every Council act. -/
theorem locked_of_inv (sem : Sem) (I : St → Prop)
    (hno : ∀ s, I s → canAct sem.q s = false)
    (henv : ∀ s t, I s → Env sem s t → I t) :
    ∀ s, I s → Locked sem s := by
  intro s hs t hr
  have : I t := by
    induction hr with
    | refl => exact hs
    | tail _ hst ih =>
      cases hst with
      | env he => exact henv _ _ ih he
      | act hc _ => rw [hno _ ih] at hc; cases hc
  exact hno t this

/-- The regency as normally constituted, Assembly and Council in their terms. -/
def normal : St :=
  { royal := true, pm := true, cj := true, speaker := true, chair := true, opp := true,
    na := .sitting, nc := true, interim := false }

/-! ## 1. Strict reading: the Council disables itself by doing its art 19(2) duty -/

theorem strict_lock (sem : Sem) (hq : sem.q = .all) :
    ∀ s : St, s.pm = false → Locked sem s := by
  apply locked_of_inv sem (fun s => s.pm = false)
  · intro s h
    simp only [canAct, hq, count, h, decide_eq_false_iff_not]
    have := b_le s.royal; have := b_le s.cj; have := b_le s.speaker
    have := b_le s.chair; have := b_le s.opp; have := b_false; omega
  · intro s t h he
    cases he with
    | vacate x => cases x <;> simp [vac, h]
    | _ => simpa using h

/-- The state produced by the art 19(2) act itself is locked. -/
theorem strict_self_disabling (sem : Sem) (hq : sem.q = .all) (s : St) :
    Locked sem { s with interim := true, pm := false } :=
  strict_lock sem hq _ rfl

/-! ## 2. Majority of the six seats -/

/-- Without L, and with the Speaker's seat empty, the state just after the Interim Government is appointed is locked,
whether the Council needs all six seats or a majority of them. -/
theorem seats_lock_noS_noL (sem : Sem) (hq : sem.q ≠ .majInOffice)
    (hL : sem.oppSurvives = false) :
    ∀ s : St, s.pm = false → s.speaker = false → s.opp = false → s.na ≠ .sitting →
      Locked sem s := by
  intro s h1 h2 h3 h4
  apply locked_of_inv sem
    (fun s => s.pm = false ∧ s.speaker = false ∧ s.opp = false ∧ s.na ≠ .sitting)
  · rintro s ⟨a, c, d, _⟩
    have := b_le s.royal; have := b_le s.cj; have := b_le s.chair; have := b_false
    cases e : sem.q <;> first | exact absurd e hq | (simp only [canAct, count, a, c, d, decide_eq_false_iff_not]; omega)
  · rintro s t ⟨a, c, d, e⟩ he
    cases he with
    | vacate x => cases x <;> simp [vac, a, c, d, e]
    | dissolve h => exact absurd h e
    | election h => simp [a, c, d, hL]
    | naSpeaker h => exact absurd h e
    | oppLeader h => exact absurd h e
    | _ => simp [a, c, d, e]
  · exact ⟨h1, h2, h3, h4⟩

theorem maj_lock_noS_noL (sem : Sem) (hq : sem.q = .majSeats)
    (hL : sem.oppSurvives = false) :
    ∀ s : St, s.pm = false → s.speaker = false → s.opp = false → s.na ≠ .sitting →
      Locked sem s := seats_lock_noS_noL sem (by simp [hq]) hL

/-- For every reading of S and L, whether the Assembly sits or not: once the Prime Minister has
    resigned, the Chief Justice's seat is empty and the National Council is between terms,
    the Council is locked, whether it needs all six seats or a majority of them. -/
theorem seats_lock_any (sem : Sem) (hq : sem.q ≠ .majInOffice) :
    ∀ s : St, s.pm = false → s.cj = false → s.chair = false → s.nc = false → Locked sem s := by
  intro s h1 h2 h3 h4
  apply locked_of_inv sem (fun s => s.pm = false ∧ s.cj = false ∧ s.chair = false ∧ s.nc = false)
  · rintro s ⟨a, c, d, _⟩
    have := b_le s.royal; have := b_le s.speaker; have := b_le s.opp; have := b_false
    cases e : sem.q <;> first | exact absurd e hq | (simp only [canAct, count, a, c, d, decide_eq_false_iff_not]; omega)
  · rintro s t ⟨a, c, d, e⟩ he
    cases he with
    | vacate x => cases x <;> simp [vac, a, c, d, e]
    | ncChair h => rw [e] at h; cases h
    | _ => simp [a, c, d, e]
  · exact ⟨h1, h2, h3, h4⟩

theorem maj_lock_any (sem : Sem) (hq : sem.q = .majSeats) :
    ∀ s : St, s.pm = false → s.cj = false → s.chair = false → s.nc = false →
      s.na ≠ .sitting → Locked sem s :=
  fun s h1 h2 h3 h4 _ => seats_lock_any sem (by simp [hq]) s h1 h2 h3 h4

/-- Witness states for one general election during a regency. -/
def sDiss (sem : Sem) : St :=
  { royal := true, pm := true, cj := true, speaker := sem.speakerSurvives && true, chair := true,
    opp := sem.oppSurvives && true, na := .dissolved, nc := true, interim := false }
/-- Just after the Council performs its art 19(2) duty (the Prime Minister resigns). -/
def afterInterim (sem : Sem) : St :=
  { royal := true, pm := false, cj := true, speaker := sem.speakerSurvives && true, chair := true,
    opp := sem.oppSurvives && true, na := .dissolved, nc := true, interim := true }
def sElec (sem : Sem) : St :=
  { royal := true, pm := false, cj := true, speaker := sem.speakerSurvives && true, chair := true,
    opp := sem.oppSurvives || (sem.oppSurvives && true), na := .elected, nc := true, interim := true }
def sSit : St :=
  { royal := true, pm := false, cj := true, speaker := true, chair := true,
    opp := true, na := .sitting, nc := true, interim := true }

/-- Exact: the Council can come to do its art 19(2) duty iff it does not need all six seats, or both the Speaker and
the Leader of the Opposition stay in office through dissolution. -/
theorem duty_reach_iff (sem : Sem) : Reach sem normal (afterInterim sem) ↔
    sem.q ≠ .all ∨ (sem.speakerSurvives = true ∧ sem.oppSurvives = true) := by
  constructor
  · intro r
    apply Classical.byContradiction
    intro hno
    have hq : sem.q = .all := Classical.byContradiction fun h => hno (.inl h)
    have hSL : sem.speakerSurvives = false ∨ sem.oppSurvives = false := by
      cases hS : sem.speakerSurvives <;> cases hL : sem.oppSurvives <;> simp_all
    have inv : ∀ t, Reach sem normal t → t.interim = false ∧ (t.na ≠ .sitting →
        (sem.speakerSurvives = false ∧ t.speaker = false) ∨ (sem.oppSurvives = false ∧ t.opp = false)) := by
      intro t r
      induction r with
      | refl => simp [normal]
      | tail _ st ih =>
        cases st with
        | env he => cases he with
          | vacate x => cases x <;> simp_all [vac]; all_goals (intro h; rcases ih.2 h with h | h <;> simp [h])
          | _ => first | (simp_all; done) | (rcases hSL with h | h <;> simp_all)
        | act hc ha => cases ha with
          | interim h =>
            exfalso
            rename_i s _
            have := b_le s.royal; have := b_le s.pm; have := b_le s.cj; have := b_le s.chair
            have := b_le s.speaker; have := b_le s.opp
            simp only [canAct, hq, count] at hc
            replace hc := of_decide_eq_true hc
            rcases ih.2 h with ⟨_, e⟩ | ⟨_, e⟩ <;>
              (have h0 := b_false; have h1 := congrArg b e; omega)
          | _ => simp_all
    have := (inv _ r).1
    simp [afterInterim] at this
  · intro h
    have r1 : Reach sem normal (sDiss sem) :=
      Reach.tail (Reach.refl _) (Step.env (Env.dissolve normal rfl))
    refine Reach.tail r1 (Step.act ?_ (Act.interim (sDiss sem) (by simp [sDiss])))
    rcases h with h | ⟨hS, hL⟩
    · cases e : sem.q
      · exact absurd e h
      all_goals (simp [canAct, count, b, sDiss]; omega)
    · cases e : sem.q <;> simp [canAct, count, b, sDiss, hS, hL]

theorem duty_reach (sem : Sem) (hq : sem.q = .majSeats) :
    Reach sem normal (afterInterim sem) := (duty_reach_iff sem).2 (.inl (by simp [hq]))

/-- Majority of six, no S, no L: performing the art 19(2) duty locks the Council for ever. -/
theorem maj_noS_noL_duty_locks (sem : Sem) (hq : sem.q = .majSeats)
    (hS : sem.speakerSurvives = false) (hL : sem.oppSurvives = false) :
    Reach sem normal (afterInterim sem) ∧ Locked sem (afterInterim sem) :=
  ⟨duty_reach sem hq,
   maj_lock_noS_noL sem hq hL _ rfl (by simp [afterInterim, hS]) (by simp [afterInterim, hL])
     (by simp [afterInterim])⟩

/-- With S or L, the same general election can be completed (majority of six): the Council does its art 19(2) duty
    and from there comes back to its normal state. (An earlier statement said only that the normal state is reached
    from itself, which holds without any step.) -/
theorem maj_cycle (sem : Sem) (hq : sem.q = .majSeats)
    (hSL : sem.speakerSurvives = true ∨ sem.oppSurvives = true) :
    Reach sem normal (afterInterim sem) ∧ Reach sem (afterInterim sem) normal := by
  refine ⟨duty_reach sem hq, ?_⟩
  have r3 : Reach sem (afterInterim sem) (sElec sem) :=
    Reach.tail (Reach.refl _) (Step.env (Env.election (afterInterim sem) rfl))
  have r4 : Reach sem (afterInterim sem) sSit :=
    Reach.tail r3 (Step.act (by
      rcases hSL with h | h <;> simp [canAct, hq, count, b, sElec, h] <;>
        cases sem.speakerSurvives <;> cases sem.oppSurvives <;> simp)
      (Act.summonNA (sElec sem) rfl))
  exact Reach.tail r4 (Step.act (by simp [canAct, hq, count, b, sSit]) (Act.pm sSit rfl))

/-- All six or a majority of six, any S and L: one more empty seat during the interim (the Chief Justice)
    plus a National Council between terms already locks the Council. -/
theorem seats_any_locks_witness (sem : Sem) (hq : sem.q ≠ .majInOffice) :
    Locked sem { afterInterim sem with cj := false, chair := false, nc := false } :=
  seats_lock_any sem hq _ rfl rfl rfl rfl

theorem maj_any_locks_witness (sem : Sem) (hq : sem.q = .majSeats) :
    Locked sem { afterInterim sem with cj := false, chair := false, nc := false } :=
  seats_any_locks_witness sem (by simp [hq])

/-! ## 3. Majority of members in office: every state recovers, but one member can hold
    every Royal Prerogative -/

theorem maj_in_office_recovers (sem : Sem) (hq : sem.q = .majInOffice) (s : St) :
    Reach sem s normal := by
  have ca : ∀ t : St, t.royal = true → canAct sem.q t = true := by
    intro t h; simp [canAct, hq, count, b, h]; omega
  -- royal seat, then Chief Justice, then National Council chair
  let a1 : St := { s with royal := true }
  let a2 : St := { a1 with cj := true }
  have r2 : Reach sem s a2 :=
    Reach.tail (Reach.tail (Reach.refl _) (Step.env (Env.privy s)))
      (Step.act (ca a1 rfl) (Act.cj a1))
  let a3 : St := { a2 with nc := true, chair := true }
  have r3 : Reach sem s a3 := by
    cases hnc : s.nc with
    | false => exact Reach.tail r2 (Step.act (ca a2 rfl) (Act.summonNC a2 (by simp [a2, a1, hnc])))
    | true =>
      have : a3 = { a2 with chair := true } := by simp [a3, a2, a1, hnc]
      rw [this]; exact Reach.tail r2 (Step.env (Env.ncChair a2 (by simp [a2, a1, hnc])))
  -- bring the Assembly to a sitting with Speaker and Opposition Leader
  let a4 : St := { a3 with na := .sitting, speaker := true, opp := true }
  have r4 : Reach sem s a4 := by
    cases hna : s.na with
    | sitting =>
      have r := Reach.tail (Reach.tail r3 (Step.env (Env.naSpeaker a3 (by simp [a3, a2, a1, hna]))))
        (Step.env (Env.oppLeader { a3 with speaker := true } (by simp [a3, a2, a1, hna])))
      have : a4 = { { a3 with speaker := true } with opp := true } := by
        simp [a4, a3, a2, a1, hna]
      rw [this]; exact r
    | dissolved =>
      let b1 : St := { a3 with na := .elected, opp := sem.oppSurvives || a3.opp }
      have rb : Reach sem s b1 := Reach.tail r3 (Step.env (Env.election a3 (by simp [a3, a2, a1, hna])))
      have r := Reach.tail rb (Step.act (ca b1 rfl) (Act.summonNA b1 rfl))
      have : a4 = { b1 with na := .sitting, speaker := true, opp := true } := by simp [a4, b1]
      rw [this]; exact r
    | elected =>
      exact Reach.tail r3 (Step.act (ca a3 rfl) (Act.summonNA a3 (by simp [a3, a2, a1, hna])))
  have r5 := Reach.tail r4 (Step.act (ca a4 rfl) (Act.pm a4 rfl))
  have : ({ a4 with pm := true, interim := false } : St) = normal := by
    simp [a4, a3, a2, a1, normal]
  exact this ▸ r5

/-- Under that reading a Council with one member (the Privy Council's nominee) can act. -/
theorem one_member_acts (sem : Sem) (hq : sem.q = .majInOffice) :
    canAct sem.q { normal with pm := false, cj := false, speaker := false, chair := false,
                               opp := false } = true := by
  simp [canAct, hq, count, b, normal]

/-- Exact (majority of six): the art 19(2) duty locks the Council iff neither the Speaker nor the Leader of the
Opposition stays in office through dissolution. The planted fault is either of them staying. -/
theorem maj_duty_locks_iff (sem : Sem) (hq : sem.q = .majSeats) :
    Locked sem (afterInterim sem) ↔ sem.speakerSurvives = false ∧ sem.oppSurvives = false := by
  constructor
  · intro h
    have := h _ (Reach.refl _)
    revert this
    cases hS : sem.speakerSurvives <;> cases hL : sem.oppSurvives <;> simp [canAct, hq, count, b, afterInterim, hS, hL]
  · rintro ⟨hS, hL⟩
    exact (maj_noS_noL_duty_locks sem hq hS hL).2

/-- Exact (majority of six): from the state after the art 19(2) duty the Council can come back to its normal state iff
the Speaker or the Leader of the Opposition stays in office through dissolution. -/
theorem maj_cycle_iff (sem : Sem) (hq : sem.q = .majSeats) :
    Reach sem (afterInterim sem) normal ↔ sem.speakerSurvives = true ∨ sem.oppSurvives = true := by
  refine ⟨fun r => ?_, fun h => (maj_cycle sem hq h).2⟩
  apply Classical.byContradiction
  intro h
  have := (maj_duty_locks_iff sem hq).2 (by
    cases hS : sem.speakerSurvives <;> cases hL : sem.oppSurvives <;> simp_all) _ r
  simp [canAct, hq, count, b, normal] at this

/-- The two readings side by side: three members are left without the Speaker, four with. -/
theorem seats_left :
    count (afterInterim ⟨.majSeats, false, false⟩) = 3 ∧ canAct .majSeats (afterInterim ⟨.majSeats, false, false⟩) = false ∧
    count (afterInterim ⟨.majSeats, true, false⟩) = 4 ∧ canAct .majSeats (afterInterim ⟨.majSeats, true, false⟩) = true := by
  decide

end Cases.BhutanRegency
