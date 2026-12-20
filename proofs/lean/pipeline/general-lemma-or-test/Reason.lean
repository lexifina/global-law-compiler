-- proof-id: pf-63b86fc78624
import orders.Layers

namespace Priority
variable {V : Type} {g : Graph V} {x : Val V} {r : V → Nat}

/-- A winner must justify itself against every attacker. A loser can give
just one reason. This ranking exists for more graphs than Ranked. -/
def Reason (g : Graph V) (x : Val V) (r : V → Nat) := ∀ v,
  if x v then ∀ u ∈ g v, x u = false ∧ r u < r v
  else ∃ u ∈ g v, x u = true ∧ r u < r v

theorem works (c : Reason g x r) : Agrees g x := by
  intro v; specialize c v; split at c
  · rename_i e; rw [e]; simp; exact fun u m => (c u m).1
  · obtain ⟨u,m,e,_⟩ := c; constructor
    · intro k; contradiction
    · intro k; rw [k u m] at e; contradiction

theorem forced (c : Reason g x r) {y : Val V} (h : Agrees g y) : y = x := by
  suffices k : ∀ n v, r v < n → y v = x v by funext v; exact k _ v (Nat.lt_succ_self _)
  intro n; induction n with
  | zero => intros; omega
  | succ n ih =>
    intro v lo; specialize c v; rw [Bool.eq_iff_iff,h]; split at c
    · rename_i a; rw [a]; simp; intro u m; obtain ⟨e,d⟩ := c u m; rw [ih u (by omega),e]
    · obtain ⟨u,m,e,d⟩ := c; constructor
      · intro k; have b := k u m; rw [ih u (by omega),e] at b; contradiction
      · intro k; contradiction

theorem rankedReason (d : Ranked g r) (h : Agrees g x) : Reason g x r := by
  intro v; split
  · rename_i e; exact fun u m => ⟨(h v).mp e u m, d v u m⟩
  · rename_i e; have w := mt (h v).mpr e; simp at w
    obtain ⟨u,m,k⟩ := w; exact ⟨u,m,k,d v u m⟩

/-- Failure to separate lower from upper bounds is not ambiguity. -/
def blocked : Graph (Fin 2) := fun i => if i.val = 0 then [0,1] else [0]

theorem notConverse :
    (∃ x, Agrees blocked x ∧ ∀ y, Agrees blocked y → y = x) ∧ ¬ ∃ x r, Reason blocked x r := by
  let y : Val (Fin 2) := fun i => i.val != 0
  have a : Agrees blocked y := by
    intro i; match i with | 0 | 1 => simp [blocked,y]
  have k (x) (h : Agrees blocked x) : x = y := by
    have p := h 0; have q := h 1
    simp [blocked] at p q
    funext i; match i with
    | 0 => simp [y]; by_cases e : x 0 = true <;> simp_all
    | 1 => simp [y]; by_cases e : x 0 = true <;> simp_all
  refine ⟨⟨y,a,k⟩,?_⟩
  rintro ⟨x,r,c⟩
  have e := k _ (works c); subst x
  have t := c 0; have u := c 1; simp [blocked,y] at t u; omega
end Priority
#print axioms Priority.works
#print axioms Priority.forced
#print axioms Priority.rankedReason
#print axioms Priority.notConverse
