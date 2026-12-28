-- proof-id: pf-d4838daa46b6
/-!
# Nationality at birth: full classification over all fact patterns (EXPLORE-B, card 01, part 2)

A child is born in a birth state `B` to parents who are Italian citizens born abroad
and fall under L. 91/1992 art. 3-bis(1) (no exception a)-d) applies). Their other
nationality, if any, is not attributed automatically to a child born abroad (`o = false`).

`s` : the birth state attributes its nationality at birth.
`i` : Italy attributes citizenship by birth (art. 1(1)(a) as limited by art. 3-bis).

Italy, art. 3-bis(1): "e' considerato non avere mai acquistato la cittadinanza italiana
chi e' nato all'estero ... ed e' in possesso di altra cittadinanza, salvo che ricorra
una delle seguenti condizioni".  So  i = exc || !(s || o).

Birth-state rule types (each quoted in the card):
* `actual`  ES CC art. 17.1(c) "si la legislacion de ninguno de ellos atribuye al hijo una
             nacionalidad"; PT Lei 37/81 art. 1(1)(g) "que nao possuam outra nacionalidade":
             s = !(i || o)
* `modal`   FR C. civ. art. 19-1 2deg "ne permettent en aucune facon qu'il se voie transmettre":
             s = !(the parental laws permit transmission in SOME case)
* `escape`  BE C. nat. art. 10 par. 1: residual, "Toutefois ... ne s'appliquera pas si l'enfant
             peut obtenir une autre nationalite moyennant ... une demarche administrative"
* `soli`    unconditional ius soli: s = true
-/

inductive BirthRule | actual | modal | escape | soli
  deriving DecidableEq, Repr

/-- Italy's rule as a function of the facts. -/
def italy (exc o s : Bool) : Bool := exc || !(s || o)

/-- Italian law permits transmission in SOME case: there is an `s'` at which `italy` grants. -/
def italyPermitsSomehow (exc o : Bool) : Bool := italy exc o false || italy exc o true

/-- The birth state's rule. `adminStep` : another nationality is obtainable by an
administrative step at the parents' consulate (for Italy: art. 4(1-bis) declaration). -/
def birth (r : BirthRule) (exc o adminStep i : Bool) : Bool :=
  match r with
  | .actual => !(i || o)
  | .modal  => !(italyPermitsSomehow exc o || o)
  | .escape => !(i || o) && !adminStep
  | .soli   => true

/-- A consistent nationality assignment: both statutes hold at once. -/
def Consistent (r : BirthRule) (exc o adminStep s i : Bool) : Prop :=
  s = birth r exc o adminStep i ∧ i = italy exc o s

instance (r exc o a s i) : Decidable (Consistent r exc o a s i) := by
  unfold Consistent; exact inferInstance

/-- Main fact pattern (no exception, no automatically attributed other nationality):
under ES 17.1(c) / PT 1(1)(g) there are exactly two consistent assignments,
"birth state only" and "Italian only"; never none, never both. -/
theorem actual_two_fixed_points :
    ∀ s i : Bool, Consistent .actual false false false s i ↔
      ((s = true ∧ i = false) ∨ (s = false ∧ i = true)) := by decide

/-- France (modal wording): exactly one, Italian only. -/
theorem modal_unique :
    ∀ s i : Bool, Consistent .modal false false false s i ↔ (s = false ∧ i = true) := by decide

/-- Belgium art. 10 with the administrative-step proviso met (art. 4(1-bis) declaration):
exactly one, Italian only. -/
theorem escape_unique :
    ∀ s i : Bool, Consistent .escape false false true s i ↔ (s = false ∧ i = true) := by decide

/-- Without the proviso met, Belgium's rule behaves like Spain's: two again. -/
theorem escape_unmet_two :
    ∀ s i : Bool, Consistent .escape false false false s i ↔
      ((s = true ∧ i = false) ∨ (s = false ∧ i = true)) := by decide

/-- Unconditional ius soli: exactly one, birth state only. -/
theorem soli_unique :
    ∀ s i : Bool, Consistent .soli false false false s i ↔ (s = true ∧ i = false) := by decide

/-- Control: if an art. 3-bis exception applies, Spain's rule has exactly one solution. -/
theorem actual_with_exception_unique :
    ∀ s i : Bool, Consistent .actual true false false s i ↔ (s = false ∧ i = true) := by decide

/-- Control: if the other parental nationality IS attributed automatically, exactly one
solution, and it is neither Spanish nor Italian. -/
theorem actual_with_other_unique :
    ∀ s i : Bool, Consistent .actual false true false s i ↔ (s = false ∧ i = false) := by decide

/-- The 1961 Convention on the Reduction of Statelessness, art. 1(1) (birth state grants to a
person born in its territory who would otherwise be stateless) and art. 4(1) (only for a
person NOT born in a Contracting State, so it does not bind Italy here). Adding art. 1(1)
as an extra constraint on Spain leaves both assignments standing. -/
def Conv61Art1 (o s i : Bool) : Prop := (i = false ∧ o = false) → s = true

instance (o s i) : Decidable (Conv61Art1 o s i) := by unfold Conv61Art1; exact inferInstance

theorem convention_does_not_select :
    ∀ s i : Bool, (Consistent .actual false false false s i ∧ Conv61Art1 false s i) ↔
      ((s = true ∧ i = false) ∨ (s = false ∧ i = true)) := by decide

/-! ## Grounded (Kleene three-valued) reading: a registrar who settles one status only
after the other gets no answer. -/

inductive K3 | t | f | u
  deriving DecidableEq, Repr

def K3.neg : K3 → K3 | .t => .f | .f => .t | .u => .u

/-- information order: u below t and f -/
def K3.le : K3 → K3 → Prop
  | .u, _ => True
  | .t, .t => True
  | .f, .f => True
  | _, _ => False

/-- the joint operator of ES 17.1(c) and IT 3-bis in the main fact pattern -/
def step (p : K3 × K3) : K3 × K3 := (K3.neg p.2, K3.neg p.1)

/-- Exact: the joint operator has three fixed points, no answer at all and the two assignments of
`actual_two_fixed_points`. The first lies below the others, so the cautious reading gives no answer. (The second half of
`grounded_is_undetermined` alone says nothing: u is below everything.) -/
theorem step_fixed (p : K3 × K3) : step p = p ↔ p = (.u, .u) ∨ p = (.t, .f) ∨ p = (.f, .t) := by
  obtain ⟨a, b⟩ := p; cases a <;> cases b <;> decide

theorem grounded_is_undetermined :
    step (.u, .u) = (.u, .u) ∧
    ∀ p : K3 × K3, step p = p → K3.le K3.u p.1 ∧ K3.le K3.u p.2 := by
  refine ⟨rfl, ?_⟩
  intro p _; exact ⟨trivial, trivial⟩

/-! ## Any number of residual rules ("grant iff no other nationality"): the consistent
assignments are exactly those with ONE nationality. So with k ≥ 2 such rules the statutes
never leave the child stateless and never pick one. -/

def Residual (n : Nat) (x : Fin n → Bool) : Prop :=
  ∀ i, x i = true ↔ ∀ j, j ≠ i → x j = false

theorem residual_iff_exactly_one (n : Nat) (hn : 0 < n) (x : Fin n → Bool) :
    Residual n x ↔ ∃ i, ∀ j, x j = true ↔ j = i := by
  constructor
  · intro h
    -- some state grants
    have hex : ∃ i, x i = true := by
      apply Classical.byContradiction
      intro hno
      have hall : ∀ j, x j = false := by
        intro j
        cases hj : x j with
        | false => rfl
        | true => exact absurd ⟨j, hj⟩ hno
      have h0 := (h ⟨0, hn⟩).2 (fun j _ => hall j)
      rw [hall ⟨0, hn⟩] at h0
      exact Bool.noConfusion h0
    obtain ⟨i, hi⟩ := hex
    refine ⟨i, fun j => ⟨fun hj => ?_, fun hji => hji ▸ hi⟩⟩
    apply Classical.byContradiction
    intro hne
    have := (h j).1 hj i (fun hij => hne hij.symm)
    rw [hi] at this
    exact Bool.noConfusion this
  · rintro ⟨i, hi⟩ k
    constructor
    · intro hk j hjk
      cases hj : x j with
      | false => rfl
      | true =>
        have e1 := (hi j).1 hj
        have e2 := (hi k).1 hk
        exact absurd (e1.trans e2.symm) hjk
    · intro hall
      apply Classical.byContradiction
      intro hk
      have hki : k ≠ i := fun hki => hk ((hi k).2 hki)
      have := hall i (fun hik => hki hik.symm)
      rw [(hi i).2 rfl] at this
      exact Bool.noConfusion this


/-! ## Classification over every fact pattern and every birth-rule type -/

def BirthRule.all : List BirthRule := [.actual, .modal, .escape, .soli]

/-- number of consistent (s, i) assignments -/
def countSolutions (r : BirthRule) (exc o a : Bool) : Nat :=
  ([(false, false), (false, true), (true, false), (true, true)].filter
    (fun p => decide (Consistent r exc o a p.1 p.2))).length

/-- The circle (two answers) occurs exactly when no art. 3-bis exception applies, no other
parental nationality is automatic, and the birth rule depends on actual attribution
(ES/PT, or BE with its proviso unmet). In every other case exactly one answer.
Never zero answers (the statutes are never jointly unsatisfiable) and never three or four. -/
theorem classification :
    ∀ r ∈ BirthRule.all, ∀ exc o a : Bool,
      countSolutions r exc o a =
        (if !exc && !o && (r == .actual || (r == .escape && !a)) then 2 else 1) := by
  decide

#print axioms classification
/-- The hypothesis `0 < n` of `residual_iff_exactly_one` is needed: with no state the rules hold and nobody grants. -/
theorem residual_none (x : Fin 0 → Bool) : Residual 0 x ∧ ¬ ∃ i, ∀ j, x j = true ↔ j = i :=
  ⟨fun i => i.elim0, fun ⟨i, _⟩ => i.elim0⟩
#print axioms step_fixed
#print axioms residual_none
