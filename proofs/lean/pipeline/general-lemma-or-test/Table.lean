-- proof-id: pf-b4ec3b303aa2
/- No law is encoded here. The truth-table checks are exact: a set of clauses is reported unsatisfiable iff no assignment satisfies it,
and a set of rules is reported to have no single stable outcome iff that is so. -/
import Std
/-! Not merged with `GeneralTheorems.lean`: the same definitions stand twice in the formal packages, under the same names, once in
`formal/lean/lawspec/Library.lean` and once in `formal/lean/juris/Juris/Table.lean`. Lean refuses to load both ("environment already
contains 'Juris.right' from Library"), and the packages are kept as published, so neither file can import the other. -/
namespace Juris
abbrev State := Nat → Bool

def enumerate : List Nat → List State
  | [] => [fun _ => false]
  | x::xs => (enumerate xs).flatMap fun w => [fun y => if y=x then false else w y,
                                        fun y => if y=x then true else w y]

def table (xs : List Nat) := enumerate xs.eraseDups

theorem enum_complete (xs : List Nat) (v : State) : ∃ w ∈ enumerate xs, ∀ i ∈ xs, w i = v i := by
  induction xs with
  | nil => simp [enumerate]
  | cons x xs ih =>
    obtain ⟨w,h,a⟩ := ih
    refine ⟨fun y => if y=x then v x else w y,?_,?_⟩
    · simp only [enumerate,List.mem_flatMap]; refine ⟨w,h,?_⟩; cases v x <;> simp
    · intro i k; by_cases s : i=x
      · simp [s]
      · simp [s,a i ((List.mem_cons.mp k).resolve_left s)]
theorem covers (xs : List Nat) (v : State) : ∃ w ∈ table xs, ∀ i ∈ xs, w i = v i := by
  obtain ⟨w,h,e⟩ := enum_complete xs.eraseDups v
  exact ⟨w,h,fun i hi => e i (by simpa)⟩


abbrev Lit := Nat × Bool
abbrev Clauses := List (List Lit)
def names (cs : Clauses) := cs.flatten.map Prod.fst
def holds (cs : Clauses) (w : State) := ∀ c ∈ cs, ∃ l ∈ c, w l.1 = l.2

def unsat (cs : Clauses) :=
  !(table (names cs)).any fun w => cs.all fun c => c.any fun l => decide (w l.1 = l.2)

theorem sat_spec (cs : Clauses) : unsat cs = true ↔ ¬∃ v, holds cs v := by
  rw [unsat,Bool.not_eq_true',← Bool.not_eq_true]; apply not_congr
  simp only [List.any_eq_true,List.all_eq_true,decide_eq_true_eq,holds]
  constructor
  · rintro ⟨v,_,p⟩; exact ⟨v,p⟩
  · rintro ⟨v,p⟩; obtain ⟨w,h,e⟩ := covers (names cs) v; refine ⟨w,h,?_⟩
    intro c k; obtain ⟨l,m,a⟩ := p c k
    exact ⟨l,m,(e _ (List.mem_map.mpr ⟨l,List.mem_flatten.mpr ⟨c,k,m⟩,rfl⟩)).trans a⟩

abbrev Rule := Nat × (Bool ⊕ Lit)

def right (v : State) : (Bool ⊕ Lit) → Bool
  | .inl b => b
  | .inr l => decide (v l.1 = l.2)

def fixes (rs : List Rule) (v : State) := ∀ r ∈ rs, v r.1 = right v r.2

def support (rs : List Rule) := rs.flatMap fun r => r.1 :: r.2.elim (fun _ => []) (fun l => [l.1])

theorem fixed_local (rs : List Rule) (v w : State) (ok : ∀ i ∈ support rs, w i = v i)
    (s : fixes rs v) : fixes rs w := by
  intro r h
  rw [ok _ (List.mem_flatMap.mpr ⟨r,h,by simp⟩),s _ h]
  cases e : r.2 with
  | inl => rfl
  | inr l => simp only [right,ok l.1 (List.mem_flatMap.mpr ⟨r,h,by simp [e]⟩)]

def models (rs : List Rule) := (table (support rs)).filter fun v =>
    rs.all (fun r => decide (v r.1 = right v r.2))

theorem representative (rs : List Rule) (v : State) (h : fixes rs v) :
    ∃ w ∈ models rs, ∀ i ∈ support rs, w i = v i := by
  obtain ⟨w,m,e⟩ := covers (support rs) v
  refine ⟨w,?_,e⟩; simp only [models,List.mem_filter,List.all_eq_true,decide_eq_true_eq]
  exact ⟨m,fixed_local rs v w e h⟩

def uniqueModel (rs : List Rule) := (models rs).any fun v =>
    (models rs).all fun w => (support rs).all (fun i => decide (v i = w i))

theorem fixed_spec (rs : List Rule) : (!uniqueModel rs) = true ↔
    ¬∃ v, fixes rs v ∧ ∀ w, fixes rs w → ∀ i ∈ support rs, v i = w i := by
  have sound (v : State) (m : v ∈ models rs) : fixes rs v := by
    simp only [models,List.mem_filter,List.all_eq_true,decide_eq_true_eq] at m; exact m.2
  rw [Bool.not_eq_true',←Bool.not_eq_true]; apply not_congr
  simp only [uniqueModel,List.any_eq_true,List.all_eq_true,decide_eq_true_eq]
  constructor
  · rintro ⟨v,m,p⟩; refine ⟨v,sound v m,?_⟩; intro w h i k
    obtain ⟨t,ht,e⟩ := representative rs w h; exact (p t ht i k).trans (e i k)
  · rintro ⟨v,s,p⟩; obtain ⟨w,m,e⟩ := representative rs v s; refine ⟨w,m,?_⟩
    intro t ht i k; exact (e i k).trans (p t (sound t ht) i k)
end Juris

/-! Controls: one changed variable makes the clauses satisfiable, and a rule that denies itself has no stable outcome. -/
example : Juris.unsat [[(0,true)],[(0,false)]] = true := by decide
example : Juris.unsat [[(0,true)],[(1,false)]] = false := by decide
example : Juris.uniqueModel [(0,.inl true)] = true := by decide
example : Juris.uniqueModel [(0,.inr (0,false))] = false ∧ Juris.uniqueModel [(0,.inr (0,true))] = false := by decide
