-- proof-id: pf-069998de1180
import orders.Layers
import Juris.Reading

namespace Priority
open Juris

/-- One event slice; in particular the cover isn't a list of only the
provisions that *survive* some priority. This must cover raw provisions. -/
structure Slice (L : List Provision) (r : Reading) (e : Event) (V : Type) where
  p : V → Provision
  g : Graph V
  complete : ∀ t, t ∈ L ∧ raw r t e ↔ ∃ i, p i = t
  exactEdges : ∀ i j, i ∈ g j ↔ ∃ h, r.appliesOrder h e ∧ r.priority h (p i) (p j) e

variable {V : Type} {L : List Provision} {r : Reading} {e : Event}

theorem sliceActive (s : Slice L r e V) (t : Provision) :
    active L r t e ↔ ∃ i, s.p i = t ∧ killed s.g i = true := by
  constructor
  · rintro ⟨m,b,w⟩
    obtain ⟨i,rfl⟩ := (s.complete t).mp ⟨m,b⟩
    refine ⟨i,rfl,?_⟩; rw [killed,List.isEmpty_iff]
    apply Classical.byContradiction; intro ne
    obtain ⟨u,k⟩ := List.exists_mem_of_ne_nil _ ne
    obtain ⟨j,f⟩ := (s.complete (s.p u)).mpr ⟨u,rfl⟩
    exact w ⟨_,j,f,(s.exactEdges u i).mp k⟩
  · rintro ⟨i,rfl,q⟩; rw [killed,List.isEmpty_iff] at q
    obtain ⟨m,b⟩ := (s.complete (s.p i)).mpr ⟨i,rfl⟩
    refine ⟨m,b,?_⟩
    rintro ⟨u,j,f,v⟩
    obtain ⟨a,rfl⟩ := (s.complete u).mp ⟨j,f⟩
    have h := (s.exactEdges a i).mpr v; rw [q] at h; simp at h

def mixed (s : Slice L r e V) (x : Val V) :=
  ∃ i j, x i = true ∧ x j = true ∧ (s.p i).effect ≠ (s.p j).effect

theorem sliceConflict (s : Slice L r e V) :
    mixed s (killed s.g) ↔ ∃ p q, active L r p e ∧ active L r q e ∧ p.effect ≠ q.effect := by
  simp only [sliceActive s]; constructor
  · rintro ⟨i,j,a,b,h⟩; exact ⟨_,_,⟨i,rfl,a⟩,⟨j,rfl,b⟩,h⟩
  · rintro ⟨_,_,⟨i,rfl,a⟩,⟨j,rfl,b⟩,h⟩; exact ⟨i,j,a,b,h⟩

theorem commonWitness (s : Slice L r e V) (d : Direct s.g) {x : Val V} (a : Agrees s.g x)
    (m : mixed s x) : collision L r := by
  rw [Priority.exact d a] at m; exact ⟨e,(sliceConflict s).mp m⟩

/-- Directed edges from all higher scores; test only the maximum, keeping ties.
Conflict at this event, not throughout the statute. -/
theorem atTop (s : Slice L r e V) (score : V → Int) (top : V)
    (hi : ∀ v, score v ≤ score top) (covers : ∀ u v, u ∈ s.g v ↔ score v < score u) :
    (∃ i j, score i = score top ∧ score j = score top ∧ (s.p i).effect ≠ (s.p j).effect) ↔
    ∃ p q, active L r p e ∧ active L r q e ∧ p.effect ≠ q.effect := by
  have h (i : V) : killed s.g i = true ↔ score i = score top := by
    rw [killed,List.isEmpty_iff]; constructor
    · intro m; have a := hi i
      have z : ¬ score i < score top := by rw [←covers,m]; simp
      omega
    · intro a; apply Classical.byContradiction; intro ne
      obtain ⟨u,m⟩ := List.exists_mem_of_ne_nil _ ne
      have := (covers u i).mp m; have := hi u; omega
  rw [←sliceConflict s]; simp only [mixed,h]
end Priority
#print axioms Priority.sliceActive
#print axioms Priority.sliceConflict
#print axioms Priority.commonWitness
#print axioms Priority.atTop
