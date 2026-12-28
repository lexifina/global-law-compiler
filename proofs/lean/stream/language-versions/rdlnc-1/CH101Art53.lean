-- proof-id: pf-b1b60e231b53
/-
RDLN-C, lead rdlnc-1. Swiss Federal Constitution (SR 101), Art. 53(2), German / French / Italian.
The three versions are equally binding (PublG, SR 170.512, Art. 14(1)).

DE: "Änderungen im Bestand der Kantone bedürfen der Zustimmung der betroffenen Bevölkerung, der
     betroffenen Kantone sowie von Volk und Ständen."
FR: "Toute modification du nombre des cantons ou de leur statut est soumise à l'approbation du corps
     électoral concerné et des cantons concernés ainsi qu'au vote du peuple et des cantons."
IT: "Qualsiasi modifica del numero dei Cantoni richiede il consenso del Popolo e dei Cantoni interessati,
     nonché quello del Popolo svizzero e dei Cantoni."

Question: does a change in a canton's status that leaves the number of cantons unchanged (e.g. a half
cantonal vote under Art. 142(4)/150(2) becoming a full one) need the approval of the voters and the
cantons concerned?  FR: yes, even at its narrowest reading.  IT: no, even at its widest.  DE: either.
-/
import WllLemmas.VersionsExact

namespace RDLNC.CH101Art53
open WllLemmas.Versions

/-- A change to the cantons, described by the two features Art. 53(2) can turn on. -/
structure Change where
  /-- the number of cantons changes (a canton is created, merged, split or dissolved) -/
  number : Bool
  /-- the status of a canton changes (e.g. half cantonal vote to full, Art. 142(4), 150(2)) -/
  status : Bool
  deriving DecidableEq, Repr

/-- Readings: `true` = Art. 53(2) requires the approval of the voters and cantons concerned. -/
-- FR "du nombre des cantons ou de leur statut": both alternatives are written out, so even the
-- narrowest reading covers a status change; nothing wider is written.
def frLo (c : Change) : Bool := c.number || c.status
def frHi (c : Change) : Bool := c.number || c.status
-- IT "del numero dei Cantoni": only the number; Art. 53(1) IT protects "l'esistenza e il territorio",
-- no status, so even the widest reading stops at changes in number.
def itLo (c : Change) : Bool := c.number
def itHi (c : Change) : Bool := c.number
-- DE "im Bestand der Kantone": narrowest = existence (number); widest = existence and status
-- (the FR rendering of "Bestand" in Art. 53(1) is "l'existence et le statut").
def deLo (c : Change) : Bool := c.number
def deHi (c : Change) : Bool := c.number || c.status

inductive V | de | fr | it
  deriving DecidableEq, Repr

def lo : V → Change → Bool
  | .de => deLo | .fr => frLo | .it => itLo
def hi : V → Change → Bool
  | .de => deHi | .fr => frHi | .it => itHi

/-- Each version's narrowest reading lies inside its widest. -/
theorem lo_le_hi : ∀ v c, lo v c = true → hi v c = true := by
  intro v c h; cases v <;> cases c with | mk n s => cases n <;> cases s <;> simp_all [lo, hi, deLo, deHi, frLo, frHi, itLo, itHi]

/-- The witness: a change of status that leaves the number of cantons unchanged. -/
def statusOnly : Change := { number := false, status := true }

/-- The answers of the three versions on the witness. -/
theorem answers :
    frLo statusOnly = true ∧ frHi statusOnly = true ∧
    itLo statusOnly = false ∧ itHi statusOnly = false ∧
    deLo statusOnly = false ∧ deHi statusOnly = true := by decide

/-- FR and IT diverge: no reading is faithful to both. -/
theorem fr_it_diverge : ¬ ∃ R, Faithful frLo frHi R ∧ Faithful itLo itHi R :=
  no_common_two_of_witness frLo frHi itLo itHi statusOnly rfl rfl

/-- Hence no reading is faithful to all three versions. -/
theorem no_common_reading : ¬ ∃ R : Change → Bool, ∀ v, Faithful (lo v) (hi v) R :=
  no_common_of_witness lo hi V.fr V.it statusOnly rfl rfl

/-- The German version overlaps with each of the others (it is the ambiguous one). -/
theorem de_fr_overlap : ∃ R, Faithful deLo deHi R ∧ Faithful frLo frHi R := by
  refine (common_two_iff deLo deHi frLo frHi ?_ ?_).2 ⟨?_, ?_⟩ <;>
    intro c h <;> cases c with | mk n s => cases n <;> cases s <;> simp_all [deLo, deHi, frLo, frHi]

theorem de_it_overlap : ∃ R, Faithful deLo deHi R ∧ Faithful itLo itHi R := by
  refine (common_two_iff deLo deHi itLo itHi ?_ ?_).2 ⟨?_, ?_⟩ <;>
    intro c h <;> cases c with | mk n s => cases n <;> cases s <;> simp_all [deLo, deHi, itLo, itHi]

/-- Minimality: the witness is the only case on which FR (narrowest) and IT (widest) part. -/
theorem witness_unique : ∀ c, frLo c = true → itHi c = false → c = statusOnly := by
  intro c h1 h2; cases c with | mk n s => cases n <;> cases s <;> simp_all [frLo, itHi, statusOnly]

/-- Exact, every case and every pair of readings: French and Italian always answer differently exactly on a change of
status without a change of number. On every other case some pair of readings agrees. -/
theorem fr_it_forced_iff (c : Change) :
    (∀ R S, Faithful frLo frHi R → Faithful itLo itHi S → R c ≠ S c) ↔ c = statusOnly := by
  refine (forced_apart_iff frLo frHi itLo itHi (lo_le_hi .fr) (lo_le_hi .it) c).trans ?_
  revert c
  intro ⟨n, s⟩
  cases n <;> cases s <;> decide
/-- Control: had the Italian text also named status, one reading would serve all three versions. -/
theorem amended_control : ∃ R, Faithful frLo frHi R ∧ Faithful (fun c => c.number || c.status) (fun c => c.number || c.status) R ∧
    Faithful deLo deHi R := by
  refine ⟨frLo, fun _ => ⟨id, id⟩, fun _ => ⟨id, id⟩, fun c => ⟨fun h => ?_, id⟩⟩
  have h : c.number = true := h
  show (c.number || c.status) = true
  rw [h]; rfl
end RDLNC.CH101Art53

#print axioms RDLNC.CH101Art53.no_common_reading
#print axioms RDLNC.CH101Art53.fr_it_diverge
#print axioms RDLNC.CH101Art53.de_fr_overlap
#print axioms RDLNC.CH101Art53.de_it_overlap
#print axioms RDLNC.CH101Art53.witness_unique
#print axioms RDLNC.CH101Art53.answers
#print axioms RDLNC.CH101Art53.fr_it_forced_iff
#print axioms RDLNC.CH101Art53.amended_control
