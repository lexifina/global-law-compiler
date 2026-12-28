-- proof-id: pf-69f8b10de582
import Juris.Parts
namespace Juris
abbrev Edge := Int × Int × Int
abbrev Times := Int → Int
def onTime (x : Times) (p : Edge) := x p.1 - x p.2.1 ≤ p.2.2
def possible (es : List Edge) := ∃ x, ∀ p ∈ es, onTime x p

def lowers (i : Int) (es : List Edge) := es.filter (fun p => decide (p.2.1 = i ∧ p.1 ≠ i))
def uppers (i : Int) (es : List Edge) := es.filter (fun p => decide (p.1 = i ∧ p.2.1 ≠ i))
def rest (i : Int) (es : List Edge) := es.filter (fun p => decide (p.1 ≠ i ∧ p.2.1 ≠ i))
def join (p q : Edge) : Edge := (p.1,q.2.1,p.2.2 + q.2.2)
def reduceOne (i : Int) (es : List Edge) :=
  rest i es ++ (lowers i es).flatMap fun p => (uppers i es).map (join p)
def noLoop (es : List Edge) := es.all fun p => decide (p.1 ≠ p.2.1 ∨ 0 ≤ p.2.2)

/-- Finite simultaneous lower and upper bounds, possibly absent. -/
theorem fit_time (lo hi : List Int) (ok : ∀ l ∈ lo, ∀ h ∈ hi, l ≤ h) :
    ∃ t, (∀ l ∈ lo, l ≤ t) ∧ ∀ h ∈ hi, t ≤ h := by
  induction lo with
  | nil =>
    clear ok; induction hi with
    | nil => exact ⟨0,by simp⟩
    | cons h hi ih =>
      obtain ⟨t,_,e⟩ := ih
      exact ⟨min t h,by simp, (fun k m => (List.mem_cons.mp m).elim (by intro; omega) (fun g => Int.le_trans (by omega) (e k g)))⟩
  | cons l lo ih =>
    obtain ⟨t,a,b⟩ := ih (fun k m => ok k (by simp [m]))
    refine ⟨max l t,?_,?_⟩
    · intro k m; rcases List.mem_cons.mp m with rfl | m
      · omega
      · have := a k m; omega
    · intro h m; have := b h m; have := ok l (by simp) h m; omega

theorem remove_time (i : Int) (es : List Edge) : possible es ↔
    noLoop es = true ∧ possible (reduceOne i es) := by
  simp only [noLoop,List.all_eq_true,decide_eq_true_eq,possible,reduceOne,onTime,List.mem_append,
    List.mem_flatMap,List.mem_map,lowers,uppers,rest,List.mem_filter]
  constructor
  · rintro ⟨x,h⟩; constructor
    · intro p m; have := h p m; by_cases e : p.1=p.2.1; rw [e] at this; omega; exact .inl e
    · refine ⟨x,?_⟩; rintro p (⟨m,_⟩|⟨q,⟨m,eq,_⟩,s,⟨n,es',_⟩,rfl⟩)
      · exact h p m
      · simp only [join]; have u := h q m; have v := h s n; rw [eq] at u; rw [es'] at v; omega
  · rintro ⟨ok,x,h⟩
    let lower (p : Edge) := x p.1 - p.2.2
    let upper (p : Edge) := x p.2.1 + p.2.2
    have together : ∀ l ∈ (lowers i es).map lower, ∀ u ∈ (uppers i es).map upper, l ≤ u := by
      simp only [lowers,uppers,List.mem_map,List.mem_filter,decide_eq_true_eq]
      rintro _ ⟨p,m,rfl⟩ _ ⟨q,n,rfl⟩
      have g := h _ (Or.inr ⟨p,m,q,n,rfl⟩); simp only [join] at g; unfold lower upper; omega
    obtain ⟨t,lt,gt⟩ := fit_time _ _ together
    refine ⟨fun a => if a=i then t else x a,?_⟩; intro p m; dsimp; split <;> rename_i a <;> split <;> rename_i b
    · have := ok p m; omega
    · have g := gt (upper p) (List.mem_map.mpr ⟨p,by simp [uppers,m,a,b],rfl⟩); unfold upper at g; omega
    · have g := lt (lower p) (List.mem_map.mpr ⟨p,by simp [lowers,m,a,b],rfl⟩); unfold lower at g; omega
    · exact h p (.inl ⟨m,a,b⟩)

def solveTimes : List Int → List Edge → Bool
  | [],_ => true
  | i::is,es => noLoop es && solveTimes is (reduceOne i es)

theorem eliminate_all (is : List Int) (es : List Edge)
    (cover : ∀ p ∈ es, p.1 ∈ is ∧ p.2.1 ∈ is) : solveTimes is es = true ↔ possible es := by
  induction is generalizing es with
  | nil =>
    have e : es = [] := by cases es with
      | nil => rfl
      | cons p ps => have := cover p (by simp); simp at this
    subst es; simp [solveTimes,possible]
  | cons i is ih =>
    rw [remove_time i, solveTimes,Bool.and_eq_true,ih]
    intro p h
    have k : ∀ a ∈ es, (a.1 ≠ i → a.1 ∈ is) ∧ (a.2.1 ≠ i → a.2.1 ∈ is) := by
      intro a m; obtain ⟨l,r⟩ := cover a m; simp only [List.mem_cons] at l r; grind
    simp only [reduceOne,rest,lowers,uppers,List.mem_append,List.mem_filter,List.mem_flatMap,List.mem_map,decide_eq_true_eq] at h
    rcases h with ⟨m,a,b⟩|⟨q,⟨m,_,a⟩,s,⟨n,_,b⟩,rfl⟩
    · exact ⟨(k p m).1 a,(k p m).2 b⟩
    · exact ⟨(k q m).1 a,(k s n).2 b⟩

theorem diff_spec (es : List Edge) :
    (!solveTimes (es.flatMap (fun p => [p.1,p.2.1])) es) = true ↔ ¬possible es := by
  rw [Bool.not_eq_true',←Bool.not_eq_true,eliminate_all]
  intro p h; simp only [List.mem_flatMap]; exact ⟨⟨p,h,by simp⟩,p,h,by simp⟩
end Juris

/-! Controls: a loop of limits with total 0 can be met, with total -1 it cannot. -/
example : Juris.solveTimes [1,2] [(1,2,3),(2,1,-3)] = true := by decide
example : Juris.solveTimes [1,2] [(1,2,3),(2,1,-4)] = false := by decide
