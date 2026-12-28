-- proof-id: pf-a9b5c3a17e86
import WllLemmas.DeadReference

/-! WITHDRAWN 23 Dec 2026 as a statement about the law: the citing decree publishes a decision of the EC-San Marino Cooperation Committee on making import duties available. Omnibus Decision 1/2010 of that Committee (OJ L 156, 23 June 2010), Article 7, says that these procedures are set out in its Annex III, and Article 1 of Annex III applies Regulation 1150/2000. The text that names Regulation 1552/89 is replaced.
`lead` below is still true of the model, but its premise that the citing provision operates on 19 December 2026 is false; `corrected` states what holds.
Original note: collide4-1d37909eab31: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
sm decreti/1996/97-applicazione-dellarticolo-7-paragrafo-3 None: cites regolamento (CEE, Euratom) n. 1552/89 (CELEX 31989R1552), whose last day in force was 2000-05-30 (EU register; status repealed). It was replaced by 32000R1150 (in force from 2000-05-31), which was itself replaced along the repeal chain 32000R1150 -> 32014R0609; 32014R0609 is in force on 2026-12-19; the successor's reference-transfer clause binds EU and member-state law, and sm is not an EU member state; no saving clause in the successor names the cited act. On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1900-01-01; t = 2026-12-19 (46373). citing = [0, 999999] (start not in the held record, 0; open end = no end date held). cited = [32507, 36674]. successor = [41638, 999999] (32014R0609, the act of the repeal chain in force on t). transfer = false (the successor's reference-transfer clause binds EU and member-state law, and sm is not an EU member state). saved = false (no saving clause in the successor names the cited act).
Encoded: the days in force of the citing provision, the cited act and the successor, and whether a rule transfers the reference or saves the old act.
Checked 22 Dec 2026: the held text of the citing act names the cited act and contains no rule that replaces a repealed act by its successor. Assumed: with no end date held the citing provision is still in force; general interpretation law outside the citing act and the successor is not modelled.
Note: the citation stands in the recitals of the decision annexed to the decree.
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
def cited : Act := ⟨32507, 36674⟩
def succ : Act := ⟨41638, 999999⟩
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

/-- What holds: a citing provision whose last day lies before t has no dead reference on t. -/
theorem corrected (c : Act) (h : c.stop < t) : ¬ Dead c cited succ false false t :=
  fun d => absurd d.1.2 (Nat.not_le.mpr h)

end CollideLead
#print axioms CollideLead.lead
#print axioms CollideLead.lead_iff
