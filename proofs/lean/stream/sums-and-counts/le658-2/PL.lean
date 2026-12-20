-- proof-id: pf-f81de68f4751
namespace PL
-- Art 204 §1: “komitetowi wyborczemu wyborców”; art 208 §1: “w każdym okręgu wyborczym jedną listę”.
-- All ordinary voters' committees, in every district. No coalition.
abbrev Committee := Fin 34
-- Art 211 §§2,3: “większa niż dwukrotność liczby posłów”; each sex “nie może być mniejsza niż 35%”.
-- Art 201 §2 “co najmniej 7 posłów”. Take m of each sex for m seats.
theorem lists (m : Nat) (_ : 7 ≤ m) : m ≤ m+m ∧ m+m ≤ 2*m ∧ 35*(m+m) ≤ 100*m := by omega
-- Art 193 “Do Sejmu wybiera się 460 posłów”. Each committee polls 100 votes per district seat.
def votes (_ : Committee) := 100*460
def total := 34*(100*460)
-- Art 197 §1 “zrzeszonych w zarejestrowanych organizacjach mniejszości narodowych”: none.
def exempt (_ : Committee) := false
-- Art 196 §1 “wyłącznie ... co najmniej 5% ważnie oddanych głosów w skali kraju”.
def primary (i : Committee) := decide (5*total ≤ 100*votes i)
-- Art 198 “żadnego komitetu wyborczego” ... “co najmniej 3% ważnie oddanych głosów w skali kraju”.
-- Grant this fallback even unconditionally, a superset.
def eligible (i : Committee) := exempt i || primary i || decide (3*total ≤ 100*votes i)
-- Art 231 §2 “warunki uprawniające do uczestniczenia”; 232 §1 “pomiędzy uprawnione listy”
-- “na każdą z tych list ... dzieli się kolejno przez: 1; 2; 3”. Any positive divisor allowed.
def source (i : Committee) (d : Nat) := eligible i = true ∧ 0 < d
theorem fallback (i : Committee) : primary i = false ∧ votes i > 0 := by unfold primary total votes; decide
theorem blocked (i : Committee) (d : Nat) : ¬ source i d := by
  intro h
  have no : eligible i = false := by unfold eligible exempt primary total votes; decide
  exact Bool.noConfusion (no.symm.trans h.1)
#print axioms lists
#print axioms fallback
#print axioms blocked
end PL
