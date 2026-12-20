import Vote

/- Replacing joint strict ballot movements by two six-bin marginals.
`top` names the position of the promoted option. Each chain fixes the
relative order between the other two options. -/
namespace Runoff
structure Counts where
  top : Nat
  mid : Nat
  bot : Nat

structure Moves where
  top : Nat
  mt : Nat
  mid : Nat
  bt : Nat
  bm : Nat
  bot : Nat

def before (m : Moves) : Counts := ⟨m.top,m.mt + m.mid,m.bt + m.bm + m.bot⟩
def after (m : Moves) : Counts := ⟨m.top + m.mt + m.bt,m.mid + m.bm,m.bot⟩

def viable (p q : Counts) :=
  p.top ≤ q.top ∧ q.bot ≤ p.bot ∧ p.top + (p.mid+p.bot) = q.top + (q.mid+q.bot)

def fill (p q : Counts) : Moves :=
  let k := min (q.top - p.top) p.mid
  ⟨p.top,k,p.mid-k,q.top-p.top-k,q.mid-(p.mid-k),q.bot⟩

theorem check (m : Moves) : viable (before m) (after m) := by
  unfold viable
  simp only [before, after]
  omega

theorem lift_pair (p q : Counts) (h : viable p q) :
    before (fill p q) = p ∧ after (fill p q) = q := by
  cases p; cases q
  simp only [viable,before,after,fill,Counts.mk.injEq] at *
  simp only [true_and, and_true]; omega

def bc (p : Profile) : Counts := ⟨p.abc,p.bac,p.bca⟩
def cb (p : Profile) : Counts := ⟨p.acb,p.cab,p.cba⟩
def pair (m n : Moves) : Plans :=
  ⟨m.top,n.top,m.mt,m.mid,m.bt,m.bm,m.bot,n.mt,n.mid,n.bt,n.bm,n.bot⟩

theorem equivalent (p q : Profile) :
    (∃ x : Plans, x.prior = p ∧ x.later = q) ↔
      viable (bc p) (bc q) ∧ viable (cb p) (cb q) := by
  constructor
  · rintro ⟨⟨a,b,c,d,e,f,g,h,i,j,k,l⟩,rfl,rfl⟩
    exact ⟨check ⟨a,c,d,e,f,g⟩, check ⟨b,h,i,j,k,l⟩⟩
  · rintro ⟨h,k⟩
    refine ⟨pair (fill (bc p) (bc q)) (fill (cb p) (cb q)), ?_⟩
    have s := lift_pair _ _ h
    have t := lift_pair _ _ k
    -- Decompose the two movement records, retaining the chain endpoints.
    generalize fill (bc p) (bc q) = x at *
    generalize fill (cb p) (cb q) = y at *
    cases x; cases y; cases p; cases q
    simp only [bc, cb, before, after, Counts.mk.injEq, pair,
      Plans.prior, Plans.later, Profile.mk.injEq] at s t ⊢
    omega

#print axioms equivalent
end Runoff
