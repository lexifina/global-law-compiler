-- proof-id: pf-666dbdd3c6a8
import Juris.Walk
import Juris.Diff
namespace Juris

def steps (es : Array (Int × Int)) (j : Int) : Int → List Nat → Bool
  | i,[] => decide (i=j)
  | i,k::ks => match es[k]? with
    | none => false
    | some (a,b) => decide (i=a) && steps es j b ks

theorem path_yes (es : Links) (i j : Int) (ks : List Nat)
    (h : steps es.toArray j i ks = true) : Walk es i j := by
  induction ks generalizing i with
  | nil => obtain rfl : i=j := by simpa [steps] using h
           exact .stay _
  | cons k ks ih =>
    rw [steps] at h
    split at h
    · contradiction
    next a b e =>
      have m := Array.mem_of_getElem? e
      simp only [Bool.and_eq_true,decide_eq_true_eq] at h; obtain ⟨rfl,g⟩ := h
      exact .more (b:=b) (by simpa using m) (ih _ g)

theorem loop_yes (es : Links) (i j : Int) (ks : List Nat)
    (h : steps es.toArray i j ks = true) (m : (i,j) ∈ es) :
    ∃ a b, (a,b) ∈ es ∧ Walk es b a := ⟨i,j,m,path_yes _ _ _ _ h⟩

theorem loop_no (es : Links) (r : Int → Int)
    (h : (es.all (fun e => decide (r e.1 < r e.2))) = true) :
    ¬∃ a b, (a,b) ∈ es ∧ Walk es b a := by
  simp only [List.all_eq_true,decide_eq_true_eq] at h
  have mono {i j : Int} (p : Walk es i j) : r i ≤ r j := by
    induction p with
    | stay => exact Int.le_refl _
    | more m _ w => exact Int.le_trans (Int.le_of_lt (h _ m)) w
  rintro ⟨a,b,m,p⟩
  exact Int.not_lt_of_ge (mono p) (h _ m)

theorem path_no (es : Links) (i j : Int) (s : Int → Bool)
    (h : s i && !s j && es.all (fun e => !s e.1 || s e.2)) : ¬Walk es i j := by
  simp only [Bool.and_eq_true,Bool.not_eq_true',List.all_eq_true,Bool.or_eq_true] at h
  apply (cut_spec es i j).mpr
  exact ⟨fun a => s a, h.1.1,by simp [h.1.2],fun a b e p => (h.2 _ e).resolve_left (by simp [p])⟩

/-- Sum the upper bounds along a chain. A strict negative cycle proves
    inconsistency: it is a Farkas certificate with unit multiplicities. -/
def addCost (es : Array Edge) (j : Int) : Int → Int → List Nat → Bool
  | i,z,[] => decide (i=j ∧ z<0)
  | i,z,k::ks => match es[k]? with
    | none => false
    | some (a,b,c) => decide (i=a) && addCost es j b (z+c) ks

theorem sum_negative (es : List Edge) (x : Times) (sat : ∀ p ∈ es, onTime x p)
    (i j z : Int) (ks : List Nat) (h : addCost es.toArray j i z ks = true) :
    x i - x j + z < 0 := by
  induction ks generalizing i z with
  | nil => simp [addCost] at h; rw [h.1]; omega
  | cons k ks ih =>
    rw [addCost] at h
    split at h
    · contradiction
    next a b c e =>
      have m := Array.mem_of_getElem? e
      have t := sat (a,b,c) (by simpa using m)
      simp only [onTime] at t
      simp only [Bool.and_eq_true,decide_eq_true_eq] at h; obtain ⟨rfl,g⟩ := h
      have := ih _ _ g; omega

theorem time_no (es : List Edge) (i : Int) (path : List Nat)
    (p : addCost es.toArray i i 0 path = true) : ¬possible es := by
  rintro ⟨x,h⟩; have := sum_negative es x h i i 0 path p; omega

theorem time_yes (es : List Edge) (x : Times)
    (p : (es.all (fun e => decide (x e.1 - x e.2.1 ≤ e.2.2))) = true) : possible es :=
  ⟨x,by simpa [onTime] using p⟩
end Juris
