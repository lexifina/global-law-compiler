import Inverse
namespace Transition.Image

/-- Reconstruct the consumed prefix, in emission order, ahead of any pending suffix. -/
private def rewind : List Cell → List Ins → List Ins
  | [], p => p
  | .root n :: st, p => rewind st (code n p)
  | .kids f :: st, p => rewind st (siblings f p)

private theorem source (p : List Ins) (st : List Cell) (n : Node)
    (h : readBack p st = some n) : rewind st p = code n [] := by
  induction p generalizing st with
  | nil =>
    cases st with
    | nil => simp [readBack] at h
    | cons c st =>
      cases c <;> cases st <;> simp [readBack] at h
      subst n; rw [rewind, rewind]
  | cons i p ih =>
    cases i with
    | openList =>
      rw [readBack] at h
      simpa only [rewind, siblings] using ih _ h
    | closeRule g =>
      cases st with
      | nil => simp [readBack] at h
      | cons c st =>
        cases c with
        | root => simp [readBack] at h
        | kids f =>
          rw [readBack] at h
          simpa only [rewind, code] using ih _ h
    | merge =>
      cases st with
      | nil => simp [readBack] at h
      | cons c st =>
        cases c <;> cases st <;> try simp [readBack] at h
        rename_i d ds
        cases d with
        | kids => simp [readBack] at h
        | root m =>
          rw [readBack] at h
          simpa only [rewind, siblings] using ih _ h

mutual
  private theorem pushNode (n : Node) (p : List Ins) (st : List Cell) :
      readBack (code n p) st = readBack p (.root n :: st) := by
    cases n with
    | guard g f => rw [code, pushForest, readBack]
  private theorem pushForest (f : Forest) (p : List Ins) (st : List Cell) :
      readBack (siblings f p) st = readBack p (.kids f :: st) := by
    cases f with
    | empty => rw [siblings, readBack]
    | more n rest => rw [siblings, pushNode, pushForest rest, readBack]
end

theorem recover_iff (p : List Ins) (n : Node) (b : Bool) :
    recover p = some (n,b) ↔ p = code n [] ∧ applyRule n = b := by
  constructor
  · intro h
    cases hn : readBack p [] with
    | none => simp [recover, hn] at h
    | some m =>
      have hp : p = code m [] := by simpa only [rewind] using source p [] m hn
      subst p
      have e := (exactTrace m (applyRule m)).mpr rfl
      simp [recover, hn, e] at h
      obtain ⟨rfl, rfl⟩ := h
      exact ⟨rfl,rfl⟩
  · rintro ⟨rfl, rfl⟩
    have e := (exactTrace n (applyRule n)).mpr rfl
    simp [recover, pushNode, readBack, e]

#print axioms recover_iff
#print axioms source
#print axioms pushNode
#print axioms pushForest
#print axioms exactTrace
end Transition.Image
