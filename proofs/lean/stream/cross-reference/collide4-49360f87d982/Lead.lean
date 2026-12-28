-- proof-id: pf-9f3251c0221c
import WllLemmas.DeadReference

/-! WITHDRAWN 23 Dec 2026 as a statement about the law: the citing provision is a delegation to the Government to issue delegated decrees, and only sets a criterion for them. It names the Regulation as one of two routes ("secondo le norme EMAS o in base al Regolamento (CE) n. 761/2001"), so the EMAS rules of the day serve as well.
The theorems below hold of the encoded days and rules only.
Original note: collide4-49360f87d982: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
sm leggi/2009/131-legge-delega-per-il-riordino-e-laggiornamento None: cites Regolamento (CE) n.
761/2001 (CELEX 32001R0761), whose last day in force was 2010-01-10 (EU register; status repealed). It was replaced by 32009R1221 (in force from 2010-01-11); the successor's reference-transfer clause binds EU and member-state law, and sm is not an EU member state; no saving clause in the successor names the cited act (a general saving clause exists). On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1970-01-01; t = 2026-12-19 (20806). citing = [0, 99999] (start not in the held record, 0; open end = no end date held). cited = [11439, 14619]. successor = [14620, 99999]. transfer = false (the successor's reference-transfer clause binds EU and member-state law, and sm is not an EU member state). saved = false (no saving clause in the successor names the cited act (a general saving clause exists)).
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

def citing : Act := ⟨0, 99999⟩
def cited : Act := ⟨11439, 14619⟩
def succ : Act := ⟨14620, 99999⟩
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

end CollideLead
#print axioms CollideLead.lead
#print axioms CollideLead.lead_iff
