import Std

/- Abstract strict decision procedure. Uniform first-preference plans for a fixed
attendance. Each ballot uses the highest available option in the given ranking. -/
namespace Runoff
structure Profile where
  abc : Nat
  acb : Nat
  bac : Nat
  bca : Nat
  cab : Nat
  cba : Nat
  deriving Repr

namespace Profile
def a (p : Profile) := p.abc + p.acb
def b (p : Profile) := p.bac + p.bca
def c (p : Profile) := p.cab + p.cba
def n (p : Profile) := p.a + p.b + p.c
def againstB (p : Profile) := p.a + p.cab
def againstC (p : Profile) := p.a + p.bac

def strict (p : Profile) := p.a ≠ p.b ∧ p.b ≠ p.c ∧ p.c ≠ p.a
def second (p : Profile) := 2*p.a ≤ p.n ∧ 2*p.b ≤ p.n ∧ 2*p.c ≤ p.n
def versusB (p : Profile) := p.c < p.a ∧ p.c < p.b
def versusC (p : Profile) := p.b < p.a ∧ p.b < p.c

def wins (p : Profile) :=
  (p.versusB ∧ 2*p.againstB > p.n) ∨ (p.versusC ∧ 2*p.againstC > p.n)
def loses (p : Profile) :=
  (p.versusB ∧ 2*p.againstB < p.n) ∨ (p.versusC ∧ 2*p.againstC < p.n)
end Profile

/- Exactly the changes allowed: suffix pairs not containing A retain order.
`bca` may stay or become `bac` or `abc`, for example. -/
structure Plans where
  abc : Nat
  acb : Nat
  bac_abc : Nat
  bac : Nat
  bca_abc : Nat
  bca_bac : Nat
  bca : Nat
  cab_acb : Nat
  cab : Nat
  cba_acb : Nat
  cba_cab : Nat
  cba : Nat

namespace Plans
def prior (x : Plans) : Profile :=
  ⟨x.abc, x.acb, x.bac_abc + x.bac, x.bca_abc + x.bca_bac + x.bca,
    x.cab_acb + x.cab, x.cba_acb + x.cba_cab + x.cba⟩
def later (x : Plans) : Profile :=
  ⟨x.abc + x.bac_abc + x.bca_abc, x.acb + x.cab_acb + x.cba_acb,
    x.bac + x.bca_bac, x.bca, x.cab + x.cba_cab, x.cba⟩

def switches (x : Plans) :=
  x.prior.strict ∧ x.later.strict ∧ x.prior.second ∧ x.later.second ∧
  x.prior.a < x.later.a ∧ x.prior.wins ∧ x.later.loses
end Plans

/- Compressed contract: enough even without the trigger, new first-place gain,
or a strict order between finalists after promotion. -/
structure Improves (p q : Profile) : Prop where
  total : p.n = q.n
  mainB : q.b ≤ p.b
  mainC : q.c ≤ p.c
  runB : p.againstB ≤ q.againstB
  runC : p.againstC ≤ q.againstC

theorem sound (x : Plans) : Improves x.prior x.later := by
  constructor <;>
    simp only [Plans.prior, Plans.later, Profile.againstB, Profile.againstC,
      Profile.n, Profile.a, Profile.b, Profile.c] <;> omega

private theorem switchBound (a b c d e f : Nat)
    (total : a+b+c = d+e+f) (small : f < e) (weak : e ≤ b)
    (first : b < a) (other : b < c) (strict : c ≠ a)
    (loss : 2*d < d+e+f) : 21 ≤ a+b+c := by
  have h : 3*b + 3 ≤ a+b+c := by omega
  have g : a+b+c+3 ≤ 4*b := by omega
  omega

theorem minimum_size (p q : Profile) (h : Improves p q) (s : p.strict)
    (w : p.wins) (l : q.loses) : 21 ≤ p.n := by
  rcases h with ⟨ht, hb, hc, hB, hC⟩
  rcases s with ⟨ab, _, ca⟩
  rcases w with ⟨⟨_,_⟩,win⟩ | ⟨⟨_,_⟩,win⟩ <;>
    rcases l with ⟨⟨_,_⟩,loss⟩ | ⟨⟨_,_⟩,loss⟩
  · omega
  · simp only [Profile.n, Profile.againstC] at loss ht ⊢
    have t := switchBound p.a p.c p.b q.a q.c q.b (by omega) (by omega)
      hc (by omega) (by omega) (by omega) (by omega)
    omega
  · simp only [Profile.n, Profile.againstB] at loss ht ⊢
    exact switchBound p.a p.b p.c q.a q.b q.c ht (by omega)
      hb (by omega) (by omega) ca (by omega)
  · omega

def possible (size : Nat) := ∃ x : Plans, x.prior.n = size ∧ x.switches

def example21 : Plans := ⟨7,0,0,4,0,0,2,3,0,0,0,5⟩

theorem minimum : possible 21 ∧ ∀ k, possible k → 21 ≤ k := by
  constructor
  · refine ⟨example21, rfl, ?_⟩
    unfold Plans.switches Profile.strict Profile.second Profile.wins Profile.loses
      Profile.versusB Profile.versusC
    decide
  · rintro _ ⟨x,rfl,h⟩
    rcases h with ⟨s, _, _, _, _, w, l⟩
    exact minimum_size _ _ (sound x) s w l

#print axioms minimum
end Runoff
