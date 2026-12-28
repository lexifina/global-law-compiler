-- proof-id: pf-3434753f559b
/-
RDLN-E, lead rdlne-1. Swiss Federal Constitution (SR 101), Art. 44(3), German / French / Italian.
The three versions are equally binding (PublG, SR 170.512, Art. 14(1): "Bei Erlassen sind die drei
Fassungen in gleicher Weise verbindlich").

DE: "Streitigkeiten zwischen Kantonen oder zwischen Kantonen und dem Bund werden nach Möglichkeit durch
     Verhandlung und Vermittlung beigelegt."
FR: "Les différends entre les cantons ou entre les cantons et la Confédération sont, autant que possible,
     réglés par la négociation ou par la médiation."
IT: "Le controversie tra i Cantoni o tra i Comuni e la Confederazione vanno composte per quanto possibile
     con il negoziato e la mediazione."

Question: must a dispute between a canton and the Confederation be settled, as far as possible, by
negotiation and mediation under Art. 44(3)?  DE and FR: yes, even at their narrowest readings.
IT: no, even at its widest (it names disputes between the communes and the Confederation instead).
-/
import WllLemmas.VersionsExact

namespace RDLNE.CH101Art44
open WllLemmas.Versions

/-- The bodies that can be parties to a dispute Art. 44(3) might reach. -/
inductive Party | canton | commune | confed | other
  deriving DecidableEq, Repr

/-- A dispute between two parties (order irrelevant, see `between`). -/
structure Dispute where
  a : Party
  b : Party
  deriving DecidableEq, Repr

/-- The dispute is between p and q, in either order. -/
def between (p q : Party) (d : Dispute) : Bool :=
  (d.a == p && d.b == q) || (d.a == q && d.b == p)

/-- Readings: `true` = Art. 44(3) directs that the dispute be settled, as far as possible, by
    negotiation and mediation. -/
-- DE "zwischen Kantonen oder zwischen Kantonen und dem Bund": both kinds are written out, so even the
-- narrowest reading covers canton-canton and canton-Confederation disputes. Widest: allowed, for
-- caution, to reach also a commune's dispute with the Confederation (communes are organised by their
-- canton, Art. 50); this only adds overlap.
def deLo (d : Dispute) : Bool := between .canton .canton d || between .canton .confed d
def deHi (d : Dispute) : Bool := deLo d || between .commune .confed d
-- FR "entre les cantons ou entre les cantons et la Confédération": same as DE.
def frLo (d : Dispute) : Bool := between .canton .canton d || between .canton .confed d
def frHi (d : Dispute) : Bool := frLo d || between .commune .confed d
-- IT "tra i Cantoni o tra i Comuni e la Confederazione": canton-canton and commune-Confederation are
-- written out; "Comuni" (municipalities) cannot be read as "Cantoni", so even the widest reading
-- stops there.
def itLo (d : Dispute) : Bool := between .canton .canton d || between .commune .confed d
def itHi (d : Dispute) : Bool := itLo d

inductive V | de | fr | it
  deriving DecidableEq, Repr

def lo : V → Dispute → Bool
  | .de => deLo | .fr => frLo | .it => itLo
def hi : V → Dispute → Bool
  | .de => deHi | .fr => frHi | .it => itHi

/-- Each version's narrowest reading lies inside its widest. -/
theorem lo_le_hi : ∀ v d, lo v d = true → hi v d = true := by
  intro v d
  cases v <;> cases d with
  | mk a b => cases a <;> cases b <;> decide

/-- The witness: a dispute between a canton and the Confederation. -/
def cantonConfed : Dispute := { a := .canton, b := .confed }

/-- The answers of the three versions on the witness. -/
theorem answers :
    deLo cantonConfed = true ∧ deHi cantonConfed = true ∧
    frLo cantonConfed = true ∧ frHi cantonConfed = true ∧
    itLo cantonConfed = false ∧ itHi cantonConfed = false := by decide

/-- DE and IT diverge: no reading is faithful to both. -/
theorem de_it_diverge : ¬ ∃ R, Faithful deLo deHi R ∧ Faithful itLo itHi R :=
  no_common_two_of_witness deLo deHi itLo itHi cantonConfed rfl rfl

/-- FR and IT diverge: no reading is faithful to both. -/
theorem fr_it_diverge : ¬ ∃ R, Faithful frLo frHi R ∧ Faithful itLo itHi R :=
  no_common_two_of_witness frLo frHi itLo itHi cantonConfed rfl rfl

/-- Hence no reading is faithful to all three versions. -/
theorem no_common_reading : ¬ ∃ R : Dispute → Bool, ∀ v, Faithful (lo v) (hi v) R :=
  no_common_of_witness lo hi V.de V.it cantonConfed rfl rfl

/-- DE and FR overlap (they say the same thing). -/
theorem de_fr_overlap : ∃ R, Faithful deLo deHi R ∧ Faithful frLo frHi R := by
  refine (common_two_iff deLo deHi frLo frHi ?_ ?_).2 ⟨?_, ?_⟩ <;>
    intro d <;> cases d with
    | mk a b => cases a <;> cases b <;> decide

/-- Completeness and minimality: every (narrowest-covers, widest-excludes) triple has IT as the
    excluding version and a canton-Confederation dispute as the case. So the canton-Confederation
    dispute is the only question on which the versions part, and IT is the odd one out. -/
theorem witness_complete :
    ∀ i j d, lo i d = true → hi j d = false → j = V.it ∧ i ≠ V.it ∧ between .canton .confed d = true := by
  intro i j d
  cases i <;> cases j <;> cases d with
  | mk a b => cases a <;> cases b <;> decide

/-- The same, through the general characterisation: the versions diverge, and only on such cases. -/
theorem diverge_exactly :
    (¬ ∃ R : Dispute → Bool, ∀ v, Faithful (lo v) (hi v) R) ∧
      ∀ i j d, lo i d = true → hi j d = false → between .canton .confed d = true :=
  ⟨(diverge_iff_witness lo hi).2 ⟨V.de, V.it, cantonConfed, rfl, rfl⟩,
   fun i j d h1 h2 => (witness_complete i j d h1 h2).2.2⟩

/-- The converse case (a commune's dispute with the Confederation) is not a divergence under the
    cautious widest DE/FR readings above: IT covers it, DE and FR at their widest may. -/
theorem commune_case :
    itLo { a := .commune, b := .confed } = true ∧ deLo { a := .commune, b := .confed } = false ∧
    deHi { a := .commune, b := .confed } = true := by decide

/-- Exact, every dispute and every pair of readings: German and Italian always answer differently exactly on a dispute
between a canton and the Confederation. -/
theorem de_it_forced_iff (d : Dispute) :
    (∀ R S, Faithful deLo deHi R → Faithful itLo itHi S → R d ≠ S d) ↔ between .canton .confed d = true := by
  refine (forced_apart_iff deLo deHi itLo itHi (lo_le_hi .de) (lo_le_hi .it) d).trans ?_
  revert d
  intro ⟨a, b⟩
  cases a <;> cases b <;> decide

/-- Control: with "Cantoni" for "Comuni" in the Italian text the same method finds a reading faithful to all three. -/
def itFixed (d : Dispute) : Bool := between .canton .canton d || between .canton .confed d
theorem cantoni_control : ∃ R : Dispute → Bool, ∀ v, Faithful (if v = V.it then itFixed else lo v)
    (if v = V.it then itFixed else hi v) R := by
  refine (common_iff _ _).2 ?_
  intro i j d
  cases i <;> cases j <;> cases d with
  | mk a b => cases a <;> cases b <;> decide
end RDLNE.CH101Art44

#print axioms RDLNE.CH101Art44.no_common_reading
#print axioms RDLNE.CH101Art44.de_it_diverge
#print axioms RDLNE.CH101Art44.fr_it_diverge
#print axioms RDLNE.CH101Art44.answers
#print axioms RDLNE.CH101Art44.de_fr_overlap
#print axioms RDLNE.CH101Art44.witness_complete
#print axioms RDLNE.CH101Art44.diverge_exactly
#print axioms WllLemmas.Versions.common_iff
#print axioms WllLemmas.Versions.diverge_iff_witness
#print axioms RDLNE.CH101Art44.de_it_forced_iff
#print axioms RDLNE.CH101Art44.cantoni_control
