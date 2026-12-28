-- proof-id: pf-e5be01b208ea
import WllLemmas.FloorQuota
-- Law 208/2015 ordinary Camera Deputaților, separate candidacies:
-- 52(5) “Nu se admit nici liste de candidați independenți.”
-- Family: n+1 independent persons, two votes apiece. No alliances.
-- 5(5) “iar cel de deputat, mai mic de 4”; (6) “prevăzute în anexa nr. 1”
-- n is the prescribed capacity, not a newly computed apportionment.
-- 94(2)(a) “5% din totalul voturilor valabil exprimate la nivel național
-- sau 20% ... în cel puțin 4 circumscripții electorale”
-- 94(3) “numărul întreg, fără zecimale, nerotunjit”
def qualifies (national total strongDistricts : Nat) : Bool :=
  decide (total * 5 / 100 ≤ national ∨ 4 ≤ strongDistricts)
-- 94(6)(a) “pentru toate listele ... ce întrunesc condiția prevăzută la
-- alin. (2) și pentru candidații independenți”
def base (n qualifyingListVotes : Nat) := (n+1)*2 + qualifyingListVotes
-- “numărul întreg, fără zecimale, nerotunjit, rezultat din această împărțire”
def ratio (v n : Nat) := (v / n, 1)
-- 94(5), (6)(d) “se atribuie fiecăruia câte un mandat, dacă a obținut un
-- număr de voturi valabil exprimate cel puțin egal cu coeficientul electoral”
-- Count independent mandates only; all have the same two votes.
def required (n listVotes : Nat) :=
  let q := ratio (base n listVotes) n
  if q.1 ≤ 2 * q.2 then (n+1)*1 else 0

theorem everyCapacity (n : Nat) (h : 4 ≤ n) : required n 1 > n := by
  have b : base n 1 = 3 + n * 2 := by unfold base; omega
  have pos : 0 < n := by omega
  have small : 3 < n := h
  unfold required ratio
  rw [b, Nat.add_mul_div_left 3 2 pos, Nat.div_eq_of_lt small]
  simp

-- 54(2),(3) “minimum 0,5%” “1.000 de alegători” / “500 de alegători”
-- (7) “Un alegător poate susține mai multe liste ... sau candidați independenți.”
-- Even disjoint signers suffice. A has 9,900,000 votes elsewhere; B
-- stands here only. Neither 20% fallback nor low turnout is needed.
def nationalTotal := 9900000 + 1 + 100000 + 5*2
def included := (if qualifies 9900001 nationalTotal 42 then 1 else 0) +
                (if qualifies 100000 nationalTotal 1 then 100000 else 0)
theorem witness :
    200000 * 5 / 1000 ≤ 1000 ∧ 500 ≤ 1000 ∧ (5+2)*1000 ≤ 200000 ∧
    100000 + 1 + 5*2 ≤ 200000 ∧ included = 1 ∧ base 4 included = 11 ∧
    required 4 included > 4 ∧ required 4 2 ≤ 4 := by decide
#print axioms everyCapacity
#print axioms witness

/-- Exact, every capacity n ≥ 1 and every number L of qualifying list votes: more independents must be seated than
there are seats iff L + 2 < n. The planted fault is one list vote more at n = 4 (`witness`, last part). -/
theorem required_iff (n L : Nat) (hn : 0 < n) : n < required n L ↔ L + 2 < n := by
  have key := WllLemmas.FloorQuota.one_too_many_iff n 2 L hn
  unfold required ratio base
  simp only [Nat.mul_one]
  split
  · rename_i h; have := key.1 h; omega
  · rename_i h; have := mt key.2 h; omega
#print axioms required_iff
