-- proof-id: pf-6eec02c7513f
namespace Seats
-- 369/1990 §11(3)(a) “do 40 obyvateľov obce 3 poslanci”
abbrev mandates := 3
abbrev Member := Fin mandates
-- §13b(1) “Zástupca starostu môže byť len poslanec.” No exclusion from service.
def deputy : Member := 0
-- 180/2014 §173(1) “alebo údaj o tom, že je nezávislým kandidátom”
-- none = independent, some n = party or movement n. Three valid candidates only.
def affiliation (_ : Member) : Option Nat := none
-- §189(1) “v poradí najviac platných hlasov” (three candidates for three mandates)
def votes (i : Member) := 13 - i.val
-- §166(2) “12 alebo menej poslancov ... sa môže utvoriť jeden volebný obvod”
-- §171(9) “listina podpísaná voličmi” and príloha 1 “do 50 | 10”.
-- One district; distinct supporters even allowing another ten for a separate mayor.
-- 369/1990 §11(2) “Funkcia poslanca je nezlučiteľná s funkciou ... starostu”
def residents := 40
def poll := residents ≤ 40 ∧ mandates ≤ 12 ∧ (mandates + 1) * 10 ≤ residents ∧
  votes 0 + votes 1 + votes 2 ≤ residents ∧ votes 0 > votes 1 ∧ votes 1 > votes 2 ∧
  votes 2 > 0 ∧ affiliation deputy = none
instance : Decidable poll := by unfold poll; infer_instance
theorem witness : poll := by decide
#print axioms witness

-- 357/2004 čl. 2(1)(o) “starostov obcí”; čl. 7(5)(a)
-- “starosta obce komisii obecného zastupiteľstva. Členom tejto komisie môže byť iba poslanec obecného zastupiteľstva.”
-- “Ak sú v obecnom zastupiteľstve zástupcovia politických strán a politických hnutí alebo nezávislí poslanci”
-- “z jedného zástupcu každej politickej strany alebo politického hnutia a jedného zástupcu nezávislých poslancov”
-- With no parties, only the independent slot. Any member can hold it.
def initial (i : Member) := affiliation i = none ∧ ∀ j : Member, affiliation j = none
instance (i) : Decidable (initial i) := by unfold initial; infer_instance
-- “doplní sa počet členov komisie o zástupcu politickej strany alebo politického hnutia s najvyšším počtom poslancov”
-- Relax maximality and repetition: require only that a first addition represents ANY party/movement.
def eligible (j : Member) := (affiliation j).isSome = true
instance (j) : Decidable (eligible j) := by unfold eligible; infer_instance
-- “Komisia musí mať aspoň troch členov; ak sa tento počet nedosiahne týmto spôsobom”
-- Even allowing arbitrary subsequent additions, one initial member needs a first addition.
def possible := ∃ i : Member, initial i ∧ (3 ≤ (1 : Nat) ∨ ∃ j : Member, j ≠ i ∧ eligible j)
instance : Decidable possible := by unfold possible; infer_instance
theorem starts : initial deputy := by decide
#print axioms starts
theorem blocked : ¬ possible := by decide
#print axioms blocked
end Seats
