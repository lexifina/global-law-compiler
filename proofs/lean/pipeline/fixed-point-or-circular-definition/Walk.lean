-- proof-id: pf-0cf924ab7ac9
import Std
namespace Juris
abbrev Links := List (Int × Int)
inductive Walk (es : Links) : Int → Int → Prop where
  | stay (i) : Walk es i i
  | more {a b c} : (a,b) ∈ es → Walk es b c → Walk es a c
variable {a b i j k : Int} {es : Links}

theorem chain (p : Walk es i j) (q : Walk es j k) : Walk es i k := by
  induction p with
  | stay => exact q
  | more h _ ih => exact .more h (ih q)

theorem extend (p : Walk es i j) : Walk ((a,b)::es) i j := by
  induction p with
  | stay => exact .stay _
  | more h _ ih => exact .more (by simp [h]) ih

/-- Any walk over the enlarged graph can skip repeats of the new link. -/
theorem bypass : Walk ((a,b)::es) i j ↔ Walk es i j ∨ Walk es i a ∧ Walk es b j := by
  constructor
  · intro p
    induction p with
    | stay => exact .inl (.stay _)
    | @more i k j h _ ih =>
      rcases List.mem_cons.mp h with e|e
      · obtain ⟨rfl,rfl⟩ := Prod.mk.inj e
        exact .inr ⟨.stay _,ih.elim id And.right⟩
      · exact ih.elim (fun w => .inl (.more e w)) (fun s => .inr ⟨.more e s.1,s.2⟩)
  · rintro (p|⟨p,q⟩)
    · exact extend p
    · exact chain (extend p) (.more (by simp) (extend q))

def conn : Links → Int → Int → Bool
  | [],i,j => decide (i=j)
  | (a,b)::es,i,j => conn es i j || (conn es i a && conn es b j)

theorem conn_spec (es : Links) (i j : Int) : conn es i j = true ↔ Walk es i j := by
  induction es generalizing i j with
  | nil =>
    simp only [conn,decide_eq_true_eq]
    constructor
    · rintro rfl; exact .stay _
    · intro p; cases p with
      | stay => rfl
      | more h _ => simp at h
  | cons e es ih => cases e; simp only [conn,Bool.or_eq_true,Bool.and_eq_true,ih,bypass]

theorem reach_spec (i j : Int) (es : Links) : (!conn es i j) = true ↔ ¬Walk es i j := by
  simp [←Bool.not_eq_true,conn_spec]

theorem cycle_spec (es : Links) : (es.any (fun p => conn es p.2 p.1)) = true ↔
    ∃ i j, (i,j) ∈ es ∧ Walk es j i := by
  simp [conn_spec]

/-- A closed set separates an unreachable destination even in a very large graph. -/
theorem cut_spec (es : Links) (i j : Int) : ¬Walk es i j ↔
    ∃ side : Int → Prop, side i ∧ ¬side j ∧ ∀ a b, (a,b) ∈ es → side a → side b := by
  constructor
  · intro h; exact ⟨Walk es i,.stay i,h,fun a b e p => chain p (.more e (.stay b))⟩
  · rintro ⟨s,u,v,m⟩ p; apply v; clear v
    induction p with
    | stay => exact u
    | more h _ ih => exact ih (m _ _ h u)
end Juris

/-! Controls: links are followed in their direction only. -/
example : Juris.conn [(1,2),(2,3)] 1 3 = true ∧ Juris.conn [(1,2),(2,3)] 3 1 = false := by decide
