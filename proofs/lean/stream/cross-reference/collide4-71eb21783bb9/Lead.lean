-- proof-id: pf-e911c435590e
/-! collide4-71eb21783bb9: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
je regulations-and-orders/2002/126-european-communities-legislation-implementation-cattle-ident 14: cites Regulation (EC) No. 911/2004 (CELEX 32004R0911), whose last day in force was 2021-04-20 (EU register; status repealed). It was replaced by 32019R2035 (in force from 2019-12-25); the successor's reference-transfer clause binds EU and member-state law, and je is not an EU member state; no saving clause in the successor names the cited act (a general saving clause exists). On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1970-01-01; t = 2026-12-19 (20806). citing = [0, 99999] (start not in the held record, 0; open end = no end date held). cited = [12539, 18737]. successor = [18255, 99999]. transfer = false (the successor's reference-transfer clause binds EU and member-state law, and je is not an EU member state). saved = false (no saving clause in the successor names the cited act (a general saving clause exists)). -/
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

def citing : Act := ⟨0, 99999⟩
def cited : Act := ⟨12539, 18737⟩
def succ : Act := ⟨18255, 99999⟩
def t : Nat := 20806
theorem lead : inForce citing t ∧ ¬ inForce (resolves cited succ false) t ∧ ¬ applies cited false t :=
  dead_reference_succession citing cited succ t (by unfold inForce; decide) (by unfold inForce; decide) (by decide)

end CollideLead
#print axioms CollideLead.lead
