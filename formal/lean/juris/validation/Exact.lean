import Juris
import CaseKit
import CaseRelay
import CaseBirth
import CaseSeats
import arrows.Bounds
import roots.Rank
import ladder.Check
import stages.Choice
import Replay

/-! glc-prov: method. Exact forms of results proved elsewhere in one direction, or under a condition that is not
needed. The older statements keep their names; each is a corollary of the form here. Nothing here is about a law. -/

namespace Juris

/-- `fit_time` with its converse: a common time exists exactly when no lower bound passes an upper bound. -/
theorem fit_time_iff (lo hi : List Int) :
    (∃ t, (∀ l ∈ lo, l ≤ t) ∧ ∀ h ∈ hi, t ≤ h) ↔ ∀ l ∈ lo, ∀ h ∈ hi, l ≤ h :=
  ⟨fun ⟨_,a,b⟩ l m h k => Int.le_trans (a l m) (b h k), fit_time lo hi⟩

/-- `path_yes` with its converse: every walk has a list of link numbers that the checker accepts. -/
theorem path_iff (es : Links) (i j : Int) : Walk es i j ↔ ∃ ks, steps es.toArray j i ks = true := by
  refine ⟨fun p => ?_, fun ⟨ks,h⟩ => path_yes es i j ks h⟩
  induction p with
  | stay => exact ⟨[],by simp [steps]⟩
  | more h _ ih =>
    obtain ⟨ks,k⟩ := ih
    obtain ⟨n,e⟩ := List.mem_iff_getElem?.mp h
    exact ⟨n::ks,by simp [steps,e,k]⟩

/-- `loop_yes` with its converse. -/
theorem loop_iff (es : Links) : (∃ a b, (a,b) ∈ es ∧ Walk es b a) ↔
    ∃ a b ks, (a,b) ∈ es ∧ steps es.toArray a b ks = true := by
  simp only [path_iff]
  exact ⟨fun ⟨a,b,m,ks,h⟩ => ⟨a,b,ks,m,h⟩, fun ⟨a,b,ks,m,h⟩ => ⟨a,b,m,ks,h⟩⟩

/-- `path_no` with its converse: a missing route always has a finite side that the checker accepts. -/
theorem path_no_iff (es : Links) (i j : Int) : ¬Walk es i j ↔
    ∃ s : Int → Bool, (s i && !s j && es.all (fun e => !s e.1 || s e.2)) = true := by
  refine ⟨fun h => ⟨conn es i,?_⟩, fun ⟨s,h⟩ => path_no es i j s h⟩
  simp only [Bool.and_eq_true,List.all_eq_true,Bool.or_eq_true,Bool.not_eq_true',←Bool.not_eq_true,conn_spec]
  refine ⟨⟨.stay i,h⟩,fun e m => ?_⟩
  by_cases w : Walk es i e.1
  · exact .inr (chain w (.more m (.stay _)))
  · exact .inl w

/-- `loop_no` with its converse: links without a cycle always have a numbering that rises along every link.
    The number of a point is the number of links from which it can be reached. -/
theorem loop_no_iff (es : Links) : (¬∃ a b, (a,b) ∈ es ∧ Walk es b a) ↔
    ∃ r : Int → Int, (es.all fun e => decide (r e.1 < r e.2)) = true := by
  refine ⟨fun h => ⟨fun v => (es.countP fun e => conn es e.2 v : Nat),?_⟩, fun ⟨r,k⟩ => loop_no es r k⟩
  simp only [List.all_eq_true,decide_eq_true_eq]
  intro e m
  have grow : ∀ x ∈ es, conn es x.2 e.1 = true → conn es x.2 e.2 = true := by
    intro x _ w; exact (conn_spec ..).mpr (chain ((conn_spec ..).mp w) (.more m (.stay _)))
  obtain ⟨l,r,rfl⟩ := List.append_of_mem m
  have at0 : conn (l ++ e :: r) e.2 e.1 = false := by
    cases c : conn (l ++ e :: r) e.2 e.1 with
    | false => rfl
    | true => exact (h ⟨e.1,e.2,m,(conn_spec ..).mp c⟩).elim
  have at1 : conn (l ++ e :: r) e.2 e.2 = true := (conn_spec ..).mpr (.stay _)
  have L := List.countP_mono_left (l := l) (fun x k => grow x (by simp [k]))
  have R := List.countP_mono_left (l := r) (fun x k => grow x (by simp [k]))
  rw [List.countP_append,List.countP_append,List.countP_cons,List.countP_cons,at0,at1]
  simp only [Bool.false_eq_true,ite_false,ite_true]
  omega

/-! Difference constraints: a set of time limits is impossible exactly when it has a strict negative cycle. -/

theorem BoundPath.trans {V : Type} {e : V → V → Int → Prop} {i j k : V} {a b : Int}
    (p : BoundPath e i j a) (q : BoundPath e j k b) : BoundPath e i k (a+b) := by
  induction p with
  | nil => simpa using q
  | step h _ ih => rw [Int.add_assoc]; exact .step h (ih q)

private theorem lift_reduced (i : Int) (es : List Edge) {a b c : Int}
    (p : BoundPath (fun a d n => (a,d,n) ∈ reduceOne i es) a b c) :
    BoundPath (fun a d n => (a,d,n) ∈ es) a b c := by
  induction p with
  | nil => exact .nil _
  | step h _ ih =>
    simp only [reduceOne,rest,lowers,uppers,List.mem_append,List.mem_filter,List.mem_flatMap,List.mem_map,
      decide_eq_true_eq] at h
    rcases h with ⟨m,_⟩|⟨⟨q1,q2,q3⟩,⟨m,e,_⟩,⟨s1,s2,s3⟩,⟨n,f,_⟩,eq⟩
    · exact .step m ih
    · simp only at e f; subst e f
      obtain ⟨rfl,rfl,rfl⟩ : q1 = _ ∧ s2 = _ ∧ q3 + s3 = _ := by simpa [join] using eq
      rw [Int.add_assoc]; exact .step m (.step n ih)

private theorem negative_of (is : List Int) (es : List Edge)
    (cover : ∀ p ∈ es, p.1 ∈ is ∧ p.2.1 ∈ is) (no : ¬possible es) :
    ∃ i b, b < 0 ∧ BoundPath (fun a d n => (a,d,n) ∈ es) i i b := by
  have s : solveTimes is es = false := by
    cases h : solveTimes is es with
    | false => rfl
    | true => exact (no ((eliminate_all is es cover).mp h)).elim
  clear no cover
  induction is generalizing es with
  | nil => simp [solveTimes] at s
  | cons i is ih =>
    rw [solveTimes,Bool.and_eq_false_iff] at s
    rcases s with s|s
    · rw [←Bool.not_eq_true,noLoop,List.all_eq_true] at s
      simp only [Classical.not_forall,decide_eq_true_eq,not_or,Decidable.not_not] at s
      obtain ⟨⟨a,b,c⟩,m,e,n⟩ := s
      simp only at e n; subst e
      exact ⟨a,c+0,by omega,.step m (.nil _)⟩
    · obtain ⟨j,b,n,p⟩ := ih _ s
      exact ⟨j,b,n,lift_reduced i es p⟩

private theorem listed (es : List Edge) {i j b : Int}
    (p : BoundPath (fun a d n => (a,d,n) ∈ es) i j b) (z : Int) (neg : z+b < 0) :
    ∃ ks, addCost es.toArray j i z ks = true := by
  induction p generalizing z with
  | nil => exact ⟨[],by simp [addCost]; omega⟩
  | step h _ ih =>
    obtain ⟨n,e⟩ := List.mem_iff_getElem?.mp h
    obtain ⟨ks,k⟩ := ih _ (by rw [Int.add_assoc]; exact neg)
    exact ⟨n::ks,by simp [addCost,e,k]⟩

/-- `time_no` with its converse: every impossible set of limits has a negative cycle that the checker accepts,
    so the unit certificate never has to be replaced by a weighted one. -/
theorem time_no_iff (es : List Edge) : ¬possible es ↔
    ∃ i path, addCost es.toArray i i 0 path = true := by
  refine ⟨fun h => ?_, fun ⟨i,p,h⟩ => time_no es i p h⟩
  obtain ⟨i,b,n,p⟩ := negative_of (es.flatMap fun p => [p.1,p.2.1]) es (by
    intro p m; simp only [List.mem_flatMap]; exact ⟨⟨p,m,by simp⟩,p,m,by simp⟩) h
  obtain ⟨ks,k⟩ := listed es p 0 (by omega)
  exact ⟨i,ks,k⟩

/-- `negative_cycle` with its converse, for a finite list of limits. -/
theorem negative_cycle_iff (es : List Edge) : ¬possible es ↔
    ∃ i b, b < 0 ∧ BoundPath (fun a d n => (a,d,n) ∈ es) i i b := by
  constructor
  · exact negative_of (es.flatMap fun p => [p.1,p.2.1]) es (by
      intro p m; simp only [List.mem_flatMap]; exact ⟨⟨p,m,by simp⟩,p,m,by simp⟩)
  · rintro ⟨i,b,n,p⟩ ⟨x,h⟩; exact negative_cycle p n ⟨x,fun a d c m => h _ m⟩

/-- `missing_fact` exactly: a decider that sees only the extract exists if and only if
    equal extracts never have opposite outcomes. -/
theorem decidable_from_view {A B : Type} (view : A → B) (bad : A → Prop) :
    (∃ decideText : B → Bool, ∀ x, decideText (view x) = true ↔ bad x) ↔
      ∀ a b, view a = view b → (bad a ↔ bad b) := by
  classical
  constructor
  · rintro ⟨d,s⟩ a b e; rw [←s a,←s b,e]
  · intro h; refine ⟨fun y => decide (∃ a, view a = y ∧ bad a),fun x => ?_⟩
    simp only [decide_eq_true_eq]
    exact ⟨fun ⟨a,e,k⟩ => (h a x e).mp k, fun k => ⟨x,rfl,k⟩⟩

/-- `fixed_local` in both directions. -/
theorem fixed_local_iff (rs : List Rule) (v w : State) (ok : ∀ i ∈ support rs, w i = v i) :
    fixes rs v ↔ fixes rs w :=
  ⟨fixed_local rs v w ok, fixed_local rs w v (fun i h => (ok i h).symm)⟩

/-- `weekday_spec` for every remainder `w`, not only `w < 7`: the days that leave `w` after whole weeks. -/
theorem weekday_any (y m d w : Nat) : (∃ weeks, ordinal y m d = 7*weeks+w) ↔
    w ≤ ordinal y m d ∧ ordinal y m d % 7 = w % 7 := by
  constructor
  · rintro ⟨k,h⟩; omega
  · intro h; exact ⟨(ordinal y m d - w)/7,by omega⟩
end Juris

namespace Bounds
/-- `bounds` with reflexivity only at the two ends of the interval. -/
theorem bounds_ends {α : Type} {le : α → α → Prop} {x y : α} {P : α → Prop}
    (rx : le x x) (ry : le y y) (h : le x y) (m : Up le P) :
    ((∀ z, Between le x y z → P z) ↔ P x) ∧ ((∃ z, Between le x y z ∧ P z) ↔ P y) :=
  ⟨⟨fun a => a x ⟨rx,h⟩, fun a z t => m x z t.1 a⟩,
   ⟨fun ⟨z,t,a⟩ => m z y t.2 a, fun a => ⟨y,⟨h,ry⟩,a⟩⟩⟩

/-- `cut` without `i ≠ j`: the closed side has to hold what one step from `i` reaches, not `i` itself. -/
theorem cut_any {V : Type} (E : Edges V) (i j : V) :
    ¬Trail E i j ↔ ∃ M : V → Prop, (∀ b, E i b → M b) ∧ ¬M j ∧ ∀ a b, M a → E a b → M b := by
  have snoc : ∀ {a b c}, Trail E a b → E b c → Trail E a c := by
    intro a b c p e
    induction p with
    | edge f => exact .first f (.edge e)
    | first f _ ih => exact .first f (ih e)
  constructor
  · intro miss; exact ⟨Trail E i,fun _ e => .edge e,miss,fun _ _ p e => snoc p e⟩
  · rintro ⟨M,s,n,c⟩ p; apply n; clear n
    have go : ∀ {a b}, Trail E a b → (∀ x, E a x → M x) → M b := by
      intro a b p
      induction p with
      | edge e => exact fun s => s _ e
      | first e _ ih => exact fun s => ih (fun x f => c _ _ (s _ e) f)
    exact go p s
end Bounds

namespace Dependency
private inductive At {V : Type} (b : Book V) : Nat → V → Prop where
  | base {i d} (e : b i = .inl d) : At b 0 i
  | step {i j s k} (e : b i = .inr (j,s)) (p : At b k j) : At b (k+1) i

private theorem At.same {V : Type} {b : Book V} {k : Nat} {i : V} (p : At b k i) : ∀ {m}, At b m i → k = m := by
  induction p with
  | base e => intro m q; cases q with
    | base => rfl
    | step f _ => simp [e] at f
  | step e _ ih => intro m q; cases q with
    | base f => simp [e] at f
    | step f q => cases Sum.inr.inj (e.symm.trans f); rw [ih q]

/-- `down_ok` with its converse: whenever there is exactly one solution, heights that show it exist. -/
theorem down_iff {n : Nat} (b : Lines n) : unique b ↔ ∃ r, down b r = true := by
  refine ⟨fun h => ?_, fun ⟨_,k⟩ => down_ok k⟩
  have T : ∀ i, ∃ k, At b k i := by
    intro i; obtain ⟨_,p⟩ := (iff_total b).mp h i
    induction p with
    | base e => exact ⟨0,.base e⟩
    | step e _ ih => obtain ⟨k,q⟩ := ih; exact ⟨k+1,.step e q⟩
  refine ⟨fun i => Classical.choose (T i),?_⟩
  unfold down; apply decide_eq_true; intro i
  cases e : b i with
  | inl => rfl
  | inr x =>
    obtain ⟨j,s⟩ := x
    have a := At.same (.step e (Classical.choose_spec (T j))) (Classical.choose_spec (T i))
    simp only [decide_eq_true_eq]; omega

/-- `region_ok` with its converse: without exactly one solution there is a region that shows it. -/
theorem region_iff {n : Nat} (b : Lines n) : ¬unique b ↔ ∃ r, region b r = true := by
  classical
  refine ⟨fun h => ?_, fun ⟨_,k⟩ => region_ok k⟩
  rw [iff_total] at h
  obtain ⟨i,hi⟩ := Classical.not_forall.mp h
  refine ⟨fun j => decide (¬∃ d, Ends b j d),?_⟩
  unfold region; apply decide_eq_true
  refine ⟨⟨i,by simpa using hi⟩,fun j => ?_⟩
  cases e : b j with
  | inl d => simp only [decide_not,Bool.not_not,decide_eq_true_eq]; exact ⟨d,.base e⟩
  | inr x =>
    obtain ⟨k,s⟩ := x
    have same : (∃ d, Ends b j d) ↔ ∃ d, Ends b k d := by
      constructor
      · rintro ⟨_,p⟩; cases p with
        | base f => simp [e] at f
        | step f q => cases Sum.inr.inj (e.symm.trans f); exact ⟨_,q⟩
      · rintro ⟨_,p⟩; exact ⟨_,.step e p⟩
    simp [same]
end Dependency

namespace Schedule
/-- `range_sound` and `range_complete` together. -/
theorem range_iff {a : Row} {hi t : Nat} (v : a.start ≤ hi) (levels i : Nat) :
    AbsentIn a hi t levels i ↔ ∃ xs, xs.length = levels ∧ validCuts a hi t xs i = true :=
  ⟨range_complete v levels i, fun ⟨xs,l,c⟩ => l ▸ range_sound xs i c⟩
end Schedule

namespace Choice
/-- `refusal_cover` with its converse: no act passes every rule exactly when a few of the rules,
    at most one for each act, already refuse every act. -/
theorem refusal_cover_iff (as : List Nat) (ps : List Timed) :
    (¬∃ a ∈ as, ∀ p ∈ ps, a ∈ p.actions) ↔
      ∃ qs : List Timed, qs.length ≤ as.length ∧ (∀ p ∈ qs, p ∈ ps) ∧ ∀ a ∈ as, ∃ p ∈ qs, a ∉ p.actions :=
  ⟨refusal_cover as ps, fun ⟨_,_,s,h⟩ ⟨a,m,k⟩ => let ⟨p,q,n⟩ := h a m; n (k p (s p q))⟩
end Choice

/-- `overOthers` without `v ≤ t`. -/
theorem overOthers_any (v t : Nat) (s : Bool) :
    majority v t s = true ↔ (if s then v > t-v else v ≥ t-v) := by
  cases s <;> simp [majority] <;> omega

/-- `steady` with the exact condition: the count changes at `x+1` exactly when more or fewer rows open there than close. -/
theorem steady_iff (t : List Band) (x : Nat) : count t (x+1) = count t x ↔
    (t.filter fun b => covers b (x+1) && !covers b x).length = (t.filter fun b => covers b x && !covers b (x+1)).length := by
  unfold count
  have split : ∀ (p q : Band → Bool), (t.filter p).length = (t.filter fun b => p b && q b).length + (t.filter fun b => p b && !q b).length := by
    intro p q
    induction t with
    | nil => rfl
    | cons b t ih => simp only [List.filter_cons]; cases p b <;> cases q b <;> simp_all <;> omega
  have a := split (covers · (x+1)) (covers · x)
  have b := split (covers · x) (covers · (x+1))
  have c : (t.filter fun b => covers b x && covers b (x+1)) = t.filter fun b => covers b (x+1) && covers b x := by
    congr 1; funext b; exact Bool.and_comm ..
  rw [c] at b
  omega

namespace Macro
/-- `survivor` with its converse: more than `n` cases exist exactly when no `n` deletions use them up. -/
theorem survivor_iff {α : Type} (n : Nat) (P : α → Prop) :
    Many n P ↔ ∀ X : List α, X.length ≤ n → ∃ x, P x ∧ x ∉ X := by
  refine ⟨survivor, fun h => ?_⟩
  have grow : ∀ m, m ≤ n+1 → ∃ l : List α, l.Nodup ∧ l.length = m ∧ ∀ x ∈ l, P x := by
    intro m
    induction m with
    | zero => exact fun _ => ⟨[],by simp⟩
    | succ m ih =>
      intro k
      obtain ⟨l,nd,e,ok⟩ := ih (by omega)
      obtain ⟨x,p,no⟩ := h l (by omega)
      exact ⟨x::l,by simp [no,nd],by simp [e],by simpa using ⟨p,ok⟩⟩
  obtain ⟨l,nd,e,ok⟩ := grow (n+1) (by omega)
  exact ⟨l,nd,by omega,ok⟩

/-- `exact_criterion` for any roster: a country listed twice does no harm. -/
theorem exact_criterion_any {Country Chapter : Type} (roster : List Country)
    (S : Country → Country → Chapter → Prop) (t k : Nat) :
    TwoSteps roster S t k ↔ Criterion roster S t k := by
  classical
  refine ⟨?_, criterion_suffices roster S t k⟩
  intro ok X small x mx y my ne
  by_cases d : Link S X x y
  · exact .inl d
  refine .inr ((survivor_iff ..).mpr fun D le => ?_)
  let D' := D.filter fun z => decide (z ≠ x ∧ z ≠ y)
  have nx : x ∉ D' := by simp [D']
  have ny : y ∉ D' := by simp [D']
  obtain ⟨z,via,no⟩ := (ok X small D' (Nat.le_trans (List.length_filter_le ..) le) x mx nx y my ny ne).resolve_left d
  exact ⟨z,via,fun m => no (by simp [D',m,Ne.symm via.2.1.1,via.2.2.1])⟩
end Macro

/-- `rounded` for an even starting number as well: the seat total is always the next odd number. -/
theorem rounded_any (base d : Nat) : adjust (base + (d + 99999)/100000) =
    base + (base+1)%2 + 2*((d + 199999 - 100000*((base+1)%2))/200000) := by
  unfold adjust; split <;> omega

namespace Juris
/-! Completeness of the clause certificates: `from_trace` misses no contradiction. -/

private def grown (db : DB) (ss : List ProofStep) : DB := ss.foldl (fun d s => d.push s.1) db

private theorem grown_mem {db : DB} {ss : List ProofStep} {c : List Lit} (h : c ∈ db) : c ∈ grown db ss := by
  induction ss generalizing db with
  | nil => exact h
  | cons s ss ih => exact ih (Array.mem_push.mpr (.inl h))

private theorem grown_append (db : DB) (ss ts : List ProofStep) : grown db (ss++ts) = grown (grown db ss) ts := by
  simp [grown]

private theorem learn (B : Clauses) (xs : List Nat) : ∀ (db : DB) (c : List Lit), (∀ e ∈ B, e ∈ db) →
    (∀ e ∈ B, ∀ l ∈ e, l.1 ∈ xs ∨ l.1 ∈ c.map Prod.fst) → (∀ x, ¬((x,true) ∈ c ∧ (x,false) ∈ c)) →
    (∀ v, holds B v → ∃ l ∈ c, v l.1 = l.2) →
    ∃ ss, c ∈ grown db ss ∧ ∀ tail, replay (grown db ss) tail = true → replay db (ss++tail) = true := by
  have add : ∀ (db : DB) (c : List Lit) (hs : List Nat), rup db c hs = true →
      c ∈ grown db [(c,hs)] ∧ ∀ tail, replay (grown db [(c,hs)]) tail = true → replay db ([(c,hs)]++tail) = true := by
    intro db c hs h
    refine ⟨Array.mem_push.mpr (.inr rfl),fun tail t => ?_⟩
    simp only [List.cons_append,List.nil_append,replay,h,Bool.true_and,Bool.or_eq_true]
    exact .inr t
  induction xs with
  | nil =>
    intro db c sub vars cons sem
    let v : State := fun x => decide ((x,false) ∈ c)
    have off : ∀ l ∈ c, v l.1 ≠ l.2 := by
      rintro ⟨x,b⟩ m
      cases b
      · simp [v,m]
      · have := cons x; simp only [m,true_and] at this; simp [v,this]
    obtain ⟨e,m,bad⟩ : ∃ e ∈ B, ∀ l ∈ e, v l.1 ≠ l.2 := by
      apply Classical.byContradiction; intro none
      obtain ⟨l,m,h⟩ := sem v (fun e m => Classical.byContradiction fun k =>
        none ⟨e,m,fun l q r => k ⟨l,q,r⟩⟩)
      exact off l m h
    have inside : ∀ l ∈ e, l ∈ c := by
      rintro ⟨x,b⟩ q
      obtain ⟨⟨y,d⟩,p,eq⟩ := List.mem_map.mp ((vars e m _ q).resolve_left (by simp))
      simp only at eq; subst eq
      have n1 := bad _ q; have n2 := off _ p; simp only at n1 n2
      have : b = d := by revert n1 n2; cases b <;> cases d <;> cases v y <;> simp
      exact this ▸ p
    obtain ⟨n,at_n⟩ := Array.mem_iff_getElem?.mp (sub e m)
    refine ⟨[(c,[n])],add db c [n] ?_⟩
    have : e.filter (fun l => !(c.contains l)) = [] := by simpa using inside
    rw [rup,at_n]; simp only [this]
  | cons x xs ih =>
    intro db c sub vars cons sem
    by_cases known : x ∈ c.map Prod.fst
    · refine ih db c sub (fun e m l q => ?_) cons sem
      rcases vars e m l q with h|h
      · rcases List.mem_cons.mp h with h|h
        · exact .inr (h ▸ known)
        · exact .inl h
      · exact .inr h
    · have fresh : ∀ b, (x,b) ∉ c := fun b m => known (List.mem_map.mpr ⟨_,m,rfl⟩)
      have half : ∀ (b : Bool) (db : DB), (∀ e ∈ B, e ∈ db) → ∃ ss, ((x,b)::c) ∈ grown db ss ∧
          ∀ tail, replay (grown db ss) tail = true → replay db (ss++tail) = true := by
        intro b db sub
        refine ih db ((x,b)::c) sub (fun e m l q => ?_) (fun y => ?_) (fun v h => ?_)
        · rcases vars e m l q with h|h
          · rcases List.mem_cons.mp h with h|h
            · exact .inr (by simp [h])
            · exact .inl h
          · exact .inr (by simp only [List.map_cons,List.mem_cons]; exact .inr h)
        · have := cons y; have f := fresh true; have g := fresh false
          simp only [List.mem_cons,Prod.mk.injEq]
          rintro ⟨⟨rfl,p⟩|p,⟨h,q⟩|q⟩
          · simp [←p] at q
          · exact g q
          · exact f (h ▸ p)
          · exact this ⟨p,q⟩
        · obtain ⟨l,m,h⟩ := sem v h; exact ⟨l,by simp [m],h⟩
      obtain ⟨s1,m1,r1⟩ := half true db sub
      obtain ⟨s2,m2,r2⟩ := half false (grown db s1) (fun e m => grown_mem (sub e m))
      obtain ⟨n1,e1⟩ := Array.mem_iff_getElem?.mp (grown_mem (ss := s2) m1)
      obtain ⟨n2,e2⟩ := Array.mem_iff_getElem?.mp m2
      have none : c.filter (fun l => !(c.contains l)) = [] := by simp
      have step : rup (grown (grown db s1) s2) c [n1,n2] = true := by
        have f1 : ((x,true)::c).filter (fun l => !(c.contains l)) = [(x,true)] := by
          rw [List.filter_cons,none]; simp [fresh]
        have f2 : ((x,false)::c).filter (fun l => !(((x,false)::c).contains l)) = [] := by
          rw [List.filter_eq_nil_iff]; intro l m; rw [List.contains_iff_mem.mpr m]; decide
        rw [rup,e1]; simp only [f1]; rw [rup,e2]; simp only [flipLit,Bool.not_true,f2]
      obtain ⟨m3,r3⟩ := add _ c [n1,n2] step
      refine ⟨s1++(s2++[(c,[n1,n2])]),?_,fun tail t => ?_⟩
      · rw [grown_append,grown_append]; exact m3
      · rw [grown_append,grown_append] at t
        rw [List.append_assoc,List.append_assoc]
        exact r1 _ (r2 _ (r3 _ t))

/-- `from_trace` with its converse: every inconsistent set of clauses has a certificate that the checker accepts. -/
theorem from_trace_iff (cs : Clauses) : (¬∃ v, holds cs v) ↔ ∃ a, replay cs.toArray a = true := by
  refine ⟨fun no => ?_, fun ⟨a,h⟩ => from_trace cs a h⟩
  obtain ⟨ss,m,r⟩ := learn cs (names cs) cs.toArray [] (by simp)
    (fun e m l q => .inl (List.mem_map.mpr ⟨l,List.mem_flatten.mpr ⟨e,m,q⟩,rfl⟩)) (by simp)
    (fun v h => (no ⟨v,h⟩).elim)
  obtain ⟨n,e⟩ := Array.mem_iff_getElem?.mp m
  exact ⟨ss++[([],[n])],r _ (by simp [replay,rup,e])⟩
end Juris

open Juris in
/-- `cycleCert_sound` with its converse. -/
theorem cycleCert_iff (es : Links) : (∃ a b, (a,b) ∈ es ∧ Walk es b a) ↔ ∃ i j ks, cycleCert es i j ks = true := by
  rw [loop_iff]; simp only [cycleCert,Bool.and_eq_true,decide_eq_true_eq]

open Juris in
/-- `endCert_sound` with its converse. -/
theorem endCert_iff (es : Links) (i j : Int) (live : List Int) :
    (Walk es i j ∧ j ∉ live) ↔ ∃ ks, endCert es i j ks live = true := by
  rw [path_iff]; simp only [endCert,Bool.and_eq_true,absent_spec]
  constructor
  · rintro ⟨⟨ks,h⟩,n⟩; exact ⟨ks,h,fun ⟨b,m,e⟩ => n (e ▸ m)⟩
  · rintro ⟨ks,h,n⟩; exact ⟨⟨ks,h⟩,fun m => n ⟨j,m,rfl⟩⟩

open Juris in
/-- `swallow_spec` without `a ≤ b`: an empty range is inside every range. -/
theorem swallow_any (a b c d : Int) : decide (b < a ∨ (c ≤ a ∧ b ≤ d)) = true ↔
    ∀ x : Int, hit (a,b) x → hit (c,d) x := by
  by_cases h : a ≤ b
  · rw [←swallow_spec a b c d h]; simp only [decide_eq_true_eq]; omega
  · simp only [hit,decide_eq_true_eq]
    exact ⟨fun _ x k => by omega, fun _ => .inl (by omega)⟩
