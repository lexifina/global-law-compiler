-- proof-id: pf-b3779acbc66e
import Init
import WllLemmas.AwardExact
namespace TweedeKamer
-- Admitted lists after consolidation. All have different nominees and names.
-- H11: “dezelfde aanduiding van een politieke groepering ... of waarvan de eerste kandidaat dezelfde is”
-- I14(3): “genummerd de overige lijsten”
def count := 151
abbrev Ticket := Fin count
-- Witness: 150 valid votes per list, no other votes. One distinct candidate each.
def each := 150
def votes (_ : Ticket) := each
-- Grondwet 51(2): “De Tweede Kamer bestaat uit honderdvijftig leden.”
def seats := 150
-- P5: “de som van de stemcijfers van alle lijsten door het aantal te verdelen zetels”
-- Sum of count identical tallies. Exact division certified below.
def total := count * each
def quota := total / seats
-- P6: “Zoveel maal als de kiesdeler is begrepen in het stemcijfer van een lijst”
def initial (i : Ticket) := votes i / quota
-- P7(1): “De overblijvende zetels, die restzetels worden genoemd”
def left := seats - count * (each / quota)
-- P7(2) Tweede Kamer: “komen bij deze toewijzing niet in aanmerking lijsten
-- waarvan het stemcijfer lager is dan de kiesdeler.”
def eligible (i : Ticket) : Prop := quota ≤ votes i
-- P7(1): “negentien of meer ... achtereenvolgens toegewezen ... het grootste
-- gemiddelde aantal stemmen per toegewezen zetel ... beslist zo nodig het lot.”
-- Cross-multiply positive denominators. All tied maxima allowed, even before a draw.
def first (i : Ticket) : Prop := eligible i ∧ ∀ j : Ticket, eligible j →
  votes j * (initial i + 1) ≤ votes i * (initial j + 1)
-- P20: “Het centraal stembureau stelt de uitslag van de verkiezing ... vast”
-- Necessary firstStep only, not an algorithm for later seats.
def firstStep : Prop := seats ≥ 19 → left > 0 → ∃ i : Ticket, first i

theorem tally : total = 22650 ∧ quota = 151 ∧ quota * seats = total ∧
    (∀ i : Ticket, initial i = 0) ∧ left = 150 := by
  refine ⟨rfl, rfl, rfl, ?_, rfl⟩
  intro i; unfold initial votes; decide

theorem blocked : ¬ firstStep := by
  intro h
  obtain ⟨i, hi, _⟩ := h (by decide) (by decide)
  have no : ¬ eligible i := by unfold eligible votes; decide
  exact no hi
#print axioms tally
#print axioms blocked
-- The same for any poll, 150 seats, exact quota: list i is below the quota iff votes_i * 150 < total.
open WllLemmas.ShareGate WllLemmas.QuotaFloor in
/-- Exact: some poll leaves every one of n lists below the quota (so no remainder seat can be given under P7(2)) iff
there are at least 151 lists. The planted fault is 150 lists: some list then always reaches the quota. -/
theorem all_below_exact (n : Nat) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 1 seats vs.sum v) ↔ count ≤ n := by
  rw [allFail_iff 1 seats n, Nat.one_mul]
  exact Iff.rfl

open WllLemmas.ShareGate in
theorem all_below_iff (n : Nat) (_hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 1 seats vs.sum v) ↔ count ≤ n := all_below_exact n

open WllLemmas.ShareGate in
/-- Exact for lists with the same number of votes: they reach the quota iff there are at most 150 of them. -/
theorem equal_iff (n v : Nat) (hv : 0 < v) : passes 1 seats (n * v) v ↔ n ≤ seats := by
  rw [WllLemmas.AwardExact.equal_passes_iff 1 seats n v hv, Nat.one_mul]
end TweedeKamer
#print axioms TweedeKamer.all_below_iff
#print axioms TweedeKamer.equal_iff
