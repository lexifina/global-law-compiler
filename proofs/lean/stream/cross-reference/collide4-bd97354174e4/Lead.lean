-- proof-id: pf-65f720423368
import WllLemmas.DeadReference

/-! WITHDRAWN 23 Dec 2026 as a statement about the law: Annex VI only names the reference sera listed in two decisions. A list taken over by reference stays fixed when the decision is repealed.
The theorems below hold of the encoded days and rules only.
Original note: collide4-bd97354174e4: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
sm decreti/1998/34-regolamento-vaccinazioni-per-esportazione-animali None: cites 93/244/CEE (CELEX 31993D0244), whose last day in force was 2002-06-30 (EU register; status repealed). It was replaced by 32001D0618 (in force from 2001-08-09), which was itself replaced along the repeal chain 32001D0618 -> 32008D0185 -> 32021R0620; 32021R0620 is in force on 2026-12-19; no reference-transfer clause was found in the successor's official text; no saving clause in the successor names the cited act. On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1900-01-01; t = 2026-12-19 (46373). citing = [0, 999999] (start not in the held record, 0; open end = no end date held). cited = [34072, 37435]. successor = [44303, 999999] (32021R0620, the act of the repeal chain in force on t). transfer = false (no reference-transfer clause was found in the successor's official text). saved = false (no saving clause in the successor names the cited act).
Encoded: the days in force of the citing provision, the cited act and the successor, and whether a rule transfers the reference or saves the old act.
Checked 22 Dec 2026: the held text of the citing act names the cited act and contains no rule that replaces a repealed act by its successor. Assumed: with no end date held the citing provision is still in force; general interpretation law outside the citing act and the successor is not modelled.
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
def cited : Act := ⟨34072, 37435⟩
def succ : Act := ⟨44303, 999999⟩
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

end CollideLead
#print axioms CollideLead.lead
#print axioms CollideLead.lead_iff
