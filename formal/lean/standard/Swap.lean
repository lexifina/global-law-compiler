import Floor
namespace Trade
/- Disjoint intersection cells; x and y common and outside. -/
structure Cell where
  n : Nat
  s : Nat
  represented : n ≤ s := by decide
  live : n = 0 → s = 0 := by decide

def Cell.power (r : Cell) := r.s + 177*r.n

def met (V S : Nat) (a b x : Cell) : Prop :=
  (a.power+b.power+x.power)*3 ≥ V*2 ∧ (a.s+b.s+x.s)*20 ≥ S*11
instance (V S : Nat) (a b x : Cell) : Decidable (met V S a b x) := by
  unfold met; infer_instance

def hit (a b c d x y : Cell) :=
  let V := a.power+b.power+c.power+d.power+x.power+y.power
  let S := a.s+b.s+c.s+d.s+x.s+y.s
  met V S a c x ∧ met V S b d x ∧ ¬met V S a b x ∧ ¬met V S c d x
instance (a b c d x y : Cell) : Decidable (hit a b c d x y) := by
  unfold hit; dsimp; infer_instance

variable {a b c d x y : Cell}

theorem rotate (h : hit a b c d x y) : hit c d a b x y := by
  simp only [hit, met] at *
  omega

def oriented (a b c d x y : Cell) :=
  3*(a.power+b.power+x.power) < 2*(a.power+b.power+c.power+d.power+x.power+y.power) ∧
  20*(c.s+d.s+x.s) < 11*(a.s+b.s+c.s+d.s+x.s+y.s)

theorem order (h : hit a b c d x y) : oriented a b c d x y ∨ oriented c d a b x y := by
  simp only [hit, met, oriented] at *
  omega

theorem step (r u : Cell) (l : u.s < r.s) (v : r.power < u.power) :
    0 < r.n ∧ r.n < u.n := by
  have hz := r.live
  unfold Cell.power at v
  omega

theorem rows (h : hit a b c d x y) (g : oriented a b c d x y) :
    Edge (a.n+b.n) (c.n+d.n) x.n y.n (a.s+b.s) (c.s+d.s) x.s y.s := by
  simp only [hit, met, oriented] at h g
  have A : d.s < a.s := by omega
  have B : c.s < b.s := by omega
  have ha := step a d A (by omega)
  have hb := step b c B (by omega)
  constructor
  · omega
  · omega
  · exact Nat.add_le_add a.represented b.represented
  · exact Nat.add_le_add c.represented d.represented
  · exact x.represented
  · exact y.represented
  · exact x.live
  · exact y.live
  · omega
  · unfold Cell.power at h; omega
  · omega
  · unfold Cell.power at g; omega
end Trade
