/-
EXPLORE-D card 01. Companies Act 2006 (UK), s.1159(1)-(2), Schedule 6 paras 8-10.
Fixed points of the definitions of "subsidiary" and "wholly-owned subsidiary".
Core Lean 4 only.
-/
set_option linter.unusedVariables false
namespace Cases.HoldingGroups

section General
variable {E : Type} (isCo : E → Prop) (mem : E → E → Prop) (P : E)

/-- s.1159(2) read as an operator for holding company `P`. `mem U X`: X is a member of U.
Given a candidate set `S` of P's wholly-owned subsidiaries, `F S U` says that U is a company
other than P and every member of U other than P is in `S`. -/
def F (S : E → Prop) (U : E) : Prop :=
  isCo U ∧ U ≠ P ∧ ∀ X, mem U X → X ≠ P → S X

theorem F_mono {S T : E → Prop} (h : ∀ x, S x → T x) (x : E) :
    F isCo mem P S x → F isCo mem P T x := fun ⟨hc, hn, hm⟩ =>
  ⟨hc, hn, fun X hX hne => h X (hm X hX hne)⟩

def IsFix (S : E → Prop) : Prop := ∀ x, F isCo mem P S x ↔ S x

/-- least fixed point (Knaster–Tarski) -/
def lfp (x : E) : Prop := ∀ S : E → Prop, (∀ y, F isCo mem P S y → S y) → S x
/-- greatest fixed point (Knaster–Tarski) -/
def gfp (x : E) : Prop := ∃ S : E → Prop, (∀ y, S y → F isCo mem P S y) ∧ S x

theorem lfp_fix : IsFix isCo mem P (lfp isCo mem P) := by
  have h1 : ∀ x, F isCo mem P (lfp isCo mem P) x → lfp isCo mem P x := by
    intro x hx S hS
    exact hS x (F_mono isCo mem P (fun y hy => hy S hS) x hx)
  intro x
  exact ⟨h1 x, fun hx => hx (F isCo mem P (lfp isCo mem P))
    (fun y hy => F_mono isCo mem P h1 y hy)⟩

theorem gfp_fix : IsFix isCo mem P (gfp isCo mem P) := by
  have h1 : ∀ x, gfp isCo mem P x → F isCo mem P (gfp isCo mem P) x := by
    intro x ⟨S, hS, hx⟩
    exact F_mono isCo mem P (fun y hy => ⟨S, hS, hy⟩) x (hS x hx)
  intro x
  exact ⟨fun hx => ⟨F isCo mem P (gfp isCo mem P),
    fun y hy => F_mono isCo mem P h1 y hy, hx⟩, h1 x⟩

/-- Only one half of the fixed-point equation is used; for the greatest fixed point see `closed_gfp`. -/
theorem lfp_least_pre (S : E → Prop) (hS : ∀ y, F isCo mem P S y → S y) :
    ∀ x, lfp isCo mem P x → S x := fun _ hx => hx S hS

theorem lfp_least (S : E → Prop) (hS : IsFix isCo mem P S) :
    ∀ x, lfp isCo mem P x → S x := fun x hx => hx S (fun y hy => (hS y).1 hy)

theorem gfp_greatest (S : E → Prop) (hS : IsFix isCo mem P S) :
    ∀ x, S x → gfp isCo mem P x := fun x hx => ⟨S, fun y hy => (hS y).2 hy, hx⟩

/-- The inductive ("grounded") reading: every chain of members ends at P in finitely many steps. -/
inductive Grounded : E → Prop
  | mk (U : E) : isCo U → U ≠ P → (∀ X, mem U X → X ≠ P → Grounded X) → Grounded U

theorem lfp_iff_grounded (x : E) : lfp isCo mem P x ↔ Grounded isCo mem P x := by
  constructor
  · intro hx
    exact hx (Grounded isCo mem P) (fun y ⟨hc, hn, hm⟩ => Grounded.mk y hc hn hm)
  · intro hx
    induction hx with
    | mk U hc hn _ ih => exact ((lfp_fix isCo mem P) U).1 ⟨hc, hn, ih⟩

/-- Companies that support each other in a cycle avoiding P are never in the least fixed point. -/
theorem cyclic_not_lfp (R : E → Prop) (hR : ∀ V, R V → ∃ W, R W ∧ mem V W ∧ W ≠ P) :
    ∀ x, lfp isCo mem P x → ¬ R x := by
  intro x hx
  have hg := (lfp_iff_grounded isCo mem P x).1 hx
  clear hx
  induction hg with
  | mk U _ _ _ ih =>
    intro hU
    obtain ⟨W, hW, hm, hne⟩ := hR U hU
    exact ih W hm hne hW

/-- A set of companies closed under "members other than P" lies in the greatest fixed point. -/
theorem closed_gfp (R : E → Prop) (hR : ∀ V, R V → F isCo mem P R V) :
    ∀ x, R x → gfp isCo mem P x := fun x hx => ⟨R, hR, hx⟩

/-- Reachability along members, never passing through P. -/
inductive Reach (U : E) : E → Prop
  | refl : Reach U U
  | step {X Y : E} : Reach U X → X ≠ P → mem X Y → Reach U Y

theorem reach_cons {V X Y : E} (hV : V ≠ P) (hm : mem V X) (h : Reach mem P X Y) :
    Reach mem P V Y := by
  induction h with
  | refl => exact Reach.step Reach.refl hV hm
  | step _ hne hmm ih => exact Reach.step ih hne hmm

/-- Exact description of the greatest fixed point: U is a wholly-owned subsidiary of P on the
co-inductive reading iff every entity reachable from U through members, without passing
through P, is a company. -/
theorem gfp_iff (U : E) :
    gfp isCo mem P U ↔ (U ≠ P ∧ ∀ X, Reach mem P U X → X ≠ P → isCo X) := by
  constructor
  · intro hU
    have hFU := ((gfp_fix isCo mem P) U).2 hU
    refine ⟨hFU.2.1, ?_⟩
    have key : ∀ X, Reach mem P U X → X ≠ P → gfp isCo mem P X := by
      intro X hX
      induction hX with
      | refl => exact fun _ => hU
      | step _ hne hm ih =>
        intro hY
        exact (((gfp_fix isCo mem P) _).2 (ih hne)).2.2 _ hm hY
    intro X hX hne
    exact (((gfp_fix isCo mem P) X).2 (key X hX hne)).1
  · intro ⟨hne, hall⟩
    let T : E → Prop := fun V => V ≠ P ∧ ∀ X, Reach mem P V X → X ≠ P → isCo X
    have hT : ∀ V, T V → F isCo mem P T V := by
      intro V ⟨hV, hVall⟩
      refine ⟨hVall V Reach.refl hV, hV, fun X hm hX => ⟨hX, fun Y hY hYP => ?_⟩⟩
      exact hVall Y (reach_cons mem P hV hm hY) hYP
    exact ⟨T, hT, hne, hall⟩

/-- Exact condition for the words to fix a single meaning (any ownership structure, no finiteness
needed): s.1159(2) has exactly one fixed point for P iff no nonempty set of companies, all inside
the co-inductive extension, supports itself through holdings in one another (avoiding P). -/
theorem unique_iff :
    (∀ x, lfp isCo mem P x ↔ gfp isCo mem P x) ↔
      ¬ ∃ R : E → Prop, (∃ x, R x) ∧ (∀ V, R V → gfp isCo mem P V) ∧
        (∀ V, R V → ∃ W, R W ∧ mem V W ∧ W ≠ P) := by
  constructor
  · intro h ⟨R, ⟨x, hx⟩, hRg, hRc⟩
    exact cyclic_not_lfp isCo mem P R hRc x ((h x).2 (hRg x hx)) hx
  · intro hno x
    refine ⟨fun hx => gfp_greatest isCo mem P _ (lfp_fix isCo mem P) x hx, fun hx => ?_⟩
    refine Classical.byContradiction fun hnl => hno ⟨fun V => gfp isCo mem P V ∧ ¬ lfp isCo mem P V,
      ⟨x, hx, hnl⟩, fun V h => h.1, ?_⟩
    intro V ⟨hg, hnlV⟩
    have hF := ((gfp_fix isCo mem P) V).2 hg
    refine Classical.byContradiction fun hnone => hnlV (((lfp_fix isCo mem P) V).1
      ⟨hF.1, hF.2.1, fun X hm hne => Classical.byContradiction fun hl => hnone ⟨X, ⟨hF.2.2 X hm hne, hl⟩, hm, hne⟩⟩)

end General

/-- Theorem 1 (cross-held group, any universe). P's group: companies A and B; every member of A
is P or B, every member of B is P or A, and A and B hold shares in each other. Then A and B are
wholly-owned subsidiaries of P on the co-inductive reading and are not on the inductive reading. -/
theorem cross_held_pair {E : Type} (isCo : E → Prop) (mem : E → E → Prop) (P A B : E)
    (hA : isCo A) (hB : isCo B) (hAP : A ≠ P) (hBP : B ≠ P)
    (mA : ∀ X, mem A X → X = P ∨ X = B) (mB : ∀ X, mem B X → X = P ∨ X = A)
    (hAB : mem A B) (hBA : mem B A) :
    (gfp isCo mem P A ∧ gfp isCo mem P B) ∧ (¬ lfp isCo mem P A ∧ ¬ lfp isCo mem P B) := by
  let R : E → Prop := fun x => x = A ∨ x = B
  have hR : ∀ V, R V → F isCo mem P R V := by
    intro V hV
    rcases hV with rfl | rfl
    · exact ⟨hA, hAP, fun X hm hX => (mA X hm).elim (fun h => absurd h hX) Or.inr⟩
    · exact ⟨hB, hBP, fun X hm hX => (mB X hm).elim (fun h => absurd h hX) Or.inl⟩
  have hcyc : ∀ V, R V → ∃ W, R W ∧ mem V W ∧ W ≠ P := by
    intro V hV
    rcases hV with rfl | rfl
    · exact ⟨B, Or.inr rfl, hAB, hBP⟩
    · exact ⟨A, Or.inl rfl, hBA, hAP⟩
  exact ⟨⟨closed_gfp isCo mem P R hR A (Or.inl rfl), closed_gfp isCo mem P R hR B (Or.inr rfl)⟩,
    ⟨fun h => cyclic_not_lfp isCo mem P R hcyc A h (Or.inl rfl),
     fun h => cyclic_not_lfp isCo mem P R hcyc B h (Or.inr rfl)⟩⟩

/-- Theorem 2 (self-held ring, any universe, any P). Three companies X, Y, Z, each with no
members except the other two. For EVERY entity P outside the ring, X is a wholly-owned
subsidiary of P on the co-inductive reading, and of no P on the inductive reading. -/
theorem ring_belongs_to_everyone {E : Type} (isCo : E → Prop) (mem : E → E → Prop)
    (X Y Z : E) (hX : isCo X) (hY : isCo Y) (hZ : isCo Z)
    (mX : ∀ W, mem X W → W = Y ∨ W = Z) (mY : ∀ W, mem Y W → W = X ∨ W = Z)
    (mZ : ∀ W, mem Z W → W = X ∨ W = Y) (hXY : mem X Y) (hYZ : mem Y Z) (hZX : mem Z X) :
    ∀ P : E, P ≠ X → P ≠ Y → P ≠ Z → gfp isCo mem P X ∧ ¬ lfp isCo mem P X := by
  intro P hPX hPY hPZ
  let R : E → Prop := fun w => w = X ∨ w = Y ∨ w = Z
  have hR : ∀ V, R V → F isCo mem P R V := by
    intro V hV
    rcases hV with rfl | rfl | rfl
    · exact ⟨hX, fun h => hPX h.symm, fun W hm _ => (mX W hm).elim (fun h => Or.inr (Or.inl h))
        (fun h => Or.inr (Or.inr h))⟩
    · exact ⟨hY, fun h => hPY h.symm, fun W hm _ => (mY W hm).elim Or.inl
        (fun h => Or.inr (Or.inr h))⟩
    · exact ⟨hZ, fun h => hPZ h.symm, fun W hm _ => (mZ W hm).elim Or.inl
        (fun h => Or.inr (Or.inl h))⟩
  have hcyc : ∀ V, R V → ∃ W, R W ∧ mem V W ∧ W ≠ P := by
    intro V hV
    rcases hV with rfl | rfl | rfl
    · exact ⟨Y, Or.inr (Or.inl rfl), hXY, fun h => hPY h.symm⟩
    · exact ⟨Z, Or.inr (Or.inr rfl), hYZ, fun h => hPZ h.symm⟩
    · exact ⟨X, Or.inl rfl, hZX, fun h => hPX h.symm⟩
  exact ⟨closed_gfp isCo mem P R hR X (Or.inl rfl),
    fun h => cyclic_not_lfp isCo mem P R hcyc X h (Or.inl rfl)⟩

/-! ### s.1159(1) with Sch. 6 paras 8-10 on the cross-held group (percentages).
Entities 0 = P, 1 = A, 2 = B. `pct p U X` = percentage of U's voting rights held by X.
P holds p% of A and of B; A holds (100-p)% of B; B holds (100-p)% of A.
A relation R is a 9-bit mask: bit (3*U+H) set iff U is a subsidiary of H.
Clause (a) with para 8 (rights of subsidiaries attributed to the holding company, para 10
making it apply through chains, which the transitive clause also covers) and para 9 (voting
rights in U reduced by rights held by U itself, including those attributed to it), plus the
closing "subsidiary of a subsidiary" clause. Clauses (b), (c): no board or agreement rights. -/

def pct (p U X : Nat) : Nat :=
  if U = 1 ∧ X = 0 then p else if U = 1 ∧ X = 2 then 100 - p
  else if U = 2 ∧ X = 0 then p else if U = 2 ∧ X = 1 then 100 - p else 0

def bit (m U H : Nat) : Bool := (m >>> (3 * U + H)) % 2 == 1

def votesFor (p m H U : Nat) : Nat :=
  [0, 1, 2].foldl (fun acc X => if X = H ∨ bit m X H then acc + pct p U X else acc) 0

def ownRights (p m U : Nat) : Nat :=
  [0, 1, 2].foldl (fun acc X => if X = U ∨ bit m X U then acc + pct p U X else acc) 0

def subStep (p m U H : Nat) : Bool :=
  U != H && (decide (2 * votesFor p m H U > 100 - ownRights p m U) ||
    [0, 1, 2].any (fun M => bit m U M && bit m M H))

def stepMask (p m : Nat) : Nat :=
  [0, 1, 2].foldl (fun acc U => [0, 1, 2].foldl
    (fun acc2 H => if subStep p m U H then acc2 + 2 ^ (3 * U + H) else acc2) acc) 0

/-- {A sub of P, B sub of P} : bits 3 and 6 -/
def rel0 : Nat := 2 ^ 3 + 2 ^ 6
/-- every ordered pair of distinct entities -/
def total : Nat := 2 ^ 1 + 2 ^ 2 + 2 ^ 3 + 2 ^ 5 + 2 ^ 6 + 2 ^ 7

/-- P reaches a majority in A and in B by its own shares alone, whatever else is a subsidiary of what. -/
theorem direct_any (p m U : Nat) (h50 : 50 < p) (hU : U = 1 ∨ U = 2) : subStep p m U 0 = true := by
  have v : p ≤ votesFor p m 0 U := by
    rcases hU with rfl | rfl <;> simp [votesFor, pct] <;> split <;> omega
  have : 2 * votesFor p m 0 U > 100 - ownRights p m U := by omega
  rcases hU with rfl | rfl <;> simp [subStep, this]

theorem direct (p m U : Nat) (h50 : 50 < p) (_hp : p < 100) (hU : U = 1 ∨ U = 2) : subStep p m U 0 = true :=
  direct_any p m U h50 hU

/-- Bits 3 and 6 of a 9-bit mask built from nine answers of which those two are yes. -/
theorem mask_rel0 (f : Nat → Nat → Bool) (h1 : f 1 0 = true) (h2 : f 2 0 = true) :
    [0, 1, 2].foldl (fun acc U => [0, 1, 2].foldl
      (fun acc2 H => if f U H then acc2 + 2 ^ (3 * U + H) else acc2) acc) 0 &&& rel0 = rel0 := by
  simp only [List.foldl, h1, h2, ite_true]
  generalize f 0 0 = a; generalize f 0 1 = b; generalize f 0 2 = c; generalize f 1 1 = d
  generalize f 1 2 = e; generalize f 2 1 = g; generalize f 2 2 = k
  revert a b c d e g k; decide

/-- A mask is determined by its nine answers. -/
theorem mask_congr (f g : Nat → Nat → Bool) (h : ∀ U ∈ [0, 1, 2], ∀ H ∈ [0, 1, 2], f U H = g U H) :
    [0, 1, 2].foldl (fun acc U => [0, 1, 2].foldl
      (fun acc2 H => if f U H then acc2 + 2 ^ (3 * U + H) else acc2) acc) 0 =
    [0, 1, 2].foldl (fun acc U => [0, 1, 2].foldl
      (fun acc2 H => if g U H then acc2 + 2 ^ (3 * U + H) else acc2) acc) 0 := by
  simp only [List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true] at h
  obtain ⟨⟨a, b, c⟩, ⟨d, e, k⟩, l, m, n⟩ := h
  simp only [List.foldl, a, b, c, d, e, k, l, m, n]

/-- Exact: for every p with 50 < p, and for no other: (i) rel0 is a fixed point; (ii) every relation's image
contains rel0, so every fixed point contains rel0; hence rel0 is the least fixed point:
A and B are subsidiaries of P only, neither of the other (s.136 does not bite).
(iii) the total relation is also a fixed point: on the co-inductive reading every company is a
subsidiary of every other, so the cross-holdings would fall under s.136. -/
theorem sub_fixpoints_iff (p : Nat) :
    (stepMask p rel0 = rel0 ∧ (∀ m, stepMask p m &&& rel0 = rel0) ∧ stepMask p total = total) ↔ 50 < p := by
  constructor
  · rintro ⟨_, h, _⟩
    have low : ∀ q, q < 51 → stepMask q 0 &&& rel0 ≠ rel0 := by decide +kernel
    exact Nat.lt_of_not_le fun hle => low p (by omega) (h 0)
  intro h50
  refine ⟨?_, fun m => mask_rel0 _ (direct_any p m 1 h50 (.inl rfl)) (direct_any p m 2 h50 (.inr rfl)), ?_⟩
  · refine (mask_congr (subStep p rel0) (bit rel0) ?_).trans (by decide)
    simp only [List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
    simp [subStep, votesFor, ownRights, bit, rel0, pct]
    omega
  · refine (mask_congr (subStep p total) (bit total) ?_).trans (by decide)
    simp only [List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
    simp [subStep, votesFor, ownRights, bit, total, pct]

theorem sub_fixpoints :
    ∀ p, p < 100 → 50 < p →
      stepMask p rel0 = rel0 ∧ (∀ m, m < 512 → stepMask p m &&& rel0 = rel0) ∧
      stepMask p total = total := fun p _ h50 =>
  let ⟨a, b, c⟩ := (sub_fixpoints_iff p).2 h50
  ⟨a, fun m _ => b m, c⟩

/-- The same as one check over all percentages. -/
def checkP (p : Nat) : Bool :=
  stepMask p rel0 == rel0 && (List.range 512).all (fun m => stepMask p m &&& rel0 == rel0) &&
    stepMask p total == total
def allOK : Bool := (List.range 100).all (fun p => !(decide (50 < p)) || checkP p)
theorem allOK_true : allOK = true := by
  refine List.all_eq_true.2 fun p hp => ?_
  by_cases h50 : 50 < p
  · obtain ⟨a, b, c⟩ := sub_fixpoints p (List.mem_range.1 hp) h50
    have : (List.range 512).all (fun m => stepMask p m &&& rel0 == rel0) = true :=
      List.all_eq_true.2 fun m hm => beq_iff_eq.2 (b m (List.mem_range.1 hm))
    simp only [checkP, a, c, this, beq_self_eq_true, Bool.and_self, Bool.or_true]
  · simp [h50]

/-- Control: at 50 per cent P has no majority of its own and no company is a subsidiary of another. -/
theorem half_control : stepMask 50 0 = 0 := by decide

end Cases.HoldingGroups
