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
/-- čl. 7(5)(a), any council: one representative of each party and one of the independents, topped up only with
representatives of parties. So a commission has at most one independent and at least three members. -/
def Commission {n : Nat} (aff : Fin n → Option Nat) (c : List (Fin n)) : Prop :=
  c.Nodup ∧ 3 ≤ c.length ∧ ∀ i ∈ c, ∀ j ∈ c, aff i = none → aff j = none → i = j
/-- General: a council of independents only, of any size, cannot form the commission. -/
theorem blocked_every_council {n : Nat} (aff : Fin n → Option Nat) (h : ∀ i, aff i = none) (c : List (Fin n)) :
    ¬ Commission aff c := by
  rintro ⟨hd, hl, hone⟩
  match c, hd, hl with
  | a :: b :: _, hd, _ =>
    have : a = b := hone a (by simp) b (by simp) (h a) (h b)
    simp [this] at hd
/-- Exact, any council: the commission can be formed iff there are at least three deputies and at least two of them stand
for a party or movement. -/
theorem commission_iff {n : Nat} (aff : Fin n → Option Nat) :
    (∃ c, Commission aff c) ↔ 3 ≤ n ∧ 2 ≤ ((List.finRange n).filter fun i => (aff i).isSome).length := by
  have nd : (List.finRange n).Nodup := List.nodup_finRange n
  constructor
  · rintro ⟨c, hd, hl, hone⟩
    have total : c.length ≤ n := by
      simpa using List.Nodup.length_le_of_subset hd (fun i _ => List.mem_finRange i)
    have party : (c.filter fun i => (aff i).isSome).length ≤ ((List.finRange n).filter fun i => (aff i).isSome).length :=
      List.Nodup.length_le_of_subset (hd.filter _) fun i hi =>
        List.mem_filter.2 ⟨List.mem_finRange i, (List.mem_filter.1 hi).2⟩
    have free : (c.filter fun i => !(aff i).isSome).length ≤ 1 := by
      have hd' := hd.filter (fun i => !(aff i).isSome)
      have m : ∀ i ∈ c.filter (fun i => !(aff i).isSome), i ∈ c ∧ aff i = none := fun i hi => by
        simpa using List.mem_filter.1 hi
      generalize c.filter (fun i => !(aff i).isSome) = l at hd' m
      match l, hd', m with
      | [], _, _ => simp
      | [_], _, _ => simp
      | a :: b :: _, hd', m =>
        have ha := m a (by simp)
        have hb := m b (by simp)
        have := hone a ha.1 b hb.1 ha.2 hb.2
        simp [this] at hd'
    have split : ∀ l : List (Fin n), l.length =
        (l.filter fun i => (aff i).isSome).length + (l.filter fun i => !(aff i).isSome).length := fun l => by
      induction l with
      | nil => rfl
      | cons x l ih =>
        rw [List.length_cons, ih, List.filter_cons, List.filter_cons]
        cases (aff x).isSome <;> simp <;> omega
    have := split c
    omega
  · rintro ⟨h3, h2⟩
    have some_of : ∀ i ∈ (List.finRange n).filter (fun i => (aff i).isSome), aff i ≠ none := fun i hi e => by
      have := (List.mem_filter.1 hi).2; rw [e] at this; simp at this
    by_cases h : 3 ≤ ((List.finRange n).filter fun i => (aff i).isSome).length
    · exact ⟨_, nd.filter _, h, fun i hi _ _ e => absurd e (some_of i hi)⟩
    · have ⟨i, hi⟩ : ∃ i, i ∉ (List.finRange n).filter (fun i => (aff i).isSome) := by
        apply Classical.byContradiction
        intro q
        have := List.Nodup.length_le_of_subset nd fun i _ => Classical.byContradiction fun z => q ⟨i, z⟩
        rw [List.length_finRange] at this
        omega
      refine ⟨i :: (List.finRange n).filter (fun i => (aff i).isSome), List.nodup_cons.2 ⟨hi, nd.filter _⟩, by
        rw [List.length_cons]; omega, fun a ha b hb ea eb => ?_⟩
      have only : ∀ x ∈ i :: (List.finRange n).filter (fun i => (aff i).isSome), aff x = none → x = i := fun x hx e =>
        (List.mem_cons.1 hx).elim id fun q => absurd e (some_of x q)
      rw [only a ha ea, only b hb eb]
/-- Control: with two party deputies among three the commission can be formed. -/
theorem party_control : Commission (fun i : Fin 3 => if i = 0 then none else some 1) [0, 1, 2] := by
  unfold Commission; decide
end Seats
#print axioms Seats.blocked_every_council
#print axioms Seats.party_control
#print axioms Seats.commission_iff
