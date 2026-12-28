-- proof-id: pf-cb8265df0d21
namespace SK
-- Art 73(1) “má 150 poslancov”; art 74(3) “jeden volebný obvod”.
def seats := 150
-- §50(5) “najviac 150 kandidátov”; §50(9) “nie je možné dopĺňať kandidátnu listinu”.
-- Two registered noncoalition parties; disjoint lists, 70 candidates each. §50(4)(c)2
-- “najmenej dvojnásobku počtu kandidátov” signed member evidence per party.
def nominees := 70
-- §66 “menej ako päť percent”; §67 “aspoň dve politické strany”. Equal votes, no preferences.
def votes := 755000
-- §68(1) “vydelí číslom 151 ... zaokrúhlené na celé číslo”; exact here.
def quota := (votes+votes)/151
-- §68(2) “koľkokrát je republikové volebné číslo obsiahnuté”; (3) “o jeden mandát viac”.
def initial := votes/quota
theorem witness : nominees ≤ 150 ∧ 2*nominees ≤ 140 ∧ 100*votes > 5*(votes+votes) ∧
    quota*151 = votes+votes ∧ quota = 10000 ∧ initial = 75 ∧ initial+initial = seats ∧
    nominees < initial := by decide
-- §68(4) “ak ... kandidovala menej kandidátov ... štátna komisia pridelí tieto mandáty postupne”.
-- Grant EVERY split, even disregarding remainder order and ties.
-- §68(5) “kandidáti dostanú mandáty pridelené strane v poradí, v akom sú uvedení na hlasovacom lístku”.
-- Counts of distinct elected candidates, not mere paper awards to parties.
def capacity (a b : Nat) := a ≤ nominees ∧ b ≤ nominees
def filled (a b : Nat) := a+b = seats ∧ capacity a b
theorem blocked (a b : Nat) : ¬ filled a b := by
  unfold filled capacity seats nominees
  omega
#print axioms witness
#print axioms blocked
/-- Exact: two parties with a and b nominees can fill k seats between them iff a + b ≥ k; here 70 + 70 < 150. -/
theorem fill_iff (a b k : Nat) : (∃ x y, x + y = k ∧ x ≤ a ∧ y ≤ b) ↔ k ≤ a + b := by
  constructor
  · rintro ⟨x, y, h⟩; omega
  · intro h; exact ⟨min a k, k - min a k, by omega⟩
/-- Control: with 75 nominees each the seats are filled. -/
theorem control : ∃ x y, x + y = seats ∧ x ≤ 75 ∧ y ≤ 75 := (fill_iff 75 75 seats).2 (by decide)
end SK
#print axioms SK.fill_iff
#print axioms SK.control
