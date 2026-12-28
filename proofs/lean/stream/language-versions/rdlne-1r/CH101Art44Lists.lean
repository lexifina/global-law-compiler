-- proof-id: pf-0268809e3397
/-
rdlne-1r (supersedes rdlne-1). Swiss Federal Constitution (SR 101) Art. 44(3), DE / FR / IT, equally
binding (PublG, SR 170.512, Art. 14(1)). Narrowed as the proof check asked: ONLY the explicit party
lists each version writes out; nothing about which method (negotiation and/or mediation) is due, and no
widening of any version beyond its own words.
DE: 'Streitigkeiten zwischen Kantonen oder zwischen Kantonen und dem Bund'
FR: 'Les différends entre les cantons ou entre les cantons et la Confédération'
IT: 'Le controversie tra i Cantoni o tra i Comuni e la Confederazione'
Fedlex IT (2026-03-08) footnote 10 at 'Comuni': 'Nel testo francese «cantons» e nel testo tedesco
«Kantonen».'
-/
import WllLemmas.Versions

namespace RDLNI.CH101Art44Lists
open WllLemmas.Versions

inductive Party | canton | commune | confed | other
  deriving DecidableEq, Repr

/-- Every dispute: an ordered pair of parties; `between` ignores the order. -/
structure Dispute where
  a : Party
  b : Party
  deriving DecidableEq, Repr

def between (p q : Party) (d : Dispute) : Bool :=
  (d.a == p && d.b == q) || (d.a == q && d.b == p)

/-- The pairs each version writes out (its explicit party list), nothing more. -/
def deList (d : Dispute) : Bool := between .canton .canton d || between .canton .confed d
def frList (d : Dispute) : Bool := between .canton .canton d || between .canton .confed d
def itList (d : Dispute) : Bool := between .canton .canton d || between .commune .confed d

inductive V | de | fr | it
  deriving DecidableEq, Repr

def list : V → Dispute → Bool
  | .de => deList | .fr => frList | .it => itList

/-- Over EVERY dispute, DE and FR name the same parties. -/
theorem de_fr_same : ∀ d, deList d = frList d := fun _ => rfl

/-- Over EVERY dispute, DE and IT name different parties exactly for canton–Confederation and
commune–Confederation disputes (either order). -/
theorem de_it_differ_iff : ∀ d, deList d ≠ itList d ↔
    (between .canton .confed d || between .commune .confed d) = true := by
  intro d
  cases d with
  | mk a b => cases a <;> cases b <;> decide

/-- No single party list is the explicit list of all three versions (lo = hi = list). -/
theorem no_common_list : ¬ ∃ R : Dispute → Bool, ∀ v, Faithful (list v) (list v) R :=
  no_common_of_witness list list V.de V.it ⟨.canton, .confed⟩ rfl rfl

/-- Both directions are live: DE/FR name a pair IT does not, and IT names a pair DE/FR do not. -/
theorem both_ways :
    deList ⟨.canton, .confed⟩ = true ∧ itList ⟨.canton, .confed⟩ = false ∧
    deList ⟨.commune, .confed⟩ = false ∧ itList ⟨.commune, .confed⟩ = true := by decide

#print axioms de_fr_same
#print axioms de_it_differ_iff
#print axioms no_common_list
#print axioms both_ways

/-- Control: with "Cantoni" for "Comuni" one list is the explicit list of all three versions. -/
theorem cantoni_control : ∃ R : Dispute → Bool, ∀ v, Faithful
    (if v = V.it then fun d => between .canton .canton d || between .canton .confed d else list v)
    (if v = V.it then fun d => between .canton .canton d || between .canton .confed d else list v) R :=
  ⟨deList, fun v x => by cases v <;> exact ⟨id, id⟩⟩
/-- Control: with "Cantoni" for "Comuni", as the official footnote says the French and German texts read, the Italian
list is the same as theirs. -/
theorem footnote_control : ∀ d, (between .canton .canton d || between .canton .confed d) = deList d := fun _ => rfl
end RDLNI.CH101Art44Lists
#print axioms RDLNI.CH101Art44Lists.footnote_control
#print axioms RDLNI.CH101Art44Lists.cantoni_control
