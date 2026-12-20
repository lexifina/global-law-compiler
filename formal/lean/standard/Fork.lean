import See
namespace Notice
open Classical
noncomputable section
/-- Number of distinct sitting days in [1,t]; zero is excluded. -/
def cnt (A : Cal) : Nat → Nat
 | 0 => 0
 | t+1 => cnt A t + if A (t+1) then 1 else 0

def Legal (n T : Nat) (A : Cal) : Prop := ¬ A 0 ∧ (∀ t, A t → t ≤ T) ∧ cnt A T = n
def Size (n : Nat) (A : Cal) : Prop := ∃ T, Legal n T A
def both (A B : Cal) : Cal := fun t => A t ∨ B t

def Restricted (n w h : Nat) (F : Cal → Cal → Pick) : Prop :=
  (∀ A B, Size n A → Size n B → Can w A B → ∃ i j, F A B = some (i,j) ∧ Good w A B i j) ∧
  ∀ A B X Y d, Size n A → Size n B → Size n X → Size n Y → Seen d h A X → Seen d h B Y →
    logAt d (F A B) = logAt d (F X Y)

structure Challenge (n w h d T : Nat) (A B X Y : Cal) : Prop where
  a : Legal n T A
  b : Legal n T B
  x : Legal n T X
  y : Legal n T Y
  l : Seen d h A X
  r : Seen d h B Y
  p : Can w A B
  q : Can w X Y
  s : Split w d A B X Y

theorem Challenge.rulesOut {n w h d T A B X Y} (c : Challenge n w h d T A B X Y) :
    ¬ ∃ F, Restricted n w h F := by
  rintro ⟨F,ok,loc⟩
  obtain ⟨a,b,e,u⟩ := ok A B ⟨T,c.a⟩ ⟨T,c.b⟩ c.p
  obtain ⟨x,y,f,v⟩ := ok X Y ⟨T,c.x⟩ ⟨T,c.y⟩ c.q
  have t := loc A B X Y d ⟨T,c.a⟩ ⟨T,c.b⟩ ⟨T,c.x⟩ ⟨T,c.y⟩ c.l c.r
  rw [e,f] at t
  exact c.s _ _ ⟨a,b,u,rfl,rfl⟩ ⟨x,y,v,congrArg Prod.fst t.symm,congrArg Prod.snd t.symm⟩

theorem unionCount {A B : Cal} (p : ∀ t, A t → B t → False) (k : Nat) :
    cnt (both A B) k = cnt A k + cnt B k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [cnt,cnt,cnt,ih]
    by_cases a : A (k+1)
    · have b : ¬ B (k+1) := p _ a
      simp [both,a,b]; omega
    · simp [both,a,Nat.add_assoc]

def spanC (l r : Nat) : Cal := fun t => l ≤ t ∧ t ≤ r

theorem spanCount {l r : Nat} (a : 1 ≤ l) (k : Nat) : cnt (spanC l r) k = min k r + 1 - l := by
  induction k with
  | zero => rw [cnt]; omega
  | succ k ih => rw [cnt,ih]; unfold spanC; split <;> omega

def late (n w : Nat) := 2*n+2*w-3
def left (n w : Nat) := both (spanC 1 (n-1)) (spanC (late n w) (late n w))
def early (n w : Nat) := spanC (n+w-2) (2*n+w-3)
def shifted (n w : Nat) := both (spanC (n+w-1) (2*n+w-3)) (spanC (late n w) (late n w))

theorem fork {n w h : Nat} (a : 2 ≤ n) (b : 2 ≤ w) (k : h + 1 < w) :
    Challenge n w h (n-1) (late n w) (left n w) (early n w) (left n w) (shifted n w) := by
  have u : Legal n (late n w) (left n w) := by
    refine ⟨?_,?_,?_⟩
    · unfold left both spanC late; omega
    · unfold left both spanC late; intro t; omega
    · unfold left late
      rw [unionCount (by unfold spanC; intro t; omega),spanCount (by omega),spanCount (by omega)]; omega
  refine ⟨u,⟨?_,?_,?_⟩,u,⟨?_,?_,?_⟩,fun _ _ => Iff.rfl,?_,?_,?_,?_⟩
  · unfold early spanC; omega
  · unfold early late spanC; intro t; omega
  · unfold early late; rw [spanCount (by omega)]; omega
  · unfold shifted both spanC late; omega
  · unfold shifted both spanC late; intro t; omega
  · unfold shifted late
    rw [unionCount (by unfold spanC; intro t; omega),spanCount (by omega),spanCount (by omega)]; omega
  · intro t z; unfold early shifted both spanC late; omega
  · exact ⟨n-1,n+w-2,by unfold Good left early both spanC late; omega⟩
  · exact ⟨late n w,late n w,by unfold Good left shifted both spanC late; omega⟩
  · rintro _ _ ⟨i,j,g,rfl,rfl⟩ ⟨x,y,f,e,_⟩
    unfold Good left early both spanC late at g
    unfold Good left shifted both spanC late at f
    have ii : i ≤ n-1 := by omega
    have xx : ¬x ≤ n-1 := by omega
    simp [mark,ii,xx] at e

theorem need {n w h : Nat} (a : 2 ≤ n) (b : 2 ≤ w) :
    (∃ F, Restricted n w h F) ↔ w ≤ h+1 := by
  constructor
  · intro p
    exact Nat.le_of_not_lt fun k => (fork a b k).rulesOut p
  · intro t
    obtain ⟨F,f,l⟩ := forecast t
    exact ⟨F,fun A B _ _ => f A B,fun A B X Y d _ _ _ _ => l A B X Y d⟩
#print axioms fork
#print axioms need
end
end Notice
