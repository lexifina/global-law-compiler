import Std
namespace Trade
/- Necessary constraints from two successful columns, two failing rows
   (top row misses on voting power, bottom on shares). Nat units. -/
structure Edge (a b i o s t x y : Nat) : Prop where
  top : 2 ≤ a
  bottom : a + 2 ≤ b
  sGe : a ≤ s
  tGe : b ≤ t
  xGe : i ≤ x
  yGe : o ≤ y
  xLive : i = 0 → x = 0
  yLive : o = 0 → y = 0
  split : t + 2 ≤ s
  hit : 3*(s+t+2*x+177*(a+b+2*i)) ≥ 4*(s+t+x+y+177*(a+b+i+o))
  miss : 20*(t+x) < 11*(s+t+x+y)
  gate : 3*(s+x+177*(a+i)) < 2*(s+t+x+y+177*(a+b+i+o))

variable {a b i o s t x y : Nat}
theorem adj (e : Edge a b i o s t x y) :
    2*x+354*i ≥ s+t+4*y+177*(a+b)+708*o ∧
    s+x+177*(a+i) < 2*t+2*y+354*(b+o) ∧
    9*(t+x) < 11*(s+y) := by
  have h := e.hit
  have m := e.miss
  have g := e.gate
  omega

theorem sharpen {p q k l : Nat}
    (hp : p+q+k ≤ 2*x) (hm : 9*(q+x) < 11*(p+y)) (hg : p+x < 2*q+l) :
    20*q+11*k < 13*x+11*y ∧ 20*x < 13*q+11*l+11*y := by
  have H := Nat.mul_le_mul_left 11 hp
  have G := Nat.mul_lt_mul_of_pos_left hg (by decide : 0 < 11)
  omega

theorem small (e : Edge a b i o s t x y) (h8 : a+b+i+o ≤ 8) :
    8 ≤ a+b+i+o ∧ 564 ≤ s+t+x+y := by
  have A := e.top
  have B := e.bottom
  have C := e.tGe
  obtain ⟨h,g,m⟩ := adj e
  have H : s+t+354+4*y ≤ 2*x := by clear m g; omega
  have h11 := Nat.mul_le_mul_left 11 H
  have M : 20*t+3894+33*y < 13*x := by clear h H g; omega
  have J : 306 ≤ x := by clear m h H h11 g; omega
  refine ⟨?_,?_⟩
  · apply Nat.le_of_not_gt; intro l
    have Z : i ≠ 0 := by have := e.xLive; clear h H h11 g m M; omega
    have Y : y = 0 := e.yLive (by clear h H h11 g m M; omega)
    have P : s+t+708 ≤ 2*x := by clear H h11 g m M; omega
    have G : s+x < 2*t+885 := by clear h H h11 m M P; omega
    obtain ⟨r,w⟩ := sharpen P m G
    have R := Nat.mul_lt_mul_of_pos_left r (by decide : 0 < 20)
    have W := Nat.mul_lt_mul_of_pos_left w (by decide : 0 < 13)
    clear m g h H h11 M J G P r w
    omega
  · clear g h H h11 M
    have : 254 ≤ s+y := by omega
    clear m; omega

theorem stock (e : Edge a b i o s t x y) : 15 ≤ s+t+x+y := by
  have T := e.top
  have B := e.bottom
  have D := e.tGe
  have L := e.split
  have H := e.xGe
  obtain ⟨h,_,m⟩ := adj e
  apply Nat.le_of_not_gt; intro hlt
  have : 4 ≤ i := by clear m; omega
  clear h
  omega
end Trade
