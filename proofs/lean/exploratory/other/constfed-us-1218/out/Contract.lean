-- proof-id: pf-e118245158e3
-- State enactment affecting an existing private contract. True = barred here.
structure Change where
  core : Bool
  enforcement : Bool
  substantial : Bool
  publicGoal : Bool
  fit : Bool
  reasonable : Bool
  emergency : Bool
  limited : Bool

def impairment (x : Change) := x.core || x.enforcement
def justified (x : Change) := x.publicGoal && x.fit && x.reasonable
def bar (x : Change) := impairment x && x.substantial && !(justified x)
def factors (x : Change) := justified x && x.emergency && x.limited
def reserved (x : Change) := impairment x && !(justified x)
def extension : Change := ⟨false,true,true,true,true,true,true,true⟩
theorem contractGap : impairment extension = true ∧ bar extension = false ∧
    factors extension = true ∧ extension.core = false ∧ reserved extension = false := by decide
theorem contractControls :
    let minor := {extension with publicGoal := false, substantial := false}
    let special := {extension with publicGoal := false}
    let durable := {extension with limited := false, emergency := false}
    impairment minor = true ∧ reserved minor = true ∧ bar minor = false ∧
    bar special = true ∧ impairment special = true ∧
    factors durable = false ∧ bar durable = false ∧
    bar {extension with fit := false} = true ∧
    bar {extension with reasonable := false} = true := by decide
theorem contractBoundary (x : Change) :
    (impairment x ≠ bar x ↔ impairment x = true ∧
      (x.substantial = false ∨ justified x = true)) := by
  unfold bar
  cases impairment x <;> cases x.substantial <;> cases justified x <;> decide
#print axioms contractGap
#print axioms contractControls
#print axioms contractBoundary
