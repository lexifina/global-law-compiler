import BackD
open List
namespace RuleSpan.Lex
variable {D : Book} {s : Text} {i : Nat} {h : Fact}

private def ready (D : Book) (s : Text) (i : Nat) := paint.go D s i 0 (s.drop i)

private theorem skipBusy (D : Book) (s : Text) (i b : Nat) (t : Text) :
    paint.go D s i b t = paint.go D s (i+b) 0 (t.drop b) := by
  induction b generalizing i t with
  | zero => simp
  | succ b ih =>
    cases t with
    | nil => simp [paint.go]
    | cons x xs =>
      rw [paint.go,ite_eq_left (Nat.succ_pos b),Nat.succ_sub_one,ih,drop_succ_cons,
        show i+1+b = i+b.succ by omega]

private theorem advanceOne {x : Char} {xs : Text} (q : s.drop i = x::xs) :
    s.drop (i+1) = xs := by rw [← drop_drop,q,drop_succ_cons,drop_zero]

private theorem painted (p : (probe D s i).head? = some h)
    (r : h.real D s) (a : i = h.atCp) :
    ready D s i = ⟨String.ofList h.entry.key,some h.entry.label⟩ :: ready D s h.stop := by
  cases q : s.drop i with
  | nil => have b := Fact.bound r; have := drop_eq_nil_iff.mp q; omega
  | cons x xs =>
    have b := Fact.bound r
    unfold Fact.stop at *
    have m : i+1+(h.entry.key.length-1) = h.atCp+h.entry.key.length := by omega
    unfold ready
    rw [q,paint.go,ite_eq_right (by decide),p]
    simp only
    rw [skipBusy,← advanceOne q,drop_drop,m]

private def Consistent (D : Book) (s : Text) (i : Nat) :=
    printText (ready D s i) = String.ofList (s.drop i) ∧
    ∀ h : Fact, h ∈ emitFacts i (ready D s i) ↔ h.real D s ∧ i ≤ h.atCp

private theorem miss {x : Char} {xs : Text} (q : s.drop i = x::xs)
    (p : (probe D s i).head? = none) (tail : Consistent D s (i+1)) : Consistent D s i := by
  have a : ready D s i = ⟨String.singleton x,none⟩ :: ready D s (i+1) := by
    unfold ready
    rw [q,paint.go,ite_eq_right (by decide),p,advanceOne q]
  unfold Consistent; rw [a]; constructor
  · rw [show ∀ (z : Piece) (ps : List Piece), printText (z::ps) = z.text ++ printText ps
        from fun z ps => by simp [printText],tail.1,advanceOne q,q,String.ofList_cons]
  · intro k
    simp only [emitFacts,String.length_singleton,tail.2,and_congr_right_iff]
    intro w
    have ne : i ≠ k.atCp := by
      intro t; have f := probe_iff.mpr (And.intro w t); rw [head?_eq_none_iff.mp p] at f; cases f
    omega

private theorem hit (ok : clean D s = true) (p : (probe D s i).head? = some h)
    (r : h.real D s) (a : i = h.atCp) (tail : Consistent D s h.stop) : Consistent D s i := by
  unfold Consistent; rw [painted p r a]; subst i
  constructor
  · have e := prefix_iff_eq_append.mp (real_iff.mp r).2.2
    rw [drop_drop] at e
    rw [show ∀ (z : Piece) (ps : List Piece), printText (z::ps) = z.text ++ printText ps
        from fun z ps => by simp [printText],tail.1]
    exact (String.ofList_append.symm.trans (congrArg String.ofList e))
  · intro k
    have eq : h.atCp + h.entry.key.length = h.stop := rfl
    simp only [emitFacts,String.length_ofList,String.toList_ofList,eq,mem_cons,tail.2]
    constructor
    · rintro (t|⟨b,e⟩)
      · rw [t]; exact ⟨r,Nat.le_refl _⟩
      · exact ⟨b,Nat.le_trans (Nat.le_of_lt (Fact.bound r).1) e⟩
    · rintro ⟨b,e⟩
      rcases Nat.lt_or_ge k.atCp h.stop with l|l
      · exact Or.inl (clean_iff.mp ok k h b r l (Nat.lt_of_le_of_lt e (Fact.bound b).1))
      · exact Or.inr ⟨b,l⟩

private theorem paintedAll (ok : clean D s = true) (i : Nat) : Consistent D s i := by
  cases q : s.drop i with
  | nil =>
    have n : ready D s i = [] := by simp [ready,q,paint.go]
    unfold Consistent; rw [n,q]; constructor
    · rfl
    · intro k
      refine ⟨fun w => (by cases w),?_⟩
      rintro ⟨w,_⟩; have b := Fact.bound w; have := drop_eq_nil_iff.mp q; omega
  | cons x xs =>
    cases p : (probe D s i).head? with
    | none => exact miss q p (paintedAll ok (i+1))
    | some h =>
      obtain ⟨_,u⟩ := head?_eq_some_iff.mp p
      obtain ⟨r,a⟩ := probe_iff.mp (by rw [u];exact mem_cons_self : h ∈ probe D s i)
      exact hit ok p r a (paintedAll ok h.stop)
termination_by s.length - i
decreasing_by
  · have : i < s.length := Nat.lt_of_not_ge fun l => by rw [drop_eq_nil_of_le l] at q; cases q
    omega
  · have b := Fact.bound r; omega

theorem lex06 (D : Book) (s : Text) : D06 D s := by
  intro p
  have z : paint D s = ready D s 0 := by simp [ready,paint]
  have ⟨x,y⟩ := paintedAll p 0
  rw [drop_zero] at x
  rw [z]; refine ⟨x,?_⟩
  unfold aligned; rw [x,String.toList_ofList]
  exact fun h => (y h).trans (by simp)

theorem lex05 (D : Book) (s : Text) : D05 D s := by
  constructor
  · exact fun p => ⟨paint D s,lex06 D s p⟩
  · rintro ⟨ps,k,w⟩
    have t := disjoint w; rwa [k,String.toList_ofList] at t
end RuleSpan.Lex
