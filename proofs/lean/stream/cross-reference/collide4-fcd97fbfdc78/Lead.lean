-- proof-id: pf-ee145e2da3e2
import WllLemmas.DeadReference

/-! WITHDRAWN 23 Dec 2026 as a statement about the law: section 8 only inserted Part 11A into the Privacy Act 1993, and section 216(1) of the Privacy Act 2020 repealed the 1993 Act from 1 December 2020, so the provision does not operate on 19 December 2026. The inserted text also named the directive only as an example of international guidelines ("including (but not limited to)"), so nothing in it depended on the directive being in force.
`lead` below is still true of the model, but its premise that the citing provision is in force is false; `corrected` states what holds.
Original note: collide4-fcd97fbfdc78: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
nz acts/public/2010/privacy-cross-border-information-amendment-act-2010 Section 8: cites Directive 95/46/EC (CELEX 31995L0046), whose last day in force was 2018-05-24 (EU register; status repealed). It was replaced by 32016R0679 (in force from 2016-05-24); the successor's reference-transfer clause binds EU and member-state law, and nz is not an EU member state; no saving clause in the successor names the cited act (a general saving clause exists). On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1970-01-01; t = 2026-12-19 (20806). citing = [0, 99999] (start not in the held record, 0; open end = no end date held). cited = [9477, 17675]. successor = [16945, 99999]. transfer = false (the successor's reference-transfer clause binds EU and member-state law, and nz is not an EU member state). saved = false (no saving clause in the successor names the cited act (a general saving clause exists)).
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
def cited : Act := ⟨9477, 17675⟩
def succ : Act := ⟨16945, 99999⟩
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

/-- What holds: the last day of the host Act was 30 November 2020 (day 18596), so its text is not in force on t. -/
theorem corrected : ¬ inForce ⟨0, 18596⟩ t := by unfold inForce; decide

end CollideLead
#print axioms CollideLead.lead
#print axioms CollideLead.lead_iff
