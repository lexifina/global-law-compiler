-- proof-id: pf-ad6ec0cceca9
/-! collide4-0ab9660c6b09: dead reference between two laws, by succession (COLLIDE, 19 Dec 2026).
gg statutory-instruments/1996/european-communities-aquaculture-animals-and-fish-placing-on-the-market-and-cont SCHEDULE 9: cites Directive 90/667/EEC (CELEX 31990L0667), whose last day in force was 2003-04-29 (EU register; status repealed). It was replaced by 32002R1774 (in force from 2002-10-30), which was itself replaced along the repeal chain 32002R1774 -> 32009R1069; 32009R1069 is in force on 2026-12-19; no reference-transfer clause was found in the successor's official text; no saving clause in the successor names the cited act. On 2026-12-19 the citing provision is in force as held (no end date) and relies on an act that no longer applies.
Model: Day numbers since 1900-01-01; t = 2026-12-19 (46373). citing = [0, 999999] (start not in the held record, 0; open end = no end date held). cited = [33216, 37738]. successor = [40149, 999999] (32009R1069, the act of the repeal chain in force on t). transfer = false (no reference-transfer clause was found in the successor's official text). saved = false (no saving clause in the successor names the cited act). -/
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
def cited : Act := ⟨33216, 37738⟩
def succ : Act := ⟨40149, 999999⟩
def t : Nat := 46373
theorem lead : inForce citing t ∧ ¬ inForce (resolves cited succ false) t ∧ ¬ applies cited false t :=
  dead_reference_succession citing cited succ t (by unfold inForce; decide) (by unfold inForce; decide) (by decide)

end CollideLead
#print axioms CollideLead.lead
