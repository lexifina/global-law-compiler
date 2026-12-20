import Gap
namespace Notice

def days (xs : List Nat) : Cal := fun t => t ∈ xs

def OrdList : List Nat → Prop
  | [] => True
  | i :: xs => (∀ j ∈ xs, i ≤ j) ∧ OrdList xs

/-- Drop a head which can never have a mate, else take both heads. -/
def merge (w : Nat) : List Nat → List Nat → Pick
  | [], _ => none
  | _::_, [] => none
  | i::xs,j::ys =>
    if i+w ≤ j then merge w xs (j::ys)
    else if j+w ≤ i then merge w (i::xs) ys
    else some (i,j)
termination_by xs ys => xs.length + ys.length

variable {i j w h d : Nat} {xs ys : List Nat} {A B : Cal}

theorem Same {X Y : Cal} {p : Pick}
    (v : ∀ r s, Good w A B r s ↔ Good w X Y r s) : Ready w A B p ↔ Ready w X Y p := by
  cases p with
  | none => simp only [Ready,Can,v]
  | some t => obtain ⟨r,s⟩ := t; simp only [Ready,First,v]

theorem head_min (o : OrdList (i::xs)) {x : Nat} (u : days (i::xs) x) : i ≤ x := by
  rcases List.mem_cons.mp u with rfl|b
  · omega
  · exact o.1 x b

theorem trim {p : Pick} (o : OrdList (j::ys)) (l : i+w ≤ j) :
    Ready w (days (i::xs)) (days (j::ys)) p ↔ Ready w (days xs) (days (j::ys)) p := by
  apply Same; intro r s; constructor
  · rintro ⟨a,b,t⟩
    have f := head_min o b
    rcases List.mem_cons.mp a with rfl|h
    · omega
    · exact ⟨h,b,t⟩
  · rintro ⟨a,b,t⟩; exact ⟨List.mem_cons.mpr (Or.inr a),b,t⟩

theorem trim' {p : Pick} (o : OrdList (i::xs)) (l : j+w ≤ i) :
    Ready w (days (i::xs)) (days (j::ys)) p ↔ Ready w (days (i::xs)) (days ys) p := by
  apply Same; intro r s; constructor
  · rintro ⟨a,b,t⟩
    have f := head_min o a
    rcases List.mem_cons.mp b with rfl|h
    · omega
    · exact ⟨a,h,t⟩
  · rintro ⟨a,b,t⟩; exact ⟨a,List.mem_cons.mpr (Or.inr b),t⟩

theorem readyMerge (w : Nat) (a : OrdList xs) (b : OrdList ys) :
    Ready w (days xs) (days ys) (merge w xs ys) := by
  induction xs generalizing ys with
  | nil => simp [merge,Ready,Can,Good,days]
  | cons i xs ih =>
    induction ys with
    | nil => simp [merge,Ready,Can,Good,days]
    | cons j ys jh =>
      rw [merge]; split
      next x => exact (trim b x).mpr (ih a.2 b)
      next x =>
        split
        next y => exact (trim' a y).mpr (jh b.2)
        next y =>
          refine ⟨⟨by simp [days],by simp [days],by omega⟩,?_⟩
          intro r s g
          have := head_min a g.1
          have := head_min b g.2.1
          omega

theorem samePick {p q : Pick} (u : Ready w A B p) (v : Ready w A B q) : p = q := by
  match p,q with
  | none,none => rfl
  | none,some (x,y) => exact False.elim (u ⟨x,y,v.1⟩)
  | some (i,j),none => exact False.elim (v ⟨i,j,u.1⟩)
  | some (i,j),some (x,y) =>
    obtain ⟨f,k⟩ := u.2 _ _ v.1
    obtain ⟨a,b⟩ := v.2 _ _ u.1
    have := k (by omega)
    have := b (by omega)
    have : i=x := by omega
    have : j=y := by omega
    subst i j; rfl

/-- Suffix not observed today is not consulted by today's prefix. -/
def takeTo (t : Nat) (xs : List Nat) : List Nat := xs.filter (fun x => decide (x ≤ t))

theorem obs (xs : List Nat) (d h : Nat) : Seen d h (days xs) (days (takeTo (d+h) xs)) := by
  intro t u; simp [days,takeTo,u]

theorem ordTo (t : Nat) (a : OrdList xs) : OrdList (takeTo t xs) := by
  induction xs with
  | nil => exact trivial
  | cons i xs ih =>
    by_cases b : i≤t
    · rw [takeTo,List.filter_cons,ite_eq_left (decide_eq_true b)]
      exact ⟨fun j k => a.1 j (List.mem_filter.mp k).1, ih a.2⟩
    · simp only [takeTo,List.filter_cons,b,decide_false,Bool.false_eq_true,↓reduceIte]; exact ih a.2

def report (w h d : Nat) (xs ys : List Nat) :=
  logAt d (merge w (takeTo (d+h) xs) (takeTo (d+h) ys))

theorem streaming (a : OrdList xs) (b : OrdList ys) (k : w≤h+1) (d : Nat) :
    report w h d xs ys = logAt d (merge w xs ys) := by
  let u := readyMerge w a b
  let v := readyMerge w (ordTo (d+h) a) (ordTo (d+h) b)
  have l := obs xs d h
  have r := obs ys d h
  unfold report
  by_cases e : merge w xs ys = merge w (takeTo (d+h) xs) (takeTo (d+h) ys)
  · exact congrArg (logAt d) e.symm
  exact (side k l.rev r.rev v u (Ne.symm e)).trans (side k l r u v e).symm

theorem guaranteed (a : OrdList xs) (b : OrdList ys) (k : w≤h+1)
    (v : Can w (days xs) (days ys)) :
    ∃ i j t, days xs i ∧ days ys j ∧ (i<t ∧ j<t ∧ t≤i+w ∧ t≤j+w) ∧
    ∀ d, report w h d xs ys = (mark d i,mark d j) := by
  have f := readyMerge w a b
  cases e : merge w xs ys with
  | none => rw [e] at f; exact False.elim (f v)
  | some r =>
    obtain ⟨i,j⟩ := r
    rw [e] at f
    obtain ⟨t,u⟩ := (post w i j).mpr f.1.2.2
    exact ⟨i,j,t,f.1.1,f.1.2.1,u,fun d => by rw [streaming a b k,e]; rfl⟩
#print axioms streaming
#print axioms guaranteed
#print axioms samePick
end Notice
