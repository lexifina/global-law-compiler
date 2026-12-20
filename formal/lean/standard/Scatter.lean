import Roster
namespace Roster
open Trade Row

/- Expand all six-cell inputs. The first takes the surplus, every other
   position takes one. No row is introduced for empty cells. -/
def distribute (p q r t : Bool) (c : Cell) : Table :=
  if c.n = 0 then [] else
  ⟨c.s-c.n+1,p,q,r,t⟩ :: List.replicate (c.n-1) ⟨1,p,q,r,t⟩

def expand (a b c d i o : Cell) :=
  distribute true false true false a ++ distribute false true true false b ++
  distribute true false false true c ++ distribute false true false true d ++
  distribute true true true true i ++ distribute false false false false o

theorem rows (u v w z : Bool) (a : Cell) :
    (distribute u v w z a).length = a.n ∧ total (distribute u v w z a) = a.s := by
  by_cases h : a.n = 0
  · simp [distribute, h, total, a.live h]
  have := a.represented
  simp [distribute, h, total, List.sum_replicate_nat]; omega

theorem right (a b c d i o : Cell) : (expand a b c d i o).all valid := by
  have u (u v w z : Bool) (h : u.toNat+v.toNat = w.toNat+z.toNat) (x : Cell) :
      (distribute u v w z x).all valid := by
    rw [List.all_eq_true]; intro j hj
    unfold distribute at hj
    split at hj
    · simp at hj
    rcases List.mem_cons.mp hj with rfl | hr
    · simp [valid, equalUse, h]
    · have hj := List.eq_of_mem_replicate hr
      subst j; simp [valid, equalUse, h]
  simp only [expand, List.all_append, Bool.and_eq_true]
  repeat' first | constructor | exact u _ _ _ _ (by decide) _

theorem track (u v w z : Bool) (f : Pick) (a : Cell)
    (hf : ∀ k, f ⟨k,u,v,w,z⟩ = f ⟨0,u,v,w,z⟩) :
    (distribute u v w z a).filter f = if f ⟨0,u,v,w,z⟩ then distribute u v w z a else [] := by
  unfold distribute
  by_cases h : f ⟨0,u,v,w,z⟩ <;> split <;>
    simp only [List.filter_nil, List.filter_replicate, List.filter_cons, hf, h, ite_true, Bool.false_eq_true, ite_false]

private theorem restore {u v w z : Bool} {a : Cell} {xs : Table} {f : Pick} {ok : xs.all valid}
    (e : xs.filter f = distribute u v w z a) : cell ok f = a := by
  unfold cell
  have hn := congrArg List.length e
  have hs := congrArg total e
  rw [(rows u v w z a).1] at hn
  rw [(rows u v w z a).2] at hs
  simp only [hn, hs]

theorem complete (a b c d i o : Cell) :
    test (expand a b c d i o) ↔ hit a b c d i o := by
  refine (fold (right a b c d i o)).trans ?_
  apply iff_of_eq
  congr 1
  all_goals
    apply restore
    simp only [expand, List.filter_append]
    repeat rw [track _ _ _ _ _ _ (by intro; rfl)]
    simp [A,B,C,D,I,O] <;> rfl

#print axioms complete
end Roster
