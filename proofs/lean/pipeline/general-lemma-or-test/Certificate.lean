-- proof-id: pf-e68ca93a8afe
import Juris.Table
namespace Juris

/- A deliberately small fragment of LRAT. No elimination of definitions or
   extension variables. Retain deleted clauses. Hints below use zero-based
   indices into the original array followed by successive proved clauses. -/
abbrev ProofStep := List Lit × List Nat
abbrev DB := Array (List Lit)

def flipLit (l : Lit) : Lit := (l.1, !l.2)
def rup (db : DB) (trail : List Lit) : List Nat → Bool
  | [] => false
  | i :: hs =>
    match db[i]? with
    | none => false
    | some c =>
      match c.filter (fun l => !(trail.contains l)) with
      | [] => true
      | [l] => rup db (flipLit l :: trail) hs
      | _ => false

def known (db : DB) (v : State) := ∀ c ∈ db, ∃ l ∈ c, v l.1 = l.2

theorem rup_spec (db : DB) (v : State) (h : known db v) (trail : List Lit) (hs : List Nat)
    (p : rup db trail hs = true) : ∃ l ∈ trail, v l.1 = l.2 := by
  induction hs generalizing trail with
  | nil => simp [rup] at p
  | cons i is ih =>
    rw [rup] at p
    split at p
    · contradiction
    next c hc =>
      obtain ⟨l,hl,t⟩ := h c (Array.mem_of_getElem? hc)
      by_cases a : l ∈ trail
      · exact ⟨l,a,t⟩
      have m : l ∈ c.filter (fun l => !(trail.contains l)) := by simp [hl,a]
      split at p
      · grind
      next y eq =>
        have e : l = y := by rw [eq] at m; simpa using m
        obtain ⟨r,b,d⟩ := ih _ p
        rcases List.mem_cons.mp b with b|b
        · simp [b,flipLit,←e,t] at d
        · exact ⟨r,b,d⟩
      · contradiction

def replay (db : DB) : List ProofStep → Bool
  | [] => false
  | (c,h)::ss => rup db c h && (c.isEmpty || replay (db.push c) ss)

theorem replay_spec (db : DB) (ss : List ProofStep) (p : replay db ss = true)
    (v : State) (t : known db v) : False := by
  induction ss generalizing db with
  | nil => simp [replay] at p
  | cons z ss ih =>
    rcases z with ⟨c,h⟩
    rw [replay,Bool.and_eq_true,Bool.or_eq_true] at p
    have q := rup_spec db v t c h p.1
    rcases p.2 with k|k
    · simp only [List.isEmpty_iff.mp k,List.not_mem_nil, false_and, exists_false] at q
    · apply ih _ k; intro r b
      rcases Array.mem_push.mp b with b|b
      · exact t _ b
      · exact b.symm ▸ q

theorem from_trace (cs : Clauses) (a : List ProofStep)
    (p : replay cs.toArray a = true) : ¬∃ v, holds cs v := by
  rintro ⟨v,h⟩
  exact replay_spec _ _ p v (fun c b => h c (by simpa using b))

theorem from_state (cs : Clauses) (v : State)
    (p : (cs.all fun c => c.any (fun l => decide (v l.1 = l.2))) = true) : ∃ w, holds cs w := by
  exact ⟨v,by simpa [holds] using p⟩
/-! Completeness: a set of clauses that no assignment satisfies always has a trace that `replay` accepts, so a refusal of every
trace means that the set is satisfiable. The trace built here splits on each variable in turn: `D` with `x` true and `D` with `x`
false give `D`. -/

theorem not_known (D : List Lit) (v : State) (h : ∀ l ∈ D, v l.1 ≠ l.2) (c : List Lit)
    (cov : ∀ l ∈ c, ∃ b, (l.1,b) ∈ D) (f : ∀ l ∈ c, v l.1 ≠ l.2) :
    c.filter (fun l => !(D.contains l)) = [] := by
  rw [List.filter_eq_nil_iff]
  intro l m
  obtain ⟨b,k⟩ := cov l m
  have e : l.2 = b := by
    have a := f l m; have d := h _ k
    generalize v l.1 = w at a d
    dsimp only at d
    generalize l.2 = y at a ⊢
    revert a d; cases w <;> cases b <;> cases y <;> simp
  have : l ∈ D := by rw [show l = (l.1,b) from Prod.ext rfl e]; exact k
  simp [this]

theorem split_step (db : DB) (D : List Lit) (x : Nat) (new : ∀ b, (x,b) ∉ D)
    (p : (x,true) :: D ∈ db) (n : (x,false) :: D ∈ db) : ∃ h, rup db D h = true := by
  obtain ⟨i,a⟩ := Array.getElem?_of_mem p
  obtain ⟨j,b⟩ := Array.getElem?_of_mem n
  have f : ∀ E : List Lit, (∀ l ∈ D, l ∈ E) → D.filter (fun l => !(E.contains l)) = [] := by
    intro E s; rw [List.filter_eq_nil_iff]; intro l m; simp [s l m]
  refine ⟨[i,j],?_⟩
  have one : ((x,true) :: D).filter (fun l => !(D.contains l)) = [(x,true)] := by
    rw [List.filter_cons_of_pos (by simp [new true]),f D (fun _ m => m)]
  have two : ((x,false) :: D).filter (fun l => !((flipLit (x,true) :: D).contains l)) = [] := by
    rw [List.filter_cons_of_neg (by simp [flipLit]),f _ (fun _ m => List.mem_cons_of_mem _ m)]
  rw [rup,a]; simp only [one]
  rw [rup,b]; simp only [two]

/-- A derived clause is added to the store; the empty clause ends the trace. -/
theorem emit (db : DB) (D : List Lit) (h : List Nat) (r : rup db D h = true)
    (k : ∃ ss, replay (db.push D) ss = true) : ∃ ss, replay db ss = true := by
  obtain ⟨ss,q⟩ := k; exact ⟨(D,h) :: ss,by simp [replay,r,q]⟩

theorem derive (cs : Clauses) (un : ¬∃ v, holds cs v) (xs : List Nat) (D : List Lit)
    (w : ∃ v : State, ∀ l ∈ D, v l.1 ≠ l.2)
    (cov : ∀ c ∈ cs, ∀ l ∈ c, l.1 ∈ xs ∨ ∃ b, (l.1,b) ∈ D)
    (db : DB) (sub : ∀ c ∈ cs, c ∈ db)
    (k : ∀ db' : DB, (∀ c ∈ db, c ∈ db') → D ∈ db' → ∃ ss, replay db' ss = true) :
    ∃ ss, replay db ss = true := by
  induction xs generalizing D db with
  | nil =>
    obtain ⟨v,h⟩ := w
    have : ∃ c ∈ cs, ∀ l ∈ c, v l.1 ≠ l.2 := by
      apply Classical.byContradiction; intro no
      refine un ⟨v,fun c m => Classical.byContradiction fun q => no ⟨c,m,fun l ml e => q ⟨l,ml,e⟩⟩⟩
    obtain ⟨c,m,f⟩ := this
    obtain ⟨i,a⟩ := Array.getElem?_of_mem (sub c m)
    refine emit db D [i] ?_ (k _ (fun c b => Array.mem_push.mpr (.inl b)) (Array.mem_push.mpr (.inr rfl)))
    rw [rup,a]; simp only [not_known D v h c (fun l b => by simpa using cov c m l b) f]
  | cons x xs ih =>
    by_cases old : ∃ b, (x,b) ∈ D
    · refine ih D w (fun c m l b => ?_) db sub k
      rcases cov c m l b with q|q
      · rcases List.mem_cons.mp q with q|q
        · exact .inr (q ▸ old)
        · exact .inl q
      · exact .inr q
    · have new : ∀ b, (x,b) ∉ D := fun b m => old ⟨b,m⟩
      have side (b : Bool) : ∃ v : State, ∀ l ∈ (x,b) :: D, v l.1 ≠ l.2 := by
        obtain ⟨v,h⟩ := w
        refine ⟨fun y => if y = x then !b else v y,fun l m => ?_⟩
        rcases List.mem_cons.mp m with e|m
        · subst e; simp
        · have : l.1 ≠ x := fun e => new l.2 (by rw [← e]; exact m)
          simp only [this,ite_false]; exact h l m
      have cov' (b : Bool) : ∀ c ∈ cs, ∀ l ∈ c, l.1 ∈ xs ∨ ∃ d, (l.1,d) ∈ (x,b) :: D := by
        intro c m l q
        rcases cov c m l q with q|⟨d,q⟩
        · rcases List.mem_cons.mp q with q|q
          · exact .inr ⟨b,by simp [q]⟩
          · exact .inl q
        · exact .inr ⟨d,List.mem_cons_of_mem _ q⟩
      refine ih _ (side true) (cov' true) db sub (fun d1 s1 m1 => ?_)
      refine ih _ (side false) (cov' false) d1 (fun c m => s1 c (sub c m)) (fun d2 s2 m2 => ?_)
      obtain ⟨h,r⟩ := split_step d2 D x new (s2 _ m1) m2
      exact emit d2 D h r (k _ (fun c b => Array.mem_push.mpr (.inl (s2 c (s1 c b)))) (Array.mem_push.mpr (.inr rfl)))

/-- Exact: some trace is accepted iff no assignment satisfies the clauses. -/
theorem trace_iff (cs : Clauses) : (∃ a, replay cs.toArray a = true) ↔ ¬∃ v, holds cs v := by
  refine ⟨fun ⟨a,p⟩ => from_trace cs a p,fun un => ?_⟩
  refine derive cs un (cs.flatten.map (·.1)) [] ⟨fun _ => false,by simp⟩
    (fun c m l q => .inl (List.mem_map_of_mem (List.mem_flatten.mpr ⟨c,m,q⟩))) _ (by simp) (fun db' _ m => ?_)
  obtain ⟨i,a⟩ := Array.getElem?_of_mem m
  exact ⟨[([],[i])],by simp [replay,rup,a]⟩

/-- A repeated literal does not get in the way: the clause is first shortened, then used. -/
example : replay #[[(0,true),(0,true)],[(0,false),(0,false)]] [([],[0,1])] = false ∧
    replay #[[(0,true),(0,true)],[(0,false),(0,false)]] [([(0,true)],[0]),([],[2,1])] = true := by decide
end Juris

/-! Controls: the same two steps are refused when one literal of the second clause names another variable, and when the last hint is missing. -/
example : Juris.replay #[[(0,true)],[(0,false)]] [([],[0,1])] = true := by decide
example : Juris.replay #[[(0,true)],[(1,false)]] [([],[0,1])] = false := by decide
example : Juris.replay #[[(0,true)],[(0,false)]] [([],[0])] = false := by decide
#print axioms Juris.trace_iff
