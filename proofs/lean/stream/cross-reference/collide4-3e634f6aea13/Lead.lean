-- proof-id: pf-80105770e291
import WllLemmas.DeadReference

/-! WITHDRAWN 23 Dec 2026 as a statement about the law: the cited Regulation is part of the Protocol itself: article 2(1) says it is "diesem Protokoll beigefügt und Teil des Protokolls" and applies under international law between the parties, so its repeal in the Union does not end it there.
`lead` below is still true of the model, but its premise that nothing keeps the cited act alive is false; `corrected` states what holds.
Original note: collide4-3e634f6aea13: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
li internationales-recht/0.1/lr-0-152-391-002-2011142000 Art. 2: cites Verordnung (EG) Nr. 343/2003 (CELEX 32003R0343), whose last day in force was 2013-07-18 (EU register; status repealed). It was replaced by 32013R0604 (in force from 2013-07-19), which was itself replaced along the repeal chain 32013R0604 -> 32024R1351; 32024R1351 is in force on 2026-12-19; the successor's reference-transfer clause binds EU and member-state law, and li is not an EU member state; no saving clause in the successor names the cited act (a general saving clause exists). On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1900-01-01; t = 2026-12-19 (46373). citing = [0, 999999] (start not in the held record, 0; open end = no end date held). cited = [37695, 41471]. successor = [45452, 999999] (32024R1351, the act of the repeal chain in force on t). transfer = false (the successor's reference-transfer clause binds EU and member-state law, and li is not an EU member state). saved = false (no saving clause in the successor names the cited act (a general saving clause exists)).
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

def citing : Act := ⟨0, 999999⟩
def cited : Act := ⟨37695, 41471⟩
def succ : Act := ⟨45452, 999999⟩
def t : Nat := 46373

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
