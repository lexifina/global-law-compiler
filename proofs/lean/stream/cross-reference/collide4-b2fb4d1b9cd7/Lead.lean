-- proof-id: pf-edcfcd5f76f1
/-! collide4-b2fb4d1b9cd7: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
gg ordinances/2002/the-transfrontier-shipment-of-waste-ordinance-2002 ANNEX 1: cites Directive 75/442/EEC (CELEX 31975L0442), whose last day in force was 2006-05-16 (EU register; status repealed). It was replaced by 32006L0012 (in force from 2006-05-17), which was itself replaced along the repeal chain 32006L0012 -> 32008L0098; 32008L0098 is in force on 2026-12-19; the successor's reference-transfer clause binds EU and member-state law, and gg is not an EU member state; no saving clause in the successor names the cited act. On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1900-01-01; t = 2026-12-19 (46373). citing = [0, 999999] (start not in the held record, 0; open end = no end date held). cited = [27591, 38851]. successor = [39792, 999999] (32008L0098, the act of the repeal chain in force on t). transfer = false (the successor's reference-transfer clause binds EU and member-state law, and gg is not an EU member state). saved = false (no saving clause in the successor names the cited act). -/
namespace CollideLead

/-- An act or provision in force from day `start` to day `stop` (inclusive). -/
structure Act where
  start : Nat
  stop : Nat

def inForce (a : Act) (t : Nat) : Prop := a.start ≤ t ∧ t ≤ a.stop

/-- A reference resolves to the successor only if a transfer rule binds the citing legal order. -/
def resolves (cited succ : Act) (transfer : Bool) : Act := if transfer then succ else cited

/-- The cited act applies on day t if in force, or if a saving clause keeps it applying. -/
def applies (cited : Act) (saved : Bool) (t : Nat) : Prop := inForce cited t ∨ saved = true

theorem reference_transfer (cited succ : Act) (transfer : Bool) (t : Nat)
    (hs : inForce succ t) (hd : cited.stop < t) :
    ¬ inForce (resolves cited succ transfer) t ↔ transfer = false := by
  cases transfer with
  | false => exact ⟨fun _ => rfl, fun _ hf => Nat.lt_irrefl t (Nat.lt_of_le_of_lt hf.2 hd)⟩
  | true => exact ⟨fun h => absurd hs h, fun h => Bool.noConfusion h⟩

theorem saving_clause (cited : Act) (saved : Bool) (t : Nat) (hd : cited.stop < t) :
    ¬ applies cited saved t ↔ saved = false := by
  unfold applies
  cases saved with
  | false => exact ⟨fun _ => rfl, fun _ h => Or.elim h (fun hf => Nat.lt_irrefl t (Nat.lt_of_le_of_lt hf.2 hd)) (fun e => Bool.noConfusion e)⟩
  | true => exact ⟨fun h => absurd (Or.inr rfl) h, fun h => Bool.noConfusion h⟩

/-- Dead reference by succession (library lemma, macro/collide Collide.lean). -/
theorem dead_reference_succession (citing cited succ : Act) (t : Nat)
    (hc : inForce citing t) (hs : inForce succ t) (hd : cited.stop < t) :
    inForce citing t ∧ ¬ inForce (resolves cited succ false) t ∧ ¬ applies cited false t :=
  ⟨hc, (reference_transfer cited succ false t hs hd).mpr rfl, (saving_clause cited false t hd).mpr rfl⟩

def citing : Act := ⟨0, 999999⟩
def cited : Act := ⟨27591, 38851⟩
def succ : Act := ⟨39792, 999999⟩
def t : Nat := 46373
theorem lead : inForce citing t ∧ ¬ inForce (resolves cited succ false) t ∧ ¬ applies cited false t :=
  dead_reference_succession citing cited succ t (by unfold inForce; decide) (by unfold inForce; decide) (by decide)

end CollideLead
#print axioms CollideLead.lead
