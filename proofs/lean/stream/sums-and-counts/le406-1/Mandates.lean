-- proof-id: pf-9fc1328ec8d4
import WllLemmas.FloorQuota
-- Romania, ordinary commune election. All candidacies admitted and voters valid.
-- OUG 57/2019 art.112(1): «Numărul membrilor fiecărui consiliu local se stabilește
-- prin ordin al prefectului»; «1. până la 1.500, inclusiv 9». Only row one.
def capacity (population : Nat) : Option Nat := if population ≤ 1500 then some 9 else none
-- Law 115/2015 art.7(1) «precum și candidaturi independente»; art.50(3)
-- «Nu se admit liste de candidați independenți pentru funcția de consilier.»
-- Each entry is a separate person, not a joint candidacy. One ordinary party list.
-- Art.99 «sunt valabile, indiferent de numărul alegătorilor care au participat la vot.»
def persons : List Nat := List.replicate 10 3
def party : Nat := 4
def total := persons.sum + party
-- Arts.49(2),50(1): «minimum 1%», «nu mai puțin de 100 în cazul comunelor».
-- Assume 1100 eligible electors, 11 disjoint sets of 100 valid signatories.
def supported : Prop := 11 * 100 ≤ (1100 : Nat) ∧ 1100 ≤ 100 * (100 : Nat)
-- Art.100(1),(2) «5% din numărul total al voturilor valabil exprimate»;
-- «numărul întreg, fără zecimale, nerotunjit». No alliances.
def threshold := total * 5 / 100
-- Art.100(4)(a) «pentru toate listele de candidați și pentru candidații independenți
-- care au întrunit pragul electoral» (all entrants pass even untruncated).
def base := party + (persons.filter (fun n => n ≥ threshold)).sum
-- «numărul întreg, fără zecimale, nerotunjit, rezultat din împărțirea ...
-- la numărul total de consilieri din circumscripția electorală respectivă».
-- Represent the quota as a fraction. Positive denominators in this instance.
def coefficient (v seats : Nat) : Nat × Nat := (v / seats, 1)
-- «este declarat ales candidatul independent care a obținut un număr de voturi
-- cel puțin egal cu coeficientul electoral»; art.100(3) same test.
def qualifies (q : Nat × Nat) (n : Nat) : Bool := decide (n * q.2 ≥ q.1)
def winners (s : Nat) := persons.filter (qualifies (coefficient base s))
-- Art.100(29),(32) fallbacks inapplicable: party and individuals meet coefficient.
-- Already too many independent winners, even ignoring any list entitlement.
theorem excess : supported ∧ total = 34 ∧ base = total ∧
    persons.all (fun n => decide (100 * n ≥ 5 * total)) = true ∧
    100 * party ≥ 5 * total ∧ capacity 1400 = some 9 ∧
    qualifies (coefficient base 9) party = true ∧
    (winners 9).length = 10 ∧ (winners 9).length > 9 := by
  unfold supported
  decide
#print axioms excess

/-- Exact, every number s ≥ 1 of seats: s + 1 independents with v votes each next to a list with w votes all reach the
whole-number coefficient iff v + w < s. Here 3 + 4 < 9. The planted fault is w = 6: the coefficient is then 4. -/
theorem excess_iff (s v w : Nat) (hs : 0 < s) :
    (∀ x ∈ List.replicate (s + 1) v, qualifies (coefficient ((s + 1) * v + w) s) x = true) ↔ v + w < s := by
  have key := WllLemmas.FloorQuota.one_too_many_iff s v w hs
  constructor
  · intro h
    have := h v (List.mem_replicate.2 ⟨by omega, rfl⟩)
    simp only [qualifies, coefficient, Nat.mul_one, ge_iff_le, decide_eq_true_eq] at this
    exact key.1 this
  · intro h x hx
    rw [List.eq_of_mem_replicate hx]
    simp only [qualifies, coefficient, Nat.mul_one, ge_iff_le, decide_eq_true_eq]
    exact key.2 h
theorem oneVoteMore : qualifies (coefficient (10 * 3 + 6) 9) 3 = false := by decide
#print axioms excess_iff
#print axioms oneVoteMore
