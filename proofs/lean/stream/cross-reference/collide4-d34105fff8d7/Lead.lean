-- proof-id: pf-377c860e8c25
import WllLemmas.DeadReference

/-! collide4-d34105fff8d7: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
es estatal/real-decreto/2005/BOE-A-2005-17421 Artículo 14.: cites Reglamento (CE) n.º 2216/2004 (CELEX 32004R2216), whose last day in force was 2011-12-31 (EU register; status repealed). It was replaced by 32008R0994 (start date misread in the register record), which was itself replaced along the repeal chain 32008R0994 -> 32010R0920 -> 32013R0389 -> 32019R1122; 32019R1122 is in force on 2026-12-19; no reference-transfer clause was found in the successor's official text; no saving clause in the successor names the cited act. On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1900-01-01; t = 2026-12-19 (46373). citing = [38646, 999999] (text in force since 2005-10-23; open end = no end date held). cited = [38349, 40906]. successor = [43666, 999999] (32019R1122, the act of the repeal chain in force on t). transfer = false (no reference-transfer clause was found in the successor's official text). saved = false (no saving clause in the successor names the cited act).
Encoded: the days in force of the citing provision, the cited act and the successor, and whether a rule transfers the reference or saves the old act.
Read 23 Dec 2026 against the held text and confirmed: Article 3(1) reads "El Renade se regirá por la Ley 1/2005, de 9 de marzo, por el Reglamento (CE) n.º 2216/2004 ... y por este real decreto", so the registry is still said to be governed by the repealed Regulation. The successors, down to Article 88 of Regulation 2019/1122, contain no clause that moves references, and the official consolidated text (BOE-A-2005-17421) shows no amendment or repeal of the decree.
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

def citing : Act := ⟨38646, 999999⟩
def cited : Act := ⟨38349, 40906⟩
def succ : Act := ⟨43666, 999999⟩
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
