-- proof-id: pf-c059b95184f7
import WllLemmas.DeadReference

/-! WITHDRAWN 23 Dec 2026 as a statement about the law: veterinary medicines law of the EU applies in Monaco under Article 1 of the Agreement of 4 December 2003. The annex now lists Regulation (EU) 2019/6 in place of Directive 2001/82/EC (Decision 2026/1964 of the EU-Monaco Joint Committee, read in the Council text ST 10030/26 ADD 1, point 3), and Article 149 of that Regulation reads "References to the repealed Directive shall be construed as references to this Regulation".
`lead` below is still true of the model, but its premise that no rule transfers the reference is false; `corrected` states what holds.
Original note: collide4-a5dfd0ec2883: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
mc arretes-ministeriels/2003/2003-175-relatif-aux-conditions-d-ouverture-de Article 2: cites Directive 2001/82/CE (CELEX 32001L0082), whose last day in force was 2022-01-27 (EU register; status repealed). It was replaced by 32019R0006 (in force from 2019-01-27); the successor's reference-transfer clause binds EU and member-state law, and mc is not an EU member state; no saving clause in the successor names the cited act (a general saving clause exists). On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1970-01-01; t = 2026-12-19 (20806). citing = [0, 99999] (start not in the held record, 0; open end = no end date held). cited = [11674, 19019]. successor = [17923, 99999]. transfer = false (the successor's reference-transfer clause binds EU and member-state law, and mc is not an EU member state). saved = false (no saving clause in the successor names the cited act (a general saving clause exists)).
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
def cited : Act := ⟨11674, 19019⟩
def succ : Act := ⟨17923, 99999⟩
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

/-- What holds: with the transfer clause, the reference resolves to the successor and is not dead. -/
theorem corrected : ¬ Dead citing cited succ true false t := by simp [lead_iff]

end CollideLead
#print axioms CollideLead.lead
#print axioms CollideLead.lead_iff
