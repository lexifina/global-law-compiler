-- proof-id: pf-ad6ec0cceca9
import WllLemmas.DeadReference

/-! WITHDRAWN 23 Dec 2026 as a statement about the law: the question is open. Regulation 1774/2002, Article 37, says "References to Directive 90/667/EEC shall be construed from that date as references to this Regulation", and whether that clause reached Guernsey law is not settled by the texts read. Section 19 of the Interpretation and Standard Provisions Law 2016 moves references only to "another enactment", which its Schedule defines as a Law, an Ordinance or subordinate legislation; Schedule 1, paragraph 1(2), of the Brexit Law 2018 freezes a moving reference "as it has effect immediately before exit day".
The theorems below hold of the encoded days and rules only.
Original note: collide4-0ab9660c6b09: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
gg statutory-instruments/1996/european-communities-aquaculture-animals-and-fish-placing-on-the-market-and-cont SCHEDULE 9: cites Directive 90/667/EEC (CELEX 31990L0667), whose last day in force was 2003-04-29 (EU register; status repealed). It was replaced by 32002R1774 (in force from 2002-10-30), which was itself replaced along the repeal chain 32002R1774 -> 32009R1069; 32009R1069 is in force on 2026-12-19; the successor's reference-transfer clause binds EU and member-state law, and gg is not an EU member state; no saving clause in the successor names the cited act. On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1900-01-01; t = 2026-12-19 (46373). citing = [0, 999999] (start not in the held record, 0; open end = no end date held). cited = [33216, 37738]. successor = [40149, 999999] (32009R1069, the act of the repeal chain in force on t). transfer = false (the successor's reference-transfer clause binds EU and member-state law, and gg is not an EU member state). saved = false (no saving clause in the successor names the cited act).
Encoded: the days in force of the citing provision, the cited act and the successor, and whether a rule transfers the reference or saves the old act.
Checked 22 Dec 2026: the held text of the citing act names the cited act and contains no rule that replaces a repealed act by its successor. Assumed: with no end date held the citing provision is still in force; general interpretation law outside the citing act and the successor is not modelled.
Correction: the successor (Regulation 1774/2002, Article 37) does carry a reference-transfer clause for Directive 90/667/EEC. It binds EU and member-state law, and gg is not an EU member state, so transfer = false stands on that ground.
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
def cited : Act := ⟨33216, 37738⟩
def succ : Act := ⟨40149, 999999⟩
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
