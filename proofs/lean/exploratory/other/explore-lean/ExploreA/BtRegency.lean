-- proof-id: pf-d2fd7102b4bb
import Cases.BhutanRegency
/-! Bhutan, Constitution 2008, arts 2(7)-(8) and 19: the Council of Regency and the Interim Government. The model, with
the articles quoted at each rule, and the proofs are in `proofs/lean/lib/Cases/BhutanRegency.lean`; this file states the
results. -/
namespace BtRegency
open Cases.BhutanRegency
/-- Generic lock lemma: an invariant that rules out every Council act. -/
theorem locked_of_inv (sem : Sem) (I : St → Prop)
    (hno : ∀ s, I s → canAct sem.q s = false)
    (henv : ∀ s t, I s → Env sem s t → I t) :
    ∀ s, I s → Locked sem s := by
  first | exact Cases.BhutanRegency.locked_of_inv | (apply Cases.BhutanRegency.locked_of_inv <;> assumption)

theorem strict_lock (sem : Sem) (hq : sem.q = .all) :
    ∀ s : St, s.pm = false → Locked sem s := by
  first | exact Cases.BhutanRegency.strict_lock | (apply Cases.BhutanRegency.strict_lock <;> assumption)

/-- The state produced by the art 19(2) act itself is locked. -/
theorem strict_self_disabling (sem : Sem) (hq : sem.q = .all) (s : St) :
    Locked sem { s with interim := true, pm := false } := by
  first | exact Cases.BhutanRegency.strict_self_disabling | (apply Cases.BhutanRegency.strict_self_disabling <;> assumption)

/-- Without L, and with the Speaker's seat empty, the state just after the Interim Government is appointed is locked. -/
theorem maj_lock_noS_noL (sem : Sem) (hq : sem.q = .majSeats)
    (hL : sem.oppSurvives = false) :
    ∀ s : St, s.pm = false → s.speaker = false → s.opp = false → s.na ≠ .sitting →
      Locked sem s := by
  first | exact Cases.BhutanRegency.maj_lock_noS_noL | (apply Cases.BhutanRegency.maj_lock_noS_noL <;> assumption)

/-- For every reading of S and L: once the Assembly is not sitting, the Prime Minister has
    resigned, the Chief Justice's seat is empty and the National Council is between terms,
    the Council is locked. -/
theorem maj_lock_any (sem : Sem) (hq : sem.q = .majSeats) :
    ∀ s : St, s.pm = false → s.cj = false → s.chair = false → s.nc = false →
      s.na ≠ .sitting → Locked sem s := by
  first | exact Cases.BhutanRegency.maj_lock_any | (apply Cases.BhutanRegency.maj_lock_any <;> assumption)

theorem duty_reach (sem : Sem) (hq : sem.q = .majSeats) :
    Reach sem normal (afterInterim sem) := by
  first | exact Cases.BhutanRegency.duty_reach | (apply Cases.BhutanRegency.duty_reach <;> assumption)

/-- Majority of six, no S, no L: performing the art 19(2) duty locks the Council for ever. -/
theorem maj_noS_noL_duty_locks (sem : Sem) (hq : sem.q = .majSeats)
    (hS : sem.speakerSurvives = false) (hL : sem.oppSurvives = false) :
    Reach sem normal (afterInterim sem) ∧ Locked sem (afterInterim sem) := by
  first | exact Cases.BhutanRegency.maj_noS_noL_duty_locks | (apply Cases.BhutanRegency.maj_noS_noL_duty_locks <;> assumption)

/-- With S or L, the same general election can be completed (majority of six). -/
theorem maj_cycle (sem : Sem) (hq : sem.q = .majSeats)
    (hSL : sem.speakerSurvives = true ∨ sem.oppSurvives = true) :
    Reach sem normal (afterInterim sem) ∧ Reach sem (afterInterim sem) normal := by
  first | exact Cases.BhutanRegency.maj_cycle | (apply Cases.BhutanRegency.maj_cycle <;> assumption)

/-- Majority of six, any S and L: one more empty seat during the interim (the Chief Justice)
    plus a National Council between terms already locks the Council. -/
theorem maj_any_locks_witness (sem : Sem) (hq : sem.q = .majSeats) :
    Locked sem { afterInterim sem with cj := false, chair := false, nc := false } := by
  first | exact Cases.BhutanRegency.maj_any_locks_witness | (apply Cases.BhutanRegency.maj_any_locks_witness <;> assumption)

theorem maj_in_office_recovers (sem : Sem) (hq : sem.q = .majInOffice) (s : St) :
    Reach sem s normal := by
  first | exact Cases.BhutanRegency.maj_in_office_recovers | (apply Cases.BhutanRegency.maj_in_office_recovers <;> assumption)

/-- Under that reading a Council with one member (the Privy Council's nominee) can act. -/
theorem one_member_acts (sem : Sem) (hq : sem.q = .majInOffice) :
    canAct sem.q { normal with pm := false, cj := false, speaker := false, chair := false,
                               opp := false } = true := by
  first | exact Cases.BhutanRegency.one_member_acts | (apply Cases.BhutanRegency.one_member_acts <;> assumption)

/-- Exact (majority of six): the art 19(2) duty locks the Council iff neither the Speaker nor the Leader of the
Opposition stays in office through dissolution. The planted fault is either of them staying. -/
theorem maj_duty_locks_iff (sem : Sem) (hq : sem.q = .majSeats) :
    Locked sem (afterInterim sem) ↔ sem.speakerSurvives = false ∧ sem.oppSurvives = false := by
  first | exact Cases.BhutanRegency.maj_duty_locks_iff | (apply Cases.BhutanRegency.maj_duty_locks_iff <;> assumption)

/-- The two readings side by side: three members are left without the Speaker, four with. -/
theorem seats_left :
    count (afterInterim ⟨.majSeats, false, false⟩) = 3 ∧ canAct .majSeats (afterInterim ⟨.majSeats, false, false⟩) = false ∧
    count (afterInterim ⟨.majSeats, true, false⟩) = 4 ∧ canAct .majSeats (afterInterim ⟨.majSeats, true, false⟩) = true := by
  first | exact Cases.BhutanRegency.seats_left | (apply Cases.BhutanRegency.seats_left <;> assumption)

end BtRegency

#print axioms BtRegency.locked_of_inv
#print axioms BtRegency.strict_lock
#print axioms BtRegency.strict_self_disabling
#print axioms BtRegency.maj_lock_noS_noL
#print axioms BtRegency.maj_lock_any
#print axioms BtRegency.duty_reach
#print axioms BtRegency.maj_noS_noL_duty_locks
#print axioms BtRegency.maj_cycle
#print axioms BtRegency.maj_any_locks_witness
#print axioms BtRegency.maj_in_office_recovers
#print axioms BtRegency.one_member_acts
#print axioms BtRegency.maj_duty_locks_iff
#print axioms BtRegency.seats_left
