-- proof-id: pf-b97495d82303
import WllLemmas.DeadReference

/-! WITHDRAWN 23 Dec 2026 as a statement about the law: the citing Regulations keep the act alive in Jersey by themselves: regulation 2(1) says Regulation (EU) 2015/847 "has effect in Jersey as if it were an enactment", so its repeal in the Union does not end it there.
`lead` below is still true of the model, but its premise that nothing keeps the cited act alive is false; `corrected` states what holds.
Original note: collide4-59c528c550c6: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
je regulations-and-orders/2017/057-eu-legislation-information-accompanying-transfers-of-funds-r None: cites Regulation (EU) 2015/847 (CELEX 32015R0847), whose last day in force was 2024-12-29 (EU register; status repealed). It was replaced by 32023R1113 (in force from 2023-06-29); the successor's reference-transfer clause binds EU and member-state law, and je is not an EU member state; no saving clause in the successor names the cited act. On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1970-01-01; t = 2026-12-19 (20806). citing = [0, 99999] (start not in the held record, 0; open end = no end date held). cited = [16611, 20086]. successor = [19537, 21008]. transfer = false (the successor's reference-transfer clause binds EU and member-state law, and je is not an EU member state). saved = false (no saving clause in the successor names the cited act).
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
def cited : Act := ⟨16611, 20086⟩
def succ : Act := ⟨19537, 21008⟩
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
