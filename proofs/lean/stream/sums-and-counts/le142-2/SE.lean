-- proof-id: pf-057f7bb60858
import Init
import WllLemmas.AwardExact
namespace Riksdag
-- RF 3:7 “partier som anmält sitt deltagande i valet”
-- Witness: exactly 26 such parties; each has 100 valid votes in each district.
def parties := 26
abbrev Party := Fin parties
def each := 100
-- Vallag 4:2 “1. Stockholms kommun,” through “29. Norrbottens län.”
def districts := 29
abbrev District := Fin districts
def localVotes (_ : Party) (_ : District) := each
def districtTotal (_ : District) := parties * each
def nationalVotes (_ : Party) := districts * each
def nationalTotal := districts * (parties * each)
-- RF 3:2 “en kammare med 349 ledamöter”
def size := 349
-- RF 3:6 “310 fasta valkretsmandat och 39 utjämningsmandat”
def fixed := 310
def adjustment := 39
-- RF 3:7 “Endast partier som har fått minst fyra procent av rösterna i hela riket
-- får delta i fördelningen av mandaten.” Positive denominators, no rounding.
def national (p : Party) : Prop := 4 * nationalTotal ≤ 100 * nationalVotes p
-- RF 3:7 “får dock delta i fördelningen av de fasta valkretsmandaten i en
-- valkrets där partiet har fått minst tolv procent av rösterna.”
def permitted (p : Party) (d : District) : Prop :=
  national p ∨ 12 * districtTotal d ≤ 100 * localVotes p d
-- Vallag 14:1 “ska ... fördela mandaten i riksdagen” and 14:3 “De fasta
-- valkretsmandaten ska för varje valkrets fördelas proportionellt mellan
-- partier som får delta i fördelningen.” Allow ANY map of fixed seats to
-- districts and ANY tie outcomes. Even one legal fixed assignment is necessary.
def fixedPossible : Prop := ∃ f : Fin fixed → District × Party,
  ∀ i, permitted (f i).2 (f i).1
-- RF 3:8 “för de partier som deltar i fördelningen”; Vallag 14:5
-- “ska man vid fördelningen av utjämningsmandaten bortse från partiet ...
-- Detsamma gäller ... om det fått mindre än 4 procent av rösterna i landet.”
def adjustmentPossible : Prop := ∃ f : Fin adjustment → Party, ∀ i, national (f i)

theorem tally : nationalTotal = 75400 ∧ fixed + adjustment = size ∧
    ∀ p d, nationalVotes p = 2900 ∧ districtTotal d = 2600 ∧ localVotes p d = 100 := by
  refine ⟨rfl, rfl, ?_⟩
  intro p d; exact ⟨rfl, rfl, rfl⟩

theorem blocked : ¬ fixedPossible ∧ ¬ adjustmentPossible := by
  constructor
  · rintro ⟨f, h⟩
    have no : ¬ permitted (f ⟨0, by decide⟩).2 (f ⟨0, by decide⟩).1 := by
      unfold permitted national nationalVotes districtTotal localVotes; decide
    exact no (h ⟨0, by decide⟩)
  · rintro ⟨f, h⟩
    have no : ¬ national (f ⟨0, by decide⟩) := by unfold national nationalVotes; decide
    exact no (h ⟨0, by decide⟩)
#print axioms tally
#print axioms blocked
open WllLemmas.ShareGate in
/-- Exact, any national result: some poll leaves every one of n parties under four per cent iff n ≥ 26. -/
theorem all_below_exact (n : Nat) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 4 100 vs.sum v) ↔ parties ≤ n := by
  rw [allFail_iff 4 100 n]
  unfold parties; omega

open WllLemmas.ShareGate in
theorem all_below_iff (n : Nat) (_hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 4 100 vs.sum v) ↔ parties ≤ n := all_below_exact n

open WllLemmas.ShareGate in
/-- Exact for n equal parties with e > 0 votes in every district: a party may take fixed seats (four per cent
nationally or twelve per cent locally) iff n ≤ 25. The planted fault is 25 parties: the seats can be given. -/
theorem equal_iff (n e : Nat) (he : 0 < e) :
    (passes 4 100 (n * (districts * e)) (districts * e) ∨ passes 12 100 (n * e) e) ↔ n ≤ 25 := by
  rw [WllLemmas.AwardExact.equal_passes_iff 4 100 n _ (Nat.mul_pos (by decide) he),
    WllLemmas.AwardExact.equal_passes_iff 12 100 n e he]
  omega
end Riksdag
#print axioms Riksdag.all_below_iff
#print axioms Riksdag.equal_iff
