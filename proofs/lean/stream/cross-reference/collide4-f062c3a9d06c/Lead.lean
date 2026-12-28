-- proof-id: pf-e9dbaa15ba25
import WllLemmas.DeadReference

/-! WITHDRAWN 22 Dec 2026 as a statement about the law: the successor does carry a reference-transfer clause: Regulation 1774/2002 Article 37 says references to Directive 90/667/EEC are to be construed as references to it, and France is a member state.
`lead` below is still true of the model, but its premise that no rule transfers the reference is false; `corrected` states what holds.
Original note: collide4-f062c3a9d06c: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
fr textes/arrete/1995/arrete-1995-09-25-619692 Article 5: cites directive 90/667/CEE (CELEX 31990L0667), whose last day in force was 2003-04-29 (EU register; status repealed). It was replaced by 32002R1774 (in force from 2002-10-30), which was itself replaced along the repeal chain 32002R1774 -> 32009R1069; 32009R1069 is in force on 2026-12-19; no reference-transfer clause was found in the successor's official text; no saving clause in the successor names the cited act. On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1900-01-01; t = 2026-12-19 (46373). citing = [35318, 999999] (text in force since 1996-09-12; open end = no end date held). cited = [33216, 37738]. successor = [40149, 999999] (32009R1069, the act of the repeal chain in force on t). transfer = false (no reference-transfer clause was found in the successor's official text). saved = false (no saving clause in the successor names the cited act).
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

def citing : Act := ⟨35318, 999999⟩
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

/-- What holds: with the transfer rule the reference resolves to the successor, which is in force. -/
theorem corrected : inForce (resolves cited succ true) t ∧ ¬ Dead citing cited succ true false t :=
  ⟨by unfold inForce; decide, by simp [lead_iff]⟩

end CollideLead
#print axioms CollideLead.lead
#print axioms CollideLead.lead_iff
