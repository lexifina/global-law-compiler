-- proof-id: pf-dafc57673988
import WllLemmas.FirstTime
open WllLemmas.FirstTime

/-!
le131-7r (supersedes le131-7). NZ Parental Leave and Employment Protection Act 1987 (1987 No 129)
ss72B, 72C as amended by 2016 No 8 ss78-79, read with Care of Children Act 2004 (CoCA) ss16, 17.
Domain: EVERY history of a child whose parents (the employee and the spouse or partner) are
guardians jointly under CoCA s17(1). Days are arbitrary naturals; every event is arbitrary.
Nothing below fixes a value: the status of the partner is derived from the events.
-/

/-- One history. Every field is free. -/
structure History where
  /-- s72B(1) 'after the employee gives notice to his or her employer of a wish to take
  parental leave' -/
  notice : Nat
  /-- s72B(1)(a) 'the employee dies' -/
  death : Option Nat
  /-- CoCA s17(5) 'This section is subject to sections 18 to 34 ... an order (relating to
  guardianship ...)': day of any order under ss18-34 that leaves the partner sole guardian -/
  soleOrder : Option Nat
  /-- s72B(1)(b) 'the spouse or partner ... has permanent primary responsibility for the care,
  development, and upbringing of the child, to the exclusion of the employee', each day -/
  ppr : Nat → Prop
  /-- s72C(1)(b) 'the date on which the bereavement leave of the spouse or partner expires
  (if any)' -/
  bereavementEnd : Option Nat
  /-- s72B(3A)(a) 'meets the parental leave payment threshold test' -/
  threshold : Prop
  /-- s72B(3A)(b) 'stops working ... for the period in relation to which the parental leave
  payments are made' -/
  stops : Prop
  /-- s72B(3A)(c) 'gives reasonable notice to the department' -/
  reasonableNotice : Prop

/-- CoCA s17(1) 'The father and the mother of a child are guardians jointly of the child';
s17(4) 'On the death of the father or the mother, the surviving parent ... is the sole guardian';
s17(5) orders under ss18-34. The partner is sole guardian on day t only through one of those. -/
def partnerSole (h : History) (t : Nat) : Prop :=
  (∃ d, h.death = some d ∧ d ≤ t) ∨ (∃ o, h.soleOrder = some o ∧ o ≤ t)

/-- CoCA s16(3) 'A guardian of a child may exercise (or continue to exercise) the duties, powers,
rights, and responsibilities of a guardian ... whether or not the child lives with the guardian':
guardianship status does not depend on who has day-to-day care. -/
theorem status_ignores_care (h : History) (p : Nat → Prop) :
    partnerSole { h with ppr := p } = partnerSole h := rfl

/-- s72B(1)(b), (3A) 'if, and only if', (5) 'subject to subsections (3) and (3A)': the partner may
succeed to the payment on the non-death trigger. -/
def succeedsByCare (h : History) : Prop :=
  (∃ t, h.notice < t ∧ becomes h.ppr t) ∧ h.threshold ∧ h.stops ∧ h.reasonableNotice

/-- s72C(1)(a) 'the date of the death of the employee ... or the date when the spouse or partner
becomes sole guardian, as the case may be' -/
def limbA (h : History) (a : Nat) : Prop :=
  h.death = some a ∨ becomes (partnerSole h) a

/-- s72C(1) 'The date of succession ... is the later of' (a) and (b) '(if any)'. -/
def successionDate (h : History) (d : Nat) : Prop :=
  ∃ a, limbA h a ∧ d = (match h.bereavementEnd with | some b => max a b | none => a)

/-- s72C(2) 'includes an amount for the period from the date of succession if the notice to the
department referred to in section 72B(3A) is received on or after that date'. -/
def arrearsFrom (h : History) (received d : Nat) : Prop :=
  successionDate h d ∧ d ≤ received

/-- Over every history: s72C(1) yields a date exactly when the employee dies or an order under
CoCA ss18-34 makes the partner sole guardian. Care arrangements play no part. -/
theorem date_iff (h : History) :
    (∃ d, successionDate h d) ↔ (h.death ≠ none ∨ h.soleOrder ≠ none) := by
  constructor
  · rintro ⟨d, a, ha, _⟩
    rcases ha with hd | ⟨hs, _⟩
    · exact Or.inl (by simp [hd])
    · rcases hs with ⟨x, hx, _⟩ | ⟨o, ho, _⟩
      · exact Or.inl (by simp [hx])
      · exact Or.inr (by simp [ho])
  · intro hev
    have ha : ∃ a, limbA h a := by
      rcases hev with hd | ho
      · cases hx : h.death with
        | none => exact absurd hx hd
        | some x => exact ⟨x, Or.inl hx⟩
      · cases hx : h.soleOrder with
        | none => exact absurd hx ho
        | some o =>
          obtain ⟨a, ha⟩ := exists_becomes_of (partnerSole h) o (Or.inr ⟨o, hx, Nat.le_refl o⟩)
          exact ⟨a, Or.inr ha⟩
    obtain ⟨a, ha⟩ := ha
    exact ⟨_, a, ha, rfl⟩

/-- The gap, over every history: a partner who succeeds on the s72B(1)(b) care trigger has no
s72C(1) date, and so no s72C(2) arrears period for ANY receipt day, exactly when the employee
neither dies nor is displaced as guardian by an order, i.e. while both remain joint guardians. -/
theorem undated_iff (h : History) :
    (succeedsByCare h ∧ ¬ ∃ d, successionDate h d) ↔
      (succeedsByCare h ∧ h.death = none ∧ h.soleOrder = none) := by
  rw [date_iff]
  constructor
  · rintro ⟨hs, hn⟩
    exact ⟨hs, Classical.byContradiction fun c => hn (Or.inl c),
      Classical.byContradiction fun c => hn (Or.inr c)⟩
  · rintro ⟨hs, hd, ho⟩
    exact ⟨hs, fun c => c.elim (fun x => x hd) (fun x => x ho)⟩

theorem no_arrears (h : History) (received : Nat) (hd : h.death = none)
    (ho : h.soleOrder = none) : ¬ ∃ d, arrearsFrom h received d := by
  rintro ⟨d, hdate, _⟩
  exact ((date_iff h).1 ⟨d, hdate⟩).elim (fun x => x hd) (fun x => x ho)

/-- Non-vacuous for every notice day and every later care day: some history of joint guardians
succeeds on the care trigger with no succession date (and no arrears for any receipt day). -/
theorem witness (n t : Nat) (hnt : n < t) :
    ∃ h : History, h.notice = n ∧ becomes h.ppr t ∧ succeedsByCare h ∧
      (¬ ∃ d, successionDate h d) ∧ ∀ r, ¬ ∃ d, arrearsFrom h r d := by
  let h : History := ⟨n, none, none, fun s => t ≤ s, none, True, True, True⟩
  have hb : becomes h.ppr t :=
    ⟨Nat.le_refl t, fun s hs hle => absurd (Nat.lt_of_lt_of_le hs hle) (Nat.lt_irrefl s)⟩
  have hs : succeedsByCare h := ⟨⟨t, hnt, hb⟩, trivial, trivial, trivial⟩
  exact ⟨h, rfl, hb, hs, ((undated_iff h).2 ⟨hs, rfl, rfl⟩).2,
    fun r => no_arrears h r rfl rfl⟩

/-- The 2006 text (2006 No 20 s44) had the same event in both places: s72B(1)(b) 'the spouse or
partner becomes the sole guardian of the child'. Under it every successor had a date. -/
def succeeds2006 (h : History) : Prop :=
  (∃ t, h.notice < t ∧ becomes (partnerSole h) t) ∧ h.threshold ∧ h.stops ∧ h.reasonableNotice

/-- The event alone gives the date, whatever its day and whether or not the other conditions of the claim are met. -/
theorem dated_of_sole (h : History) (hs : ∃ t, becomes (partnerSole h) t) : ∃ d, successionDate h d :=
  let ⟨t, ht⟩ := hs
  ⟨_, t, Or.inr ht, rfl⟩

theorem dated_2006 (h : History) (hs : succeeds2006 h) : ∃ d, successionDate h d :=
  let ⟨⟨t, _, ht⟩, _⟩ := hs
  dated_of_sole h ⟨t, ht⟩

/-- Had s79 of 2016 No 8 also replaced the s72C(1)(a) event with the s72B(1)(b) one, every
successor on the care trigger would have a date. -/
def limbA2016 (h : History) (a : Nat) : Prop := h.death = some a ∨ becomes h.ppr a

/-- Exact: with that event there is a date iff the employee dies or the partner has the care on some day. -/
theorem aligned_iff (h : History) :
    (∃ d a, limbA2016 h a ∧ d = (match h.bereavementEnd with | some b => max a b | none => a)) ↔
      (h.death ≠ none ∨ ∃ t, h.ppr t) := by
  constructor
  · rintro ⟨_, a, hd | hb, _⟩
    · exact .inl (by simp [hd])
    · exact .inr ⟨a, hb.1⟩
  · rintro (hd | ⟨t, ht⟩)
    · cases hx : h.death with
      | none => exact absurd hx hd
      | some x => exact ⟨_, x, .inl hx, rfl⟩
    · obtain ⟨a, ha⟩ := exists_becomes_of h.ppr t ht
      exact ⟨_, a, .inr ha, rfl⟩

theorem dated_if_aligned (h : History) (hs : succeedsByCare h) :
    ∃ d a, limbA2016 h a ∧ d = (match h.bereavementEnd with | some b => max a b | none => a) := by
  obtain ⟨⟨t, _, ht⟩, _⟩ := hs
  exact ⟨_, t, Or.inr ht, rfl⟩

#print axioms status_ignores_care
#print axioms date_iff
#print axioms undated_iff
#print axioms no_arrears
#print axioms witness
#print axioms dated_2006
#print axioms dated_if_aligned
