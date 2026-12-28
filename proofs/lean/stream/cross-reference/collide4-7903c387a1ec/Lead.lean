-- proof-id: pf-49724ef920f9
import WllLemmas.DeadReference

/-! WITHDRAWN 22 Dec 2026 as a statement about the law: the successor does carry a reference-transfer clause: Regulation 1907/2006 Article 139 says references to the repealed acts are to be construed as references to it, and Austria is a member state. The citing annex also only names a guidance document to the directive.
`lead` below is still true of the model, but its premise that no rule transfers the reference is false; `corrected` states what holds.
Original note: collide4-7903c387a1ec: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
at bundesgesetze/1959/wrg-1959 Anhang D: cites Richtlinie der Kommission 93/67/EWG (CELEX 31993L0067), whose last day in force was 2008-07-31 (EU register; status repealed). It was replaced by 32006R1907 (in force from 2007-06-01); the successor's text was not obtained, so no transfer clause is established; no saving clause in the successor names the cited act. On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1970-01-01; t = 2026-12-19 (20806). citing = [13006, 99999] (text in force since 2005-08-11; open end = no end date held). cited = [8614, 14091]. successor = [13665, 99999]. transfer = false (the successor's text was not obtained, so no transfer clause is established). saved = false (no saving clause in the successor names the cited act).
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

def citing : Act := ⟨13006, 99999⟩
def cited : Act := ⟨8614, 14091⟩
def succ : Act := ⟨13665, 99999⟩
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

/-- What holds: with the transfer rule the reference resolves to the successor, which is in force. -/
theorem corrected : inForce (resolves cited succ true) t ∧ ¬ Dead citing cited succ true false t :=
  ⟨by unfold inForce; decide, by simp [lead_iff]⟩

end CollideLead
#print axioms CollideLead.lead
#print axioms CollideLead.lead_iff
