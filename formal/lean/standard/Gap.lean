import Fork
namespace Notice
open Classical
noncomputable section
variable {A B X Y : Cal} {d n w h T : Nat}
theorem cntBound {a b : Nat} (u : a ≤ b) (A : Cal) :
    cnt A a ≤ cnt A b ∧ cnt A b + a ≤ cnt A a + b := by
  induction b with
  | zero => have : a=0 := by omega
            subst a; omega
  | succ b ih =>
    by_cases e : a ≤ b
    · specialize ih e; rw [cnt]; split <;> omega
    · have : a=b+1 := by omega
      subst a; omega

theorem flat {a b : Nat} (u : a ≤ b) (v : ∀ t, a < t → t ≤ b → ¬A t) : cnt A b = cnt A a := by
  induction b with
  | zero => have : a=0 := by omega
            subst a; rfl
  | succ b ih =>
    by_cases e : a ≤ b
    · rw [cnt,ite_eq_right (v _ (by omega) (by omega)),Nat.add_zero,ih e (fun t x y => v t x (by omega))]
    · rw [show a=b+1 by omega]

theorem subCount {k : Nat} (s : ∀ i, i ≤ k → A i → B i) : cnt A k ≤ cnt B k := by
  induction k with
  | zero => exact Nat.le_refl _
  | succ k ih =>
    specialize ih (fun i h => s i (by omega))
    rw [cnt,cnt]
    by_cases a : A (k+1)
    · rw [ite_eq_left a,ite_eq_left (s _ (by omega) a)]; omega
    · rw [ite_eq_right a]; omega

private theorem future (c : Challenge n w h d T A B X Y) (l : d ≤ T) (z : ∃ x, d<x ∧ X x) :
    ∃ i, d<i ∧ A i ∧ ∀ t, d<t → t<i → ¬A t := by
  have first : ∃ i, d<i ∧ A i := by
    apply Classical.byContradiction; intro wrong
    have f := flat l (A:=A) fun t a _ b => wrong ⟨t,a,b⟩
    obtain ⟨x,j,r⟩ := z
    have h1 := subCount (A:=A) (B:=X) (k:=d) fun t p => (c.l t (by omega)).mp
    have h2 := cntBound (a:=d) (b:=x-1) (by omega) X
    have h3 := cntBound (c.x.2.1 x r) X
    have h4 := c.a.2.2
    have h5 := c.x.2.2
    cases x with
    | zero => omega
    | succ x => rw [cnt,ite_eq_left r] at h3; simp only [Nat.add_sub_cancel] at h2; omega
  obtain ⟨i,j,p⟩ := first
  induction i using Nat.strongRecOn with
  | ind i ih =>
    by_cases v : ∃ t, d<t ∧ t<i ∧ A t
    · obtain ⟨t,u,v,k⟩ := v; exact ih t v u k
    · exact ⟨i,j,p,fun t a b q => v ⟨t,a,b,q⟩⟩

theorem Good.swap {i j : Nat} (g : Good w A B i j) : Good w B A j i :=
  ⟨g.2.1,g.1,g.2.2.2,g.2.2.1⟩

theorem Challenge.houses (c : Challenge n w h d T A B X Y) : Challenge n w h d T B A Y X := by
  obtain ⟨i,j,g⟩ := c.p
  obtain ⟨x,y,f⟩ := c.q
  refine ⟨c.b,c.a,c.y,c.x,c.r,c.l,⟨j,i,g.swap⟩,⟨y,x,f.swap⟩,?_⟩
  rintro u v ⟨a,b,g,r,s⟩ ⟨z,t,f,m,k⟩
  exact c.s v u ⟨b,a,g.swap,s,r⟩ ⟨t,z,f.swap,k,m⟩

theorem Challenge.worlds (c : Challenge n w h d T A B X Y) : Challenge n w h d T X Y A B :=
  ⟨c.x,c.y,c.a,c.b,c.l.rev,c.r.rev,c.q,c.p,fun u v e f => c.s u v f e⟩

def Now (w d : Nat) (A B : Cal) := ∀ i j, Good w A B i j → i ≤ d ∨ j ≤ d

theorem Challenge.immediate (c : Challenge n w h d T A B X Y) : Now w d A B ∨ Now w d X Y := by
  by_cases p : Now w d A B
  · exact Or.inl p
  right
  unfold Now at p
  simp only [not_forall,not_or] at p
  obtain ⟨i,j,g,a,b⟩ := p
  intro x y f
  by_cases q : x ≤ d ∨ y ≤ d
  · exact q
  exfalso
  exact c.s none none ⟨i,j,g,by simp [mark,a],by simp [mark,b]⟩
    ⟨x,y,f,by simp [mark,show ¬ x ≤ d by omega],by simp [mark,show ¬ y ≤ d by omega]⟩

private theorem ends (c : Challenge n w h d T A B X Y) (k : w=h+2)
    (p : Now w d A B) (i j : Nat) (g : Good w A B i j) :
    (i=d ∧ j=d+h+1) ∨ (j=d ∧ i=d+h+1) := by
  have either := p i j g
  have no : ¬ (i ≤ d+h ∧ j ≤ d+h) := by
    rintro ⟨a,b⟩
    exact c.s _ _ ⟨i,j,g,rfl,rfl⟩ ⟨i,j,⟨(c.l i a).mp g.1,(c.r j b).mp g.2.1,g.2.2⟩,rfl,rfl⟩
  have := g.2.2
  omega

private theorem oriented (c : Challenge n w h d T A B X Y) (k : w=h+2) (p : Now w d A B)
    (ad : A d) (bj : B (d+h+1)) : late n w ≤ T ∧ cnt (both A B) T = 2*n := by
  have sep : ∀ t, A t → B t → False := by
    intro t at' bt
    have := ends c k p t t ⟨at',bt,by omega⟩
    omega
  have wd := c.b.2.1 _ bj
  have dx : ∃ x, d<x ∧ X x := by
    obtain ⟨x,y,f⟩ := c.q
    refine ⟨x,?_,f.1⟩
    have k1 := f.2.2
    have out : ¬ (x≤d+h ∧ y≤d+h) := by
      rintro ⟨a,b⟩
      exact c.s _ _ ⟨x,y,⟨(c.l x a).mpr f.1,(c.r y b).mpr f.2.1,k1⟩,rfl,rfl⟩ ⟨x,y,f,rfl,rfl⟩
    by_cases z : d<x
    · exact z
    have xx : x=d := by omega
    subst x
    exact False.elim (c.s _ _ ⟨d,d+h+1,⟨ad,bj,by omega⟩,rfl,rfl⟩
      ⟨d,y,f,rfl,by rw [show y=d+h+1 by omega]⟩)
  obtain ⟨i,di,ai,m⟩ := future c (by omega) dx
  have ti := c.a.2.1 _ ai
  have dist : d+h+1+w ≤ i := by
    by_cases a : d+h+1+w ≤ i
    · exact a
    have := ends c k p i (d+h+1) ⟨ai,bj,by omega⟩
    omega
  have low := flat (A:=both A B) (a:=d) (b:=d+h) (by omega) (by
    rintro t q z (u|v)
    · exact m t q (by omega) u
    · have := ends c k p d t ⟨ad,v,by omega⟩
      omega)
  have high := flat (A:=both A B) (a:=i-w) (b:=i-1) (by omega) (by
    rintro t q z (u|v)
    · exact m t (by omega) (by omega) u
    · have := ends c k p i t ⟨ai,v,by omega⟩
      omega)
  have total := unionCount sep T
  rw [c.a.2.2,c.b.2.2] at total
  have fst := cntBound (a:=0) (b:=d) (by omega) (both A B)
  rw [cnt] at fst
  have mid := cntBound (a:=d+h) (b:=i-w) (by omega) (both A B)
  have lst := cntBound (a:=i-1) (b:=T) (by omega) (both A B)
  unfold late; omega

def occupied (A B X Y : Cal) (T : Nat) := cnt (both (both A B) (both X Y)) T
private theorem one (c : Challenge n w h d T A B X Y) (k : w=h+2) (p : Now w d A B) :
    late n w ≤ T ∧ cnt (both A B) T = 2*n := by
  obtain ⟨i,j,g⟩ := c.p
  rcases ends c k p i j g with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
  · exact oriented c k p g.1 g.2.1
  · have a := oriented c.houses k (fun x y f => (p y x f.swap).symm) g.2.1 g.1
    exact ⟨a.1,Nat.le_antisymm
      (a.2 ▸ subCount (A:=both A B) (B:=both B A) (k:=T) fun _ _ f => Or.symm f)
      (a.2 ▸ subCount (A:=both B A) (B:=both A B) (k:=T) fun _ _ f => Or.symm f)⟩

theorem minimum (c : Challenge n w h d T A B X Y) (k : w=h+2) :
    late n w ≤ T ∧ 2*n ≤ occupied A B X Y T := by
  rcases c.immediate with p|q
  · have t := one c k p
    exact ⟨t.1,t.2 ▸ subCount (A:=both A B) (B:=both (both A B) (both X Y)) (k:=T) fun _ _ => Or.inl⟩
  · have t := one c.worlds k q
    exact ⟨t.1,t.2 ▸ subCount (A:=both X Y) (B:=both (both A B) (both X Y)) (k:=T) fun _ _ => Or.inr⟩

theorem tight (a : 2 ≤ n) (b : 2 ≤ w) :
    ∃ d A B X Y, Challenge n w (w-2) d (late n w) A B X Y ∧ occupied A B X Y (late n w) = 2*n := by
  have c := fork a b (show (w-2)+1<w by omega)
  refine ⟨_,_,_,_,_,c,Nat.le_antisymm ?_ (minimum c (by omega)).2⟩
  have s : ∀ t, left n w t → early n w t → False := by
    unfold left early both spanC late; intro t; omega
  have u := unionCount s (late n w)
  rw [c.a.2.2,c.b.2.2] at u
  rw [show 2*n = n+n by omega,← u]
  apply subCount
  intro i _
  unfold both left early shifted both spanC late
  omega
#print axioms minimum
#print axioms tight
end
end Notice
