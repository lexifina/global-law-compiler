import Swap
namespace Trade

def Sharp (n s : Nat) : Prop := 8 ≤ n ∧ 15 ≤ s ∧ (n = 8 → 564 ≤ s)

private theorem facts {a b i o s t x y : Nat} (e : Edge a b i o s t x y) :
    Sharp (a+b+i+o) (s+t+x+y) := by
  have h := small e
  have v := stock e
  unfold Sharp
  by_cases k : a+b+i+o ≤ 8
  · exact ⟨(h k).1, v, fun _ => (h k).2⟩
  · omega

theorem bounds {a b c d x y : Cell} (h : hit a b c d x y) :
    Sharp (a.n+b.n+c.n+d.n+x.n+y.n) (a.s+b.s+c.s+d.s+x.s+y.s) := by
  rcases order h with r|r
  · have f := facts (rows h r)
    unfold Sharp at *; omega
  · have f := facts (rows (rotate h) r)
    unfold Sharp at *; omega

theorem sizeReach : hit {n:=1,s:=127} {n:=1,s:=127} {n:=2,s:=2} {n:=2,s:=2}
    {n:=2,s:=306} {n:=0,s:=0} := by decide

theorem stockReach : hit {n:=2,s:=2} {n:=2,s:=2} {n:=1,s:=4} {n:=1,s:=3}
    {n:=4,s:=4} {n:=0,s:=0} := by decide

/- General ordered additive sum, using only monotonicity, commutation
   and associativity. Weights here are aggregate scores on the cells.
   No inference from failure to find a trade. -/
structure SumTest (R : Type) [Add R] [LE R] [LT R] : Prop where
  lo : ∀ i j : R, ¬ i ≤ j → j < i
  apart : ∀ i j : R, i ≤ j → j < i → False
  mono : ∀ i j k l : R, i ≤ j → k ≤ l → i+k ≤ j+l
  cross : ∀ a b c d x : R, (a+c+x)+(b+d+x) = (a+b+x)+(c+d+x)
  strict : ∀ i j k : R, i < k → j < k → i+j < k+k

theorem obstruction {a b c d x y : Cell} (h : hit a b c d x y)
    {R : Type} [Add R] [LE R] [LT R] (laws : SumTest R) (A B C D I q : R) :
    let V := a.power+b.power+c.power+d.power+x.power+y.power
    let S := a.s+b.s+c.s+d.s+x.s+y.s
    ¬ ((met V S a c x ↔ q ≤ A+C+I) ∧ (met V S b d x ↔ q ≤ B+D+I) ∧
       (met V S a b x ↔ q ≤ A+B+I) ∧ (met V S c d x ↔ q ≤ C+D+I)) := by
  intro V S fit
  obtain ⟨h1,h2,h3,h4⟩ := h
  obtain ⟨j,k,l,m⟩ := fit
  have yes := laws.mono _ _ _ _ (j.mp h1) (k.mp h2)
  have no := laws.strict _ _ q (laws.lo _ _ (mt l.mpr h3)) (laws.lo _ _ (mt m.mpr h4))
  rw [laws.cross] at yes
  exact laws.apart _ _ yes no
theorem integers : SumTest Int := by constructor <;> intros <;> omega
#print axioms bounds
#print axioms obstruction
#print axioms integers
end Trade
