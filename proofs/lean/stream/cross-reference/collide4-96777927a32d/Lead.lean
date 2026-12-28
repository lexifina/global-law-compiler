-- proof-id: pf-494499cb4fb1
import WllLemmas.DeadReference

/-! WITHDRAWN 23 Dec 2026 as a statement about the law: the cited Regulation is law of the Isle of Man in its own right: article 3(1) of the Community Trade Mark Order 2014 (SD 2014/0087) says its provisions listed there "shall apply to the Island as part of the law of the Island", so its repeal in the Union does not end it there.
`lead` below is still true of the model, but its premise that nothing keeps the cited act alive is false; `corrected` states what holds.
Original note: collide4-96777927a32d: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
im statutory-documents/2014/sd-0090-community-trade-mark-regulations-2014 Regulation 4: cites Regulation (EC) No 207/2009 (CELEX 32009R0207), whose last day in force was 2017-09-30 (EU register; status repealed). It was replaced by 32017R1001 (in force from 2017-07-06); the successor's reference-transfer clause binds EU and member-state law, and im is not an EU member state; no saving clause in the successor names the cited act (a general saving clause exists). On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1970-01-01; t = 2026-12-19 (20806). citing = [0, 99999] (start not in the held record, 0; open end = no end date held). cited = [8839, 17439]. successor = [17353, 99999]. transfer = false (the successor's reference-transfer clause binds EU and member-state law, and im is not an EU member state). saved = false (no saving clause in the successor names the cited act (a general saving clause exists)).
Encoded: the days in force of the citing provision, the cited act and the successor, and whether a rule transfers the reference or saves the old act.
-/
namespace CollideLead
open WllLemmas.DeadReference

theorem reference_transfer (cited succ : Act) (transfer : Bool) (t : Nat)
    (hs : inForce succ t) (hd : cited.stop < t) :
    ¬ inForce (resolves cited succ transfer) t ↔ transfer = false :=
  WllLemmas.DeadReference.reference_transfer cited succ transfer t hs hd

theorem saving_clause (cited : Act) (saved : Bool) (t : Nat) (hd : cited.stop < t) :
    ¬ applies cited saved t ↔ saved = false :=
  WllLemmas.DeadReference.saving_clause cited saved t hd

theorem dead_reference_succession (citing cited succ : Act) (t : Nat)
    (hc : inForce citing t) (hs : inForce succ t) (hd : cited.stop < t) :
    inForce citing t ∧ ¬ inForce (resolves cited succ false) t ∧ ¬ applies cited false t :=
  (dead_iff citing cited succ false false t hc hs hd).mpr ⟨rfl, rfl⟩

def citing : Act := ⟨0, 99999⟩
def cited : Act := ⟨8839, 17439⟩
def succ : Act := ⟨17353, 99999⟩
def t : Nat := 20806

theorem lead : inForce citing t ∧ ¬ inForce (resolves cited succ false) t ∧ ¬ applies cited false t :=
  dead_reference_succession citing cited succ t (by unfold inForce; decide) (by unfold inForce; decide) (by decide)

/-- Exact form and control: a transfer rule or a saving clause, either one, would have kept the reference alive. -/
theorem lead_iff (transfer saved : Bool) :
    Dead citing cited succ transfer saved t ↔ transfer = false ∧ saved = false :=
  dead_iff citing cited succ transfer saved t (by unfold inForce; decide) (by unfold inForce; decide) (by decide)

/-- The dead days are exactly the days of the citing provision outside the life of the cited act;
the last day of the cited act is not one of them. -/
theorem lead_days (d : Nat) : Dead citing cited succ false false d ↔
    inForce citing d ∧ (d < cited.start ∨ cited.stop < d) :=
  dead_days citing cited succ d

theorem last_day_alive : ¬ Dead citing cited succ false false cited.stop := by
  rw [lead_days]; unfold inForce; decide

/-- What holds: the cited act is kept alive outside the Union, so on the encoded day the reference is not dead. -/
theorem corrected : applies cited true t ∧ ¬ Dead citing cited succ false true t :=
  ⟨Or.inr rfl, by simp [lead_iff]⟩

end CollideLead
#print axioms CollideLead.lead
#print axioms CollideLead.lead_iff
