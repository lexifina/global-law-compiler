-- proof-id: pf-36f19b55e09a
import WllLemmas.FixedRows
namespace Awex
inductive GradeSite where | central | outside | grad | assistant deriving DecidableEq
open GradeSite
def cells := [central, outside, grad, assistant]
-- Art 1 §2 'Premier attaché (siège central) 12 ... (hors Bruxelles) 5 ...
-- Premier Gradué (siège central) 5 ... Premier assistant (siège central) 4'
def size : GradeSite → Nat
 | central => 12 | outside => 5 | grad => 5 | assistant => 4
-- 'dont 7 sans affectation ... dont 2 (Mons et Namur) sans affectation ...
-- dont 1 sans affectation ... dont 3 sans affectation'
def rows := [(central,7),(outside,2),(grad,1),(assistant,3)]
-- Art 4 'le premier jour du mois qui suit sa publication au Moniteur belge'
-- months indexed consecutively, publication MB 13.09.2022. Art 3: predecessor 'est abrogé'.
def month (y m : Nat) := 12*y+m
def starts (pub now day : Nat) : Prop := now = pub+1 ∧ day = 1
-- Art 1 §2 'A la date d'entrée en vigueur ... sur les 26 emplois ... 14 emplois
-- sont affectés et identifiés au paragraphe 1er ... Les 12 emplois sans affectation'
-- f counts unassigned slots. Each post belongs to one grade/site cell.
def header (f : GradeSite → Nat) : Prop :=
 (∀ g, f g ≤ size g) ∧ (cells.map size).sum = 26 ∧
 (cells.map fun g => size g - f g).sum = 14 ∧ (cells.map f).sum = 12
-- 'se répartissent comme suit': within-cell counts, not further positions.
def split (rs : List (GradeSite × Nat)) (f : GradeSite → Nat) :=
 ∀ r ∈ rs, f r.1 = r.2
def plan (pub now day : Nat) (f : GradeSite → Nat) :=
 starts pub now day → header f ∧ split rows f
-- §1 assigned: central support 1, international 1, geographic 4;
-- branches Charleroi, Liège, Nivelles; gradués 2+1+1; assistant 1.
def trial : GradeSite → Nat
 | central => 6 | outside => 2 | grad => 1 | assistant => 3
theorem base : starts (month 2022 9) (month 2022 10) 1 ∧ header trial := by
 refine ⟨⟨rfl,rfl⟩,?_,rfl,rfl,rfl⟩; intro g; cases g <;> decide
theorem rowTest : split [(central,6),(outside,2),(grad,1),(assistant,3)] trial ∧
    ¬ split rows trial := by
 constructor
 · intro r hr; simp at hr; rcases hr with h|h|h|h <;> subst r <;> rfl
 · intro h; have bad := h (central,7) (by simp [rows]); contradiction
theorem earlier : plan (month 2022 9) (month 2022 9) 13 trial := by
 intro h; have := h.2; contradiction
-- Even relaxed ceiling with arbitrary additional nonnegative reserve.
theorem excess (f : GradeSite → Nat) (extra : Nat) (a : split rows f)
    (b : (cells.map f).sum + extra ≤ 12) : False := by
 have h := (WllLemmas.FixedRows.bound rows f a extra 12).mp b
 change 13 + extra ≤ 12 at h
 omega
theorem conflict {pub now day : Nat} (whenActive : starts pub now day)
    (f : GradeSite → Nat) (legal : plan pub now day f) : False := by
 obtain ⟨hdr,detail⟩ := legal whenActive
 exact excess f 0 detail (Nat.le_of_eq hdr.2.2.2)
theorem published : ¬ ∃ f, plan (month 2022 9) (month 2022 10) 1 f := by
 rintro ⟨f,h⟩; exact conflict base.1 f h
#print axioms base
#print axioms rowTest
#print axioms earlier
#print axioms excess
#print axioms conflict
#print axioms published
/-- Exact: the four printed rows fit a total iff it is 13. The printed 12 is the planted fault. -/
theorem total_iff (t : Nat) : (∃ f, split rows f ∧ (rows.map fun r => f r.1).sum = t) ↔ t = 13 :=
  WllLemmas.FixedRows.total_iff rows (by decide) t
#print axioms total_iff
end Awex
