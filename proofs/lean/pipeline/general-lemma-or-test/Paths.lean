-- proof-id: pf-666dbdd3c6a8
/- No law is encoded here. Certificates for chains of cross-references and for systems of time limits: a listed path proves a link
or a cycle, a rank or a closed set proves that there is none, a negative cycle proves that no timetable exists, a timetable proves that one does. -/
import Juris.Walk
import Juris.Diff
/-! Not merged with `GeneralTheorems.lean`: the same definitions stand twice in the formal packages, under the same names, once in
`formal/lean/lawspec/Library.lean` and once in `formal/lean/juris/Juris/Paths.lean`. Lean refuses to load both ("environment already
contains 'Juris.right' from Library"), and the packages are kept as published, so neither file can import the other. -/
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

/-! Completeness: each kind of certificate exists whenever the claim is true, so no true claim is lost by asking for one. -/

theorem path_iff (es : Links) (i j : Int) : (∃ ks, steps es.toArray j i ks = true) ↔ Walk es i j := by
  refine ⟨fun ⟨ks,h⟩ => path_yes es i j ks h,fun p => ?_⟩
  induction p with
  | stay => exact ⟨[],by simp [steps]⟩
  | more m _ ih =>
    obtain ⟨ks,h⟩ := ih
    obtain ⟨k,lt,e⟩ := List.getElem_of_mem m
    exact ⟨k::ks,by simp [steps,lt,e,h]⟩

theorem path_no_iff (es : Links) (i j : Int) :
    (∃ s : Int → Bool, (s i && !s j && es.all (fun e => !s e.1 || s e.2)) = true) ↔ ¬Walk es i j := by
  refine ⟨fun ⟨s,h⟩ => path_no es i j s h,fun h => ⟨conn es i,?_⟩⟩
  simp only [Bool.and_eq_true,Bool.not_eq_true',List.all_eq_true,Bool.or_eq_true]
  refine ⟨⟨(conn_spec es i i).2 (.stay i),?_⟩,fun e m => ?_⟩
  · rw [← Bool.not_eq_true,conn_spec]; exact h
  · by_cases c : conn es i e.1 = true
    · exact .inr ((conn_spec es i e.2).2 (chain ((conn_spec es i e.1).1 c) (.more m (.stay _))))
    · exact .inl (by simpa using c)

/-- The rank of a label: the number of links that end where it can be reached from. -/
theorem loop_no_iff (es : Links) :
    (∃ r : Int → Int, (es.all (fun e => decide (r e.1 < r e.2))) = true) ↔ ¬∃ a b, (a,b) ∈ es ∧ Walk es b a := by
  refine ⟨fun ⟨r,h⟩ => loop_no es r h,fun h => ⟨fun v => (es.countP (fun e => conn es e.2 v) : Int),?_⟩⟩
  simp only [List.all_eq_true,decide_eq_true_eq]
  intro e m
  have grow : ∀ l : Links, (∀ x ∈ l, x ∈ es) →
      l.countP (fun x => conn es x.2 e.1) ≤ l.countP (fun x => conn es x.2 e.2) ∧
      (e ∈ l → l.countP (fun x => conn es x.2 e.1) < l.countP (fun x => conn es x.2 e.2)) := by
    intro l
    induction l with
    | nil => simp
    | cons x l ih =>
      intro sub
      have ⟨le,lt⟩ := ih (fun y q => sub y (List.mem_cons_of_mem _ q))
      have up : conn es x.2 e.1 = true → conn es x.2 e.2 = true := fun q =>
        (conn_spec _ _ _).2 (chain ((conn_spec _ _ _).1 q) (.more m (.stay _)))
      simp only [List.countP_cons]
      refine ⟨?_,fun q => ?_⟩
      · by_cases c : conn es x.2 e.1 = true
        · rw [up c,c]; simpa using le
        · rw [ite_eq_right c]; split <;> omega
      · rcases List.mem_cons.1 q with rfl|q
        · have no : ¬conn es e.2 e.1 = true := fun c => h ⟨e.1,e.2,m,(conn_spec _ _ _).1 c⟩
          have yes : conn es e.2 e.2 = true := (conn_spec _ _ _).2 (.stay _)
          rw [ite_eq_right no,ite_eq_left yes]; omega
        · have := lt q
          by_cases c : conn es x.2 e.1 = true
          · rw [up c,c]; simpa using this
          · rw [ite_eq_right c]; split <;> omega
  have := (grow es (fun _ q => q)).2 m
  exact_mod_cast this

/-- A chain of time limits from i to j with its total. -/
inductive Cost (es : List Edge) : Int → Int → Int → Prop where
  | one {a b c} : (a,b,c) ∈ es → Cost es a b c
  | more {a b c j z} : (a,b,c) ∈ es → Cost es b j z → Cost es a j (c+z)

theorem Cost.join {es : List Edge} {i j k y z : Int} (p : Cost es i j y) (q : Cost es j k z) : Cost es i k (y+z) := by
  induction p with
  | one m => exact .more m q
  | more m _ ih => rw [Int.add_assoc]; exact .more m (ih q)

theorem Cost.path {es : List Edge} {i j z : Int} (p : Cost es i j z) :
    ∃ ks, ∀ s, s + z < 0 → addCost es.toArray j i s ks = true := by
  induction p with
  | one m =>
    obtain ⟨k,lt,e⟩ := List.getElem_of_mem m
    exact ⟨[k],fun s h => by simp [addCost,lt,e,h]⟩
  | more m _ ih =>
    obtain ⟨ks,h⟩ := ih
    obtain ⟨k,lt,e⟩ := List.getElem_of_mem m
    exact ⟨k::ks,fun s q => by simp [addCost,lt,e]; exact h _ (by omega)⟩

theorem unsolved (all : List Edge) : ∀ (is : List Int) (es : List Edge),
    (∀ p ∈ es, Cost all p.1 p.2.1 p.2.2) → solveTimes is es = false → ∃ i z, z < 0 ∧ Cost all i i z
  | [],_,_,h => by simp [solveTimes] at h
  | i::is,es,real,h => by
    by_cases l : noLoop es = true
    · rw [solveTimes,l,Bool.true_and] at h
      refine unsolved all is _ (fun p m => ?_) h
      simp only [reduceOne,rest,lowers,uppers,List.mem_append,List.mem_filter,List.mem_flatMap,List.mem_map,
        decide_eq_true_eq] at m
      rcases m with ⟨m,_⟩|⟨q,⟨m,eq,_⟩,s,⟨n,es',_⟩,rfl⟩
      · exact real p m
      · have a := real q m; have b := real s n
        rw [eq] at a; rw [es'] at b
        exact a.join b
    · simp only [noLoop,List.all_eq_true,decide_eq_true_eq] at l
      obtain ⟨p,m,n⟩ : ∃ p ∈ es, ¬(p.1 ≠ p.2.1 ∨ 0 ≤ p.2.2) := by
        refine Classical.byContradiction fun q => l fun p m => Classical.byContradiction fun z => q ⟨p,m,z⟩
      have a := real p m
      have e : p.1 = p.2.1 := Classical.byContradiction fun q => n (.inl q)
      rw [← e] at a
      exact ⟨_,_,by omega,a⟩

/-- Exact: the time limits are incompatible iff some closed chain of them has a negative total. -/
theorem time_no_iff (es : List Edge) : (∃ i path, addCost es.toArray i i 0 path = true) ↔ ¬possible es := by
  refine ⟨fun ⟨i,path,p⟩ => time_no es i path p,fun h => ?_⟩
  have cover : ∀ p ∈ es, p.1 ∈ es.flatMap (fun p => [p.1,p.2.1]) ∧ p.2.1 ∈ es.flatMap (fun p => [p.1,p.2.1]) :=
    fun p m => ⟨List.mem_flatMap.2 ⟨p,m,by simp⟩,List.mem_flatMap.2 ⟨p,m,by simp⟩⟩
  have f : solveTimes (es.flatMap (fun p => [p.1,p.2.1])) es = false := by
    rw [← Bool.not_eq_true,eliminate_all _ _ cover]; exact h
  obtain ⟨i,z,neg,c⟩ := unsolved es _ es (fun p m => .one m) f
  obtain ⟨ks,q⟩ := c.path
  exact ⟨i,ks,q 0 (by omega)⟩

/-! Controls: a list that skips a link is no path, a rank that falls is refused, and limits with total 0 are compatible. -/
example : steps #[(1,2),(2,3)] 3 1 [0,1] = true ∧ steps #[(1,2),(2,3)] 3 1 [1] = false := by decide
example : ([(1,2),(2,1)] : Links).all (fun e => decide (e.1 < e.2)) = false := by decide
example : addCost #[(1,2,3),(2,1,-4)] 1 1 0 [0,1] = true ∧ addCost #[(1,2,3),(2,1,-3)] 1 1 0 [0,1] = false := by decide
end Juris
