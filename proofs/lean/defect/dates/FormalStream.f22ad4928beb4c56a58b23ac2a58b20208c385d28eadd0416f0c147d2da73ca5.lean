-- proof-id: pf-e5062313a586
import WllLemmas.DeadReference

/-! collide4-acc8b746e594: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
je regulations-and-orders/2016/033-eu-legislation-veterinary-and-zootechnical-checks-trade-with 15: cites 82/894/EEC (CELEX 31982L0894), whose last day in force was 2021-04-20 (EU register; status repealed). It was replaced by 32016R0429 (in force from 2016-04-20); the successor's reference-transfer clause binds EU and member-state law, and je is not an EU member state; no saving clause in the successor names the cited act (a general saving clause exists). On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1970-01-01; t = 2026-12-19 (20806). citing = [0, 99999] (start not in the held record, 0; open end = no end date held). cited = [4739, 18737]. successor = [16911, 99999]. transfer = false (the successor's reference-transfer clause binds EU and member-state law, and je is not an EU member state). saved = false (no saving clause in the successor names the cited act (a general saving clause exists)).
Encoded: the days in force of the citing provision, the cited act and the successor, and whether a rule transfers the reference or saves the old act.
Read 23 Dec 2026 against the held text and confirmed: regulation 1(4) reads "a reference to an EU instrument is a reference to that instrument as amended from time to time", and regulation 15(1)(a) turns on the diseases listed in Annex 1. Limb (b), "any other zoonoses, diseases or other cause", still works without it. Checked for a rule that would move it: none in the citing act, in the Interpretation (Jersey) Law 1954 or in the European Union (Repeal and Amendment) (Jersey) Law 2018. Article 2(4)(b)(iii) of the European Union Legislation (Implementation) (Jersey) Law 2014 lets regulations say "as amended, substituted, extended or applied", and this act says only "amended".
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
def cited : Act := ⟨4739, 18737⟩
def succ : Act := ⟨16911, 99999⟩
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
