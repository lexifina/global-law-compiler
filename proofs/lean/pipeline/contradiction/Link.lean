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
/-! Planted fault. Three provisions at one event: 0 permits, 1 and 2 forbid, 0 overrides 1 and 1 overrides 2. The slice is complete
and its edges are exact, but 2 is attacked only by an attacker that is itself attacked, so `Direct` fails. The assignment that keeps 0
and 2 agrees with the graph, yet `active` keeps 0 alone. There is a conflict among the kept
provisions and none among the active ones: without `Direct`, the conclusion of `commonWitness` is false. -/
namespace Planted

def rule (n : Nat) : Provision := ⟨n,0,0,0,fun _ => True,fun _ => True,n == 0,[],[],[]⟩
def law : List Provision := [rule 0,rule 1,rule 2]
def reading : Reading where
  liveVersion _ _ _ := True
  binds _ _ := True
  interprets _ _ := True
  priority _ p q _ := (p.source = 0 ∧ q.source = 1) ∨ (p.source = 1 ∧ q.source = 2)
  appliesOrder _ _ := True
  feasible e := e.day = 0
def event : Event := ⟨0,0,0,0,0,0,0⟩

theorem raw_all (t : Provision) (m : t ∈ law) (e : Event) (h : e.day = 0) : raw reading t e := by
  simp only [law,List.mem_cons,List.not_mem_nil,or_false] at m
  rcases m with rfl|rfl|rfl <;> simp [raw,reading,rule,h]

def slice : Slice law reading event (Fin 3) where
  p i := rule i.val
  g := three
  complete t := by
    constructor
    · rintro ⟨m,_⟩
      simp only [law,List.mem_cons,List.not_mem_nil,or_false] at m
      rcases m with rfl|rfl|rfl
      · exact ⟨0,rfl⟩
      · exact ⟨1,rfl⟩
      · exact ⟨2,rfl⟩
    · rintro ⟨i,rfl⟩
      have m : rule i.val ∈ law := by match i with | 0 | 1 | 2 => simp [law]
      exact ⟨m,raw_all _ m _ rfl⟩
  exactEdges i j := by
    match i, j with
    | 0,0 | 0,1 | 0,2 | 1,0 | 1,1 | 1,2 | 2,0 | 2,1 | 2,2 =>
      simp [three,reading,rule] <;> exact ⟨.higher,trivial⟩

def kept : Val (Fin 3) := fun i => i.val != 1

theorem agrees : Agrees slice.g kept := by
  intro v; match v with | 0 | 1 | 2 => simp [slice,three,kept]

theorem kept_mixed : mixed slice kept := ⟨0,2,rfl,rfl,by simp [slice,rule]⟩

theorem active_only (t : Provision) (e : Event) (h : active law reading t e) : t = rule 0 := by
  obtain ⟨m,r,n⟩ := h
  have d : e.day = 0 := r.1
  have m' := m
  simp only [law,List.mem_cons,List.not_mem_nil,or_false] at m
  rcases m with rfl|rfl|rfl
  · rfl
  · exact absurd ⟨rule 0,by simp [law],raw_all _ (by simp [law]) e d,.higher,trivial,.inl ⟨rfl,rfl⟩⟩ n
  · exact absurd ⟨rule 1,by simp [law],raw_all _ (by simp [law]) e d,.higher,trivial,.inr ⟨rfl,rfl⟩⟩ n

/-- The step from an agreeing assignment to a collision needs `Direct`. -/
theorem direct_needed : Agrees slice.g kept ∧ mixed slice kept ∧ ¬ Direct slice.g ∧ ¬ collision law reading := by
  have nc : ¬ collision law reading := by
    rintro ⟨e,p,q,a,b,d⟩; rw [active_only p e a,active_only q e b] at d; exact d rfl
  exact ⟨agrees,kept_mixed,fun d => nc (commonWitness slice d agrees kept_mixed),nc⟩

end Planted
end Priority
#print axioms Priority.sliceActive
#print axioms Priority.sliceConflict
#print axioms Priority.commonWitness
#print axioms Priority.atTop
#print axioms Priority.Planted.direct_needed
