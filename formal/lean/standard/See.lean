import Std
/- Decision history at the close of day d; no commitment yet is none. -/
namespace Notice
abbrev Cal := Nat → Prop
def Seen (d h : Nat) (A X : Cal) : Prop := ∀ t, t ≤ d + h → (A t ↔ X t)
def Good (w : Nat) (A B : Cal) (i j : Nat) : Prop :=
  A i ∧ B j ∧ i < j+w ∧ j < i+w
def Can (w : Nat) (A B : Cal) : Prop := ∃ i j, Good w A B i j

def mark (d i : Nat) := if i ≤ d then some i else none

def Trace (w d : Nat) (A B : Cal) (u v : Option Nat) : Prop :=
  ∃ i j, Good w A B i j ∧ mark d i = u ∧ mark d j = v

def Split (w d : Nat) (A B X Y : Cal) : Prop :=
  ∀ u v, Trace w d A B u v → Trace w d X Y u v → False

theorem post (w i j : Nat) : (∃ t, i < t ∧ j < t ∧ t ≤ i+w ∧ t ≤ j+w) ↔
    (i<j+w ∧ j<i+w) := by
  constructor
  · rintro ⟨t,h⟩; omega
  · intro h; exact ⟨max i j + 1, by omega⟩

abbrev Pick := Option (Nat × Nat)
def logAt (d : Nat) : Pick → Option Nat × Option Nat
  | none => (none,none)
  | some (i,j) => (mark d i, mark d j)
def Online (w h : Nat) (F : Cal → Cal → Pick) : Prop :=
  (∀ A B, Can w A B → ∃ i j, F A B = some (i,j) ∧ Good w A B i j) ∧
  ∀ A B X Y d, Seen d h A X → Seen d h B Y → logAt d (F A B) = logAt d (F X Y)

theorem block {w h d : Nat} {A B X Y : Cal}
    (l : Seen d h A X) (r : Seen d h B Y)
    (p : Can w A B) (q : Can w X Y) (s : Split w d A B X Y) : ¬∃ F, Online w h F := by
  rintro ⟨F,ok,locality⟩
  obtain ⟨a,b,e,u⟩ := ok A B p
  obtain ⟨x,y,f,v⟩ := ok X Y q
  have t := locality A B X Y d l r
  rw [e,f] at t
  exact s _ _ ⟨a,b,u,rfl,rfl⟩ ⟨x,y,v,congrArg Prod.fst t.symm,congrArg Prod.snd t.symm⟩
private theorem least {p : Nat → Prop} (h : ∃ n, p n) : ∃ n, p n ∧ ∀ k, p k → n ≤ k := by
  obtain ⟨n,t⟩ := h
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases b : ∃ k, k<n ∧ p k
    · obtain ⟨k,e,u⟩ := b; exact ih k e u
    · exact ⟨n,t,fun k u => Nat.le_of_not_lt fun v => b ⟨k,v,u⟩⟩

def First (w : Nat) (A B : Cal) (i j : Nat) : Prop :=
  Good w A B i j ∧ ∀ x y, Good w A B x y →
  min i j ≤ min x y ∧ (min i j = min x y → i ≤ x ∧ (i = x → j ≤ y))

private theorem existsFirst {w : Nat} {A B : Cal} (p : Can w A B) : ∃ i j, First w A B i j := by
  obtain ⟨a,b,g⟩ := p
  obtain ⟨m,⟨r,s,e,t⟩,u⟩ := least (p:=fun l => ∃ i j, Good w A B i j ∧ min i j = l)
    ⟨_,a,b,g,rfl⟩
  subst m
  obtain ⟨i,⟨v,f,z⟩,y⟩ := least (p:=fun l => ∃ j, Good w A B l j ∧ min l j = min r s)
    ⟨_,s,e,rfl⟩
  obtain ⟨j,⟨k,l⟩,h⟩ := least (p:=fun n => Good w A B i n ∧ min i n = min r s) ⟨v,f,z⟩
  refine ⟨i,j,k,fun x b t => ?_⟩
  rw [l]
  exact ⟨u _ ⟨x,b,t,rfl⟩,fun m => ⟨y x ⟨b,t,m.symm⟩,fun eq => h b (eq.symm ▸ And.intro t m.symm : Good w A B i b ∧ min i b = min r s)⟩⟩

def Ready (w : Nat) (A B : Cal) : Pick → Prop
  | none => ¬Can w A B
  | some (i,j) => First w A B i j

private theorem ready (w : Nat) (A B : Cal) : ∃ p, Ready w A B p := by
  by_cases h : Can w A B
  · obtain ⟨i,j,t⟩ := existsFirst h; exact ⟨some (i,j),t⟩
  · exact ⟨none,h⟩

theorem Seen.rev {h d A X} (e : Seen d h A X) : Seen d h X A := fun t l => (e t l).symm

private theorem transfer {w h d A B X Y i j} (t : w≤h+1) (l : Seen d h A X) (r : Seen d h B Y)
    (e : Good w A B i j) (k : min i j ≤ d) : Good w X Y i j := by
  obtain ⟨a,b,u,v⟩ := e
  exact ⟨(l i (by omega)).mp a,(r j (by omega)).mp b,u,v⟩

private theorem visible {w h d A B X Y i j p} (t : w≤h+1) (l : Seen d h A X) (r : Seen d h B Y)
    (f : First w A B i j) (e : Ready w X Y p) (k : min i j ≤ d) : p = some (i,j) := by
  have g := transfer t l r f.1 k
  match p with
  | none => exact False.elim (e ⟨i,j,g⟩)
  | some (x,y) =>
    change First w X Y x y at e
    obtain ⟨a,b⟩ := e.2 i j g
    obtain ⟨c,z⟩ := f.2 x y (transfer t l.rev r.rev e.1 (by omega))
    obtain ⟨i1,j1⟩ := b (by omega)
    obtain ⟨i2,j2⟩ := z (by omega)
    have : x=i := by omega
    have : y=j := by omega
    subst x y; rfl
theorem side {w h d A B X Y p q} (t : w≤h+1) (l : Seen d h A X) (r : Seen d h B Y)
    (f : Ready w A B p) (e : Ready w X Y q) (ne : p ≠ q) : logAt d p = (none,none) := by
  match p with
  | none => rfl
  | some (i,j) =>
    have m : ¬ min i j ≤ d := fun k => ne (visible (i:=i) (j:=j) t l r f e k).symm
    simp [logAt,mark,show ¬i ≤ d by omega,show ¬j ≤ d by omega]

theorem forecast {w h : Nat} (t : w≤h+1) : ∃ F, Online w h F := by
  let F := fun A B => Classical.choose (ready w A B)
  have ck : ∀ A B, Ready w A B (F A B) := fun A B => Classical.choose_spec (ready w A B)
  refine ⟨F,?_,?_⟩
  · intro A B c
    have k := ck A B
    cases e : F A B with
    | none => rw [e] at k; exact False.elim (k c)
    | some v =>
      obtain ⟨i,j⟩ := v
      rw [e] at k; change First w A B i j at k; exact ⟨i,j,rfl,k.1⟩
  · intro A B X Y d l r
    by_cases e : F A B = F X Y
    · rw [e]
    exact (side t l r (ck A B) (ck X Y) e).trans (side t l.rev r.rev (ck X Y) (ck A B) (Ne.symm e)).symm
#print axioms forecast
#print axioms block
end Notice
