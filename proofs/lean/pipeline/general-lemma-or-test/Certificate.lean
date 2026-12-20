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
end Juris
