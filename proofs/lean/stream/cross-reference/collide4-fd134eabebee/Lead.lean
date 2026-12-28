-- proof-id: pf-703354cd3e3f
import WllLemmas.DeadReference

/-! WITHDRAWN 23 Dec 2026 as a statement about the law: the citing decree sets up the aids of the sugar restructuring scheme, which Regulation 320/2006 confined to undertakings with a quota and to the marketing years 2006/2007 to 2009/2010. The scheme is closed and the provision spent.
`lead` below is still true of the model, but its premise that the citing provision operates on 19 December 2026 is false; `corrected` states what holds.
Original note: collide4-fd134eabebee: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
fr textes/decret/2009/decret-2009-1028 Article 1: cites règlement (CE) n° 320/2006 (CELEX 32006R0320), whose last day in force was 2015-12-13 (EU register; status repealed). It was replaced by 32015R2284 (in force from 2015-12-14); no reference-transfer clause was found in the successor's official text; no saving clause in the successor names the cited act. On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1970-01-01; t = 2026-12-19 (20806). citing = [14484, 99999] (text in force since 2009-08-28; open end = no end date held). cited = [13210, 16782]. successor = [16783, 99999]. transfer = false (no reference-transfer clause was found in the successor's official text). saved = false (no saving clause in the successor names the cited act).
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

def citing : Act := ⟨14484, 99999⟩
def cited : Act := ⟨13210, 16782⟩
def succ : Act := ⟨16783, 99999⟩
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

/-- What holds: a citing provision whose last day lies before t has no dead reference on t. -/
theorem corrected (c : Act) (h : c.stop < t) : ¬ Dead c cited succ false false t :=
  fun d => absurd d.1.2 (Nat.not_le.mpr h)

end CollideLead
#print axioms CollideLead.lead
#print axioms CollideLead.lead_iff
