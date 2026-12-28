-- proof-id: pf-a492bf8b046e
/-
EXPLORE-B3 (19 Dec 2026). Loss of nationality at 22 under five Nordic laws.
DK Indfoedsretsloven s.8(1); NO statsborgerloven s.24(1),(5); SE 2001:82 s.14 (5th para, Lag 2026:447,
in force 6 June 2026); IS lög 100/1952 art.12; FI kansalaisuuslaki 359/2003 s.34.
Each lapses on the 22nd birthday for a person born abroad with no tie; DK/NO/SE/IS save the person
"unless thereby stateless"; FI applies only to a person who "also has" a foreign nationality.
A reading of such a test is PRE (other nationalities as held just before the birthday) or
POST (as held just after all of the birthday's lapses: the consistent, fixed-point reading).
Core Lean 4, no Mathlib, no sorry, no new axioms.
-/

/-! ## Part 1. General theorems, any number of states. -/
section General
variable {α : Type} [DecidableEq α]

/-- Consistent outcome under a reading profile. `H i`: nationality i held and its 22-rule triggered;
`x i`: retained after the birthday; `post i`: state i reads its test POST (else PRE).
Loss of i happens iff some other nationality counts (retained if POST, held before if PRE). -/
def Fix (post H x : α → Bool) : Prop :=
  (∀ i, x i = true → H i = true) ∧
  ∀ i, H i = true → (x i = true ↔ ∀ j, j ≠ i → (if post i then x j else H j) = false)

def single (a : α) : α → Bool := fun i => decide (i = a)
def pair (a b : α) : α → Bool := fun i => decide (i = a) || decide (i = b)

omit [DecidableEq α] in
/-- All POST: a consistent outcome never leaves the person stateless. -/
theorem allpost_not_stateless (H x : α → Bool) (h : Fix (fun _ => true) H x)
    (a : α) (ha : H a = true) : ¬ ∀ i, x i = false := by
  intro hall
  have h1 := (h.2 a ha).2 (fun j _ => by simp [hall j])
  rw [hall a] at h1
  exact Bool.false_ne_true h1

/-- All POST: at most one nationality survives. -/
theorem allpost_at_most_one (H x : α → Bool) (h : Fix (fun _ => true) H x) (i k : α)
    (hi : x i = true) (hk : x k = true) : i = k := by
  by_cases e : k = i
  · exact e.symm
  · have h2 := (h.2 i (h.1 i hi)).1 hi k e
    simp [hk] at h2

/-- All POST: every held nationality is, on its own, a consistent survivor. -/
theorem allpost_single (H : α → Bool) (a : α) (ha : H a = true) :
    Fix (fun _ => true) H (single a) := by
  refine ⟨?_, ?_⟩
  · intro i hi
    have e : i = a := of_decide_eq_true hi
    subst e; exact ha
  · intro i _
    constructor
    · intro hi j hj
      have e : i = a := of_decide_eq_true hi
      subst e
      simp [single, hj]
    · intro hall
      by_cases e : i = a
      · simp [single, e]
      · have h3 := hall a (fun h => e h.symm)
        simp [single] at h3

/-- Two POST states held together: two different consistent outcomes. -/
theorem pair_post_post (post : α → Bool) (a b : α) (hab : a ≠ b)
    (pa : post a = true) (pb : post b = true) :
    Fix post (pair a b) (single a) ∧ Fix post (pair a b) (single b) ∧ single a ≠ single b := by
  have hba : b ≠ a := fun h => hab h.symm
  have key : ∀ c, (c = a ∨ c = b) → Fix post (pair a b) (single c) := by
    intro c hc
    refine ⟨?_, ?_⟩
    · intro i hi
      have e : i = c := of_decide_eq_true hi
      subst e
      rcases hc with h | h <;> simp [pair, h]
    · intro i hi
      have hi' : i = a ∨ i = b := by simpa [pair] using hi
      have pi : post i = true := by rcases hi' with h | h <;> simp [h, pa, pb]
      simp only [pi, ite_true]
      constructor
      · intro hx j hj
        have e : i = c := of_decide_eq_true hx
        subst e
        simp [single, hj]
      · intro hall
        by_cases e : i = c
        · simp [single, e]
        · have h3 := hall c (fun h => e h.symm)
          simp [single] at h3
  refine ⟨key a (Or.inl rfl), key b (Or.inr rfl), ?_⟩
  intro h
  have := congrFun h a
  simp [single, hab] at this

/-- Two PRE states held together: the only consistent outcome is statelessness. -/
theorem pair_pre_pre (post : α → Bool) (a b : α) (hab : a ≠ b)
    (pa : post a = false) (pb : post b = false) (x : α → Bool) (hx : Fix post (pair a b) x) :
    ∀ i, x i = false := by
  have hba : b ≠ a := fun h => hab h.symm
  intro i
  cases hxi : x i with
  | false => rfl
  | true =>
    have hHi := hx.1 i hxi
    have hi' : i = a ∨ i = b := by simpa [pair] using hHi
    have h2 := (hx.2 i hHi).1 hxi
    rcases hi' with h | h
    · subst h
      have := h2 b hba
      simp [pa, pair] at this
    · subst h
      have := h2 a hab
      simp [pb, pair] at this

/-- Impossibility: for ANY three distinct states and ANY profile of readings (one reading per
state), some pair of them, held together, either has two consistent outcomes or is left
stateless. No interpretive convention a state applies to its own clause avoids both. -/
theorem no_uniform_reading (post : α → Bool) (a b c : α)
    (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) :
    ∃ u v, u ≠ v ∧
      ((∃ x y, Fix post (pair u v) x ∧ Fix post (pair u v) y ∧ x ≠ y) ∨
       (∀ x, Fix post (pair u v) x → ∀ i, x i = false)) := by
  cases pa : post a <;> cases pb : post b <;> cases pc : post c
  · exact ⟨a, b, hab, Or.inr (pair_pre_pre post a b hab pa pb)⟩
  · exact ⟨a, b, hab, Or.inr (pair_pre_pre post a b hab pa pb)⟩
  · exact ⟨a, c, hac, Or.inr (pair_pre_pre post a c hac pa pc)⟩
  · have h := pair_post_post post b c hbc pb pc
    exact ⟨b, c, hbc, Or.inl ⟨_, _, h.1, h.2.1, h.2.2⟩⟩
  · exact ⟨b, c, hbc, Or.inr (pair_pre_pre post b c hbc pb pc)⟩
  · have h := pair_post_post post a c hac pa pc
    exact ⟨a, c, hac, Or.inl ⟨_, _, h.1, h.2.1, h.2.2⟩⟩
  · have h := pair_post_post post a b hab pa pb
    exact ⟨a, b, hab, Or.inl ⟨_, _, h.1, h.2.1, h.2.2⟩⟩
  · have h := pair_post_post post a b hab pa pb
    exact ⟨a, b, hab, Or.inl ⟨_, _, h.1, h.2.1, h.2.2⟩⟩

/-- Exact, any set of states, holdings and profile of readings: the consistent outcomes are these and no others. One held
nationality survives alone, if its state reads its test POST or it is the only one held; or nothing survives, when every
state whose nationality is held reads PRE and sees another one. -/
theorem fix_iff (post H x : α → Bool) : Fix post H x ↔
    (∃ a, H a = true ∧ (post a = true ∨ ∀ j, j ≠ a → H j = false) ∧ x = single a) ∨
    ((∀ a, H a = true → post a = false ∧ ∃ j, j ≠ a ∧ H j = true) ∧ ∀ i, x i = false) := by
  constructor
  · rintro ⟨sub, h⟩
    by_cases e : ∃ a, x a = true
    · obtain ⟨a, ha⟩ := e
      have hH := sub a ha
      have r := (h a hH).1 ha
      have others : ∀ j, j ≠ a → x j = false := by
        intro j hj
        have := r j hj
        cases pa : post a
        · rw [pa] at this
          cases xj : x j
          · rfl
          · rw [sub j xj] at this; simp at this
        · rw [pa] at this; simpa using this
      refine .inl ⟨a, hH, ?_, ?_⟩
      · cases pa : post a
        · exact .inr fun j hj => by have := r j hj; rw [pa] at this; simpa using this
        · exact .inl rfl
      · funext i
        by_cases hi : i = a
        · subst hi; simp [single, ha]
        · simp [single, hi, others i hi]
    · have none : ∀ i, x i = false := fun i => by
        cases xi : x i
        · rfl
        · exact absurd ⟨i, xi⟩ e
      refine .inr ⟨fun a ha => ?_, none⟩
      have r : ¬ ∀ j, j ≠ a → (if post a then x j else H j) = false := fun q => by
        have := (h a ha).2 q
        rw [none a] at this; exact Bool.false_ne_true this
      cases pa : post a
      · refine ⟨rfl, Classical.byContradiction fun q => r fun j hj => ?_⟩
        rw [pa]
        cases Hj : H j
        · simp [Hj]
        · exact absurd ⟨j, hj, Hj⟩ q
      · exact absurd (fun j _ => by rw [pa]; simp [none j]) r
  · rintro (⟨a, ha, c, rfl⟩ | ⟨h, none⟩)
    · refine ⟨fun i hi => by have e : i = a := of_decide_eq_true hi; subst e; exact ha, fun i hi => ⟨fun q j hj => ?_, fun q => ?_⟩⟩
      · have e : i = a := of_decide_eq_true q
        subst e
        rcases c with c | c
        · simp [c, single, hj]
        · cases post i <;> simp [single, hj, c j hj]
      · by_cases e : i = a
        · simp [single, e]
        · have := q a (fun z => e z.symm)
          cases pi : post i <;> rw [pi] at this <;> simp [single, ha] at this
    · refine ⟨fun i hi => by rw [none i] at hi; exact absurd hi Bool.false_ne_true, fun i hi => ⟨fun q => ?_, fun q => ?_⟩⟩
      · rw [none i] at q; exact absurd q Bool.false_ne_true
      · obtain ⟨pi, j, hj, Hj⟩ := h i hi
        have := q j hj
        rw [pi] at this; simp [Hj] at this

end General

/-! ## Part 2. The five laws as enacted: exhaustive census (bit i: 0 DK, 1 NO, 2 SE, 3 IS, 4 FI). -/
namespace Nordic

def bit (m i : Nat) : Bool := (m >>> i) % 2 == 1
def others (m i : Nat) : Bool := (m &&& (31 - (1 <<< i))) != 0
/-- era = false: before 6 June 2026 (SE s.14 had no statelessness proviso); era = true: now. -/
def uncond (era : Bool) (i : Nat) : Bool := !era && i == 2
/-- o: holds a non-Nordic nationality. FI's "also has a foreign nationality" and the
savings provisos coincide here: both ask whether another nationality counts. -/
def lossCond (era : Bool) (post H x : Nat) (o : Bool) (i : Nat) : Bool :=
  uncond era i || o || (if bit post i then others x i else others H i)
def cons (era : Bool) (post H x : Nat) (o : Bool) : Bool :=
  (x &&& (31 - H)) == 0 &&
  (List.range 5).all (fun i => !bit H i || (bit x i == !lossCond era post H x o i))
def sols (era : Bool) (post H : Nat) (o : Bool) : List Nat :=
  (List.range 32).filter (fun x => cons era post H x o)
/-- Predicted outcome set: survivors are exactly the held, non-unconditional states that read
POST (or are the only Nordic nationality held); none: [0]. -/
def expect (era : Bool) (post H : Nat) (o : Bool) : List Nat :=
  if o then [0] else
  let c := (List.range 5).filter
    (fun i => bit H i && !uncond era i && (bit post i || !others H i))
  if c.isEmpty then [0] else c.map (fun i => 1 <<< i)

/-- T1. Complete characterisation, both eras, all 32 reading profiles, all 32 holdings,
with or without a non-Nordic nationality. -/
theorem census : ((List.range 2).all fun e =>
    (List.range 32).all fun post => (List.range 32).all fun H =>
      [false, true].all fun o => sols (e == 1) post H o == expect (e == 1) post H o) = true := by
  decide +kernel

def pairs : List Nat := [3, 5, 6, 9, 10, 12, 17, 18, 20, 24]

/-- T2. Today, for each of the 32 reading profiles some pair of Nordic nationalities is
indeterminate (two outcomes) or stateless. -/
theorem every_profile_fails : ((List.range 32).all fun post =>
    pairs.any fun H => let s := sols true post H false; s.length != 1 || s == [0]) = true := by
  decide +kernel

/-- T3. All POST: before 6 June 2026 the four pairs with SE had one outcome (SE lapses, the other
survives); now every one of the ten pairs has two. All PRE: every pair is stateless, both eras. -/
theorem era_change : (pairs.all fun H =>
    (sols false 31 H false).length == (if bit H 2 then 1 else 2) &&
    (sols true 31 H false).length == 2 &&
    sols false 0 H false == [0] && sols true 0 H false == [0]) = true := by
  decide +kernel

/-- Sequential semantics: authorities record the lapses one at a time in some order, each test
reading the status as it then stands (POST) or as it was before the birthday (PRE). -/
def run (era : Bool) (post H : Nat) (o : Bool) (order : List Nat) : Nat :=
  order.foldl (fun x i => if bit x i && lossCond era post H x o i then x - (1 <<< i) else x) H

def perms : List Nat → List (List Nat)
  | [] => [[]]
  | a :: l => (perms l).flatMap
      (fun p => (List.range (p.length + 1)).map (fun k => p.take k ++ a :: p.drop k))

def lastHeld (H : Nat) (order : List Nat) : Nat :=
  (order.filter (fun i => bit H i)).getLast?.getD 0

/-- T4. All POST, today, no other nationality: for every holding and every one of the 120
orders, exactly the LAST-recorded Nordic nationality survives; so the set of fixed points is
exactly the set of outcomes reachable by some order, and which one obtains is decided by the
order of recording alone. -/
theorem order_decides : ((List.range 32).all fun H => H == 0 ||
    ((perms [0, 1, 2, 3, 4]).all fun p => run true 31 H false p == 1 <<< lastHeld H p) &&
    (sols true 31 H false).all (fun x =>
      (perms [0, 1, 2, 3, 4]).any fun p => run true 31 H false p == x)) = true := by
  decide +kernel

end Nordic

#print axioms no_uniform_reading
#print axioms fix_iff
#print axioms Nordic.census
#print axioms Nordic.order_decides
