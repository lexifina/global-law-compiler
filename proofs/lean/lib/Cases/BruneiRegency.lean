/-! Brunei: Succession and Regency Proclamation 1959 (SRP) ss.11, 13, 14, 29 and
Constitution art 7(1): who can convene the body before which a Regent must swear,
in every state after a Sultan under 18 accedes. Text 2021 (S 23/2021) vs 2024 (S 43/2024). -/

namespace Cases.BruneiRegency

inductive Txt | t2021 | t2024 deriving DecidableEq

structure St where
  sultanAdult : Bool   -- reigning Sultan of full age and capable of acting himself
  interim     : Bool   -- Interim Period running (SRP s.12(1))
  s32Adult    : Bool   -- a living adult "lawful Successor declared under s.3(2)"
  regent      : Bool   -- a Regent (s.11) or Council of Regency sworn and in office
  pc          : Bool   -- Privy Council lawfully in session
  cosHead     : Bool   -- Council of Succession has a President or Vice-President (s.6(5))
  cos         : Bool   -- Council of Succession lawfully in session for general business
deriving DecidableEq, Repr

/-- someone performs the State functions -/
def performer (s : St) : Bool := s.sultanAdult || (s.interim && s.s32Adult) || s.regent

/-- PC summoners: Const. art 7(1)(a),(b); SRP s.29(1),(2) (2021: also the s.3(2) Successor
    and the senior male Regent; 2024: only the Deputy Sultan during the Interim Period). -/
def canSummonPC : Txt → St → Bool
  | .t2021, s => s.sultanAdult || (s.interim && performer s) || s.s32Adult || s.regent
  | .t2024, s => s.sultanAdult || (s.interim && performer s)

/-- lawful acts. Oath (s.14) and appointment of a Council of Regency (ss.11(4), 13(2)) need
    the PC in session (2021) or the Council of Succession in session (2024). -/
inductive Step : Txt → St → St → Prop
  | summonPC {t s} : canSummonPC t s = true → Step t s { s with pc := true }
  | swear21 {s} : s.pc = true → Step .t2021 s { s with regent := true }
  | conveneCoS {s} : s.cosHead = true → Step .t2024 s { s with cos := true }
  | swear24 {s} : s.cos = true → Step .t2024 s { s with regent := true }

inductive Reach (t : Txt) : St → St → Prop
  | refl s : Reach t s s
  | tail {a b c} : Reach t a b → Step t b c → Reach t a c

/-- the state right after a minor accedes: nobody sworn, no session, no Interim Period,
    and (lemma `minor_needs_no_s32` below) no adult s.3(2) Successor. -/
def minorStart (s : St) : Prop :=
  s.sultanAdult = false ∧ s.interim = false ∧ s.s32Adult = false ∧ s.regent = false ∧
  s.pc = false ∧ s.cos = false

/-- Succession at a demise: the heir is the s.3(2) Successor if he is alive, otherwise
    the s.3(4) line. A minor accedes only if no adult s.3(2) Successor was alive, and the
    s.3(2) slot is empty after the accession (he has acceded, or was not alive). -/
structure Demise where
  s32Alive : Bool
  s32Adult : Bool
  lineHeirAdult : Bool

def heirAdult (d : Demise) : Bool := if d.s32Alive then d.s32Adult else d.lineHeirAdult
def s32AdultAfter (_ : Demise) : Bool := false   -- the declared Successor acceded or was dead

theorem minor_needs_no_s32 (d : Demise) (h : heirAdult d = false) :
    ¬ (d.s32Alive = true ∧ d.s32Adult = true) ∧ s32AdultAfter d = false := by
  cases d with
  | mk a b c => cases a <;> cases b <;> simp_all [heirAdult, s32AdultAfter]

/-- 2021 text: the lock invariant is closed under every lawful act. -/
def lock21 (s : St) : Prop :=
  s.sultanAdult = false ∧ s.interim = false ∧ s.s32Adult = false ∧ s.regent = false ∧ s.pc = false

theorem lock21_step {s s'} (h : lock21 s) (st : Step .t2021 s s') : lock21 s' := by
  obtain ⟨h1, h2, h3, h4, h5⟩ := h
  cases st with
  | summonPC hc => simp [canSummonPC, performer, h1, h2, h3, h4] at hc
  | swear21 hp => simp [h5] at hp

/-- Exact (2021 text), from every state: someone can come to perform the State functions iff someone performs them
already, the Privy Council is in session, or there is an adult s.3(2) Successor to summon it. -/
theorem reach2021_iff (s : St) :
    (∃ s', Reach .t2021 s s' ∧ performer s' = true) ↔ performer s = true ∨ s.pc = true ∨ s.s32Adult = true := by
  constructor
  · rintro ⟨s', r, h⟩
    apply Classical.byContradiction
    intro hno
    have inv : performer s' = false ∧ s'.pc = false ∧ s'.s32Adult = false := by
      clear h
      induction r with
      | refl => simpa using hno
      | tail _ st ih =>
        cases st with
        | summonPC hc => simp_all [canSummonPC, performer]
        | swear21 hp => simp_all
    rw [inv.1] at h; cases h
  · rintro (h | h | h)
    · exact ⟨s, Reach.refl s, h⟩
    · exact ⟨_, Reach.tail (Reach.refl s) (Step.swear21 h), by simp [performer]⟩
    · exact ⟨_, Reach.tail (Reach.tail (Reach.refl s) (Step.summonPC (by simp [canSummonPC, h]))) (Step.swear21 rfl),
        by simp [performer]⟩

/-- Theorem 1 (2021 text): after any minor's accession, no sequence of lawful acts ever
    produces a performer of the State functions (until the Sultan comes of age). -/
theorem lock2021 {s s'} (h0 : minorStart s) (r : Reach .t2021 s s') : performer s' = false := by
  obtain ⟨h1, h2, h3, h4, h5, _⟩ := h0
  refine Bool.eq_false_iff.2 fun h => ?_
  simpa [performer, h1, h2, h3, h4, h5] using (reach2021_iff s).1 ⟨s', r, h⟩

/-- Theorem 2 (2024 text, open case): with a CoS President or Vice-President in office,
    a sworn Regent is reached in two lawful acts. -/
theorem open2024_any {s} (hh : s.cosHead = true) :
    ∃ s', Reach .t2024 s s' ∧ performer s' = true := by
  let s1 : St := { s with cos := true }
  let s2 : St := { s1 with regent := true }
  refine ⟨s2, ?_, ?_⟩
  · exact Reach.tail (Reach.tail (Reach.refl s) (Step.conveneCoS hh)) (Step.swear24 rfl)
  · simp [s2, s1, performer]

/-- The same for the start of a minority. -/
theorem open2024 {s} (_h0 : minorStart s) (hh : s.cosHead = true) :
    ∃ s', Reach .t2024 s s' ∧ performer s' = true := open2024_any hh

/-- Theorem 3 (2024 text, residual case): with neither officer, the lock persists. -/
def lock24 (s : St) : Prop :=
  s.sultanAdult = false ∧ s.interim = false ∧ s.regent = false ∧ s.cosHead = false ∧ s.cos = false

theorem lock24_step {s s'} (h : lock24 s) (st : Step .t2024 s s') : lock24 s' := by
  obtain ⟨h1, h2, h3, h4, h5⟩ := h
  cases st with
  | summonPC hc => exact ⟨h1, h2, h3, h4, h5⟩
  | conveneCoS hc => simp [h4] at hc
  | swear24 hc => simp [h5] at hc

/-- Exact (2024 text), from every state: someone can come to perform the State functions iff someone performs them
already, or the Council of Succession is in session or has a President or Vice-President to convene it. -/
theorem reach2024_any_iff (s : St) :
    (∃ s', Reach .t2024 s s' ∧ performer s' = true) ↔ performer s = true ∨ s.cos = true ∨ s.cosHead = true := by
  constructor
  · rintro ⟨s', r, h⟩
    apply Classical.byContradiction
    intro hno
    have inv : performer s' = false ∧ s'.cos = false ∧ s'.cosHead = false := by
      clear h
      induction r with
      | refl => simpa using hno
      | tail _ st ih =>
        cases st with
        | summonPC hc => simp_all [performer]
        | conveneCoS hc => simp_all
        | swear24 hp => simp_all
    rw [inv.1] at h; cases h
  · rintro (h | h | h)
    · exact ⟨s, Reach.refl s, h⟩
    · exact ⟨_, Reach.tail (Reach.refl s) (Step.swear24 h), by simp [performer]⟩
    · exact open2024_any h

theorem residual2024 {s s'} (h0 : minorStart s) (hh : s.cosHead = false)
    (r : Reach .t2024 s s') : performer s' = false := by
  obtain ⟨h1, h2, _, h4, _, h6⟩ := h0
  refine Bool.eq_false_iff.2 fun h => ?_
  simpa [performer, h1, h2, h4, h6, hh] using (reach2024_any_iff s).1 ⟨s', r, h⟩

/-- Mutation: if a minor Sultan's own authority could summon the PC (lenient reading of
    art 7(1)(a)), the 2021 lock disappears: the invariant is not closed. -/
def canSummonLenient (s : St) : Bool := canSummonPC .t2021 s || !s.sultanAdult
theorem mutation_lenient : ∃ s, lock21 s ∧ canSummonLenient s = true :=
  ⟨⟨false,false,false,false,false,false,false⟩, ⟨rfl,rfl,rfl,rfl,rfl⟩, rfl⟩

/-- Exact (2024 text): after a minor's accession someone can come to perform the State functions iff the Council of
Succession has a President or Vice-President. -/
theorem reach2024_iff {s} (h0 : minorStart s) :
    (∃ s', Reach .t2024 s s' ∧ performer s' = true) ↔ s.cosHead = true := by
  constructor
  · rintro ⟨s', r, h⟩
    cases hh : s.cosHead
    · rw [residual2024 h0 hh r] at h; cases h
    · rfl
  · exact open2024 h0

/-- The starting state occurs, with and without the officers. -/
theorem minorStart_witness (c : Bool) : minorStart ⟨false,false,false,false,false,c,false⟩ := by
  cases c <;> unfold minorStart <;> decide

end Cases.BruneiRegency
