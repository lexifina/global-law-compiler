-- proof-id: pf-f85a78e81138
import Std
namespace VillaMaria
-- Ord. 2278, 24 July 1986, art. 2 (p:02a2tpefe), as enacted.
-- One entry per representation mandate, not a meeting attendance roll.
-- A person may hold multiple mandates: this cannot increase the number
-- of people beyond the number of mandates. Order below is for counting only.
inductive Role where
  | majority | minority | executive | commerce | agronomy | chemical | other
  deriving DecidableEq
open Role

-- “Esta Comisión estará integrada por 9 miembros”
def fullSize (people : Nat) := people = 9
-- “3 Concejales ... (2 por la mayoría y uno por la minoría )”
def council (xs : List Role) := xs.count majority = 2 ∧ xs.count minority = 1
-- “dos representantes del Departamento Ejecutivo”
def city (xs : List Role) := xs.count executive = 2
-- “un representante del Centro Comercial e Industrial”
def chamber (xs : List Role) := xs.count commerce = 1
def engineers (xs : List Role) := xs.count agronomy = 1
-- “y un Ingeniero Químico en representación de la Universidad
-- Tecnológica Nacional Delegación “ Villa María”.”
def university (xs : List Role) := xs.count chemical = 1
-- Exhaustive reading of “estará integrada por 9 miembros : 3 Concejales ...
def closedList (xs : List Role) := xs.count other = 0
def listed (xs : List Role) := council xs ∧ city xs ∧ chamber xs ∧ engineers xs ∧ university xs

theorem partition (xs : List Role) : xs.length = xs.count majority + xs.count minority +
    xs.count executive + xs.count commerce + xs.count agronomy + xs.count chemical + xs.count other := by
  induction xs with
  | nil => rfl
  | cons r xs ih => cases r <;> simp <;> omega

-- Even relaxing distinctness, each member must have at least one mandate.
/-- No seat beyond a printed quota is enough; the quotas need not be filled. -/
theorem incompatible_upto (xs : List Role) (people : Nat) (represented : people ≤ xs.length)
    (h1 : xs.count majority ≤ 2) (h2 : xs.count minority ≤ 1) (h3 : xs.count executive ≤ 2) (h4 : xs.count commerce ≤ 1)
    (h5 : xs.count agronomy ≤ 1) (h6 : xs.count chemical ≤ 1) (e : closedList xs) : ¬ fullSize people := by
  have := partition xs
  unfold closedList at e
  unfold fullSize
  omega

theorem incompatible (xs : List Role) (people : Nat) (represented : people ≤ xs.length)
    (h : listed xs) (e : closedList xs) : ¬ fullSize people :=
  incompatible_upto xs people represented (Nat.le_of_eq h.1.1) (Nat.le_of_eq h.1.2) (Nat.le_of_eq h.2.1)
    (Nat.le_of_eq h.2.2.1) (Nat.le_of_eq h.2.2.2.1) (Nat.le_of_eq h.2.2.2.2) e

def roster := [majority, majority, minority, executive, executive, commerce, agronomy, chemical]
theorem fullExample : listed roster ∧ closedList roster ∧ ¬ fullSize roster.length := by
  unfold listed council city chamber engineers university fullSize
  try unfold closedList
  decide
-- Counter-reading: an unlisted category permits nine, keeping every printed quota.
theorem openControl : listed (other :: roster) ∧ fullSize (other :: roster).length := by
  unfold listed council city chamber engineers university fullSize
  try unfold closedList
  decide
#print axioms partition
#print axioms incompatible
#print axioms fullExample
#print axioms openControl
/-- Exact: the listed mandates and no others can be held by some number of people iff that number is at most eight.
The planted fault is a commission of eight instead of nine: with it the list fits. -/
theorem people_iff (people : Nat) :
    (∃ xs : List Role, listed xs ∧ closedList xs ∧ people ≤ xs.length) ↔ people ≤ 8 := by
  constructor
  · rintro ⟨xs, h, e, hp⟩
    have := partition xs
    unfold listed council city chamber engineers university at h
    unfold closedList at e
    omega
  · exact fun h => ⟨roster, fullExample.1, fullExample.2.1, h⟩
end VillaMaria
#print axioms VillaMaria.people_iff
