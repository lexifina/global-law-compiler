/-!
WllLemmas.DeadReference. A provision in force cites an act that has stopped applying, and the act has a
successor. Such a reference still has something to apply in exactly two ways: a rule reads it as a
reference to the successor (`transfer`), or a rule keeps the old act applying for it (`saved`).
Core Lean 4.35.0. Used by the 65 proofs in `stream/cross-reference/collide4-*`.
-/
namespace WllLemmas.DeadReference

/-- An act or provision in force from day `start` to day `stop` (inclusive). -/
structure Act where
  start : Nat
  stop : Nat

def inForce (a : Act) (t : Nat) : Prop := a.start ≤ t ∧ t ≤ a.stop

/-- A reference resolves to the successor only if a transfer rule binds the citing legal order. -/
def resolves (cited succ : Act) (transfer : Bool) : Act := if transfer then succ else cited

/-- The cited act applies on day t if in force, or if a saving clause keeps it applying. -/
def applies (cited : Act) (saved : Bool) (t : Nat) : Prop := inForce cited t ∨ saved = true

/-- The citing provision is in force on day `t`, its reference resolves to an act not in force on that day,
and the cited act does not apply on that day either. -/
def Dead (citing cited succ : Act) (transfer saved : Bool) (t : Nat) : Prop :=
  inForce citing t ∧ ¬ inForce (resolves cited succ transfer) t ∧ ¬ applies cited saved t

theorem reference_transfer (cited succ : Act) (transfer : Bool) (t : Nat)
    (hs : inForce succ t) (hd : cited.stop < t) :
    ¬ inForce (resolves cited succ transfer) t ↔ transfer = false := by
  cases transfer <;> simp only [inForce, resolves] at * <;> simp <;> omega

theorem saving_clause (cited : Act) (saved : Bool) (t : Nat) (hd : cited.stop < t) :
    ¬ applies cited saved t ↔ saved = false := by
  cases saved <;> simp [applies, inForce] <;> omega

/-- Once the cited act has ended and the successor is in force, the reference is dead iff neither
rule exists. Either rule alone saves it. -/
theorem dead_iff (citing cited succ : Act) (transfer saved : Bool) (t : Nat)
    (hc : inForce citing t) (hs : inForce succ t) (hd : cited.stop < t) :
    Dead citing cited succ transfer saved t ↔ transfer = false ∧ saved = false := by
  unfold Dead
  rw [reference_transfer cited succ transfer t hs hd, saving_clause cited saved t hd]
  exact ⟨fun h => h.2, fun h => ⟨hc, h⟩⟩

/-- With neither rule, the days on which the reference is dead are exactly the days of the citing
provision that lie outside the life of the cited act. No fact about the successor is needed. -/
theorem dead_days (citing cited succ : Act) (t : Nat) :
    Dead citing cited succ false false t ↔
      inForce citing t ∧ (t < cited.start ∨ cited.stop < t) := by
  simp only [Dead, applies, resolves, inForce, Bool.false_eq_true, or_false, ite_false]
  omega

end WllLemmas.DeadReference

#print axioms WllLemmas.DeadReference.dead_iff
#print axioms WllLemmas.DeadReference.dead_days
