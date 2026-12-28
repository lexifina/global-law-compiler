import Lean.Elab.SyntheticMVars
import NatCore
/-! # Data literals and a cheap kernel checker (FX-L3, 17 Dec 2026)

The national data files (up to 3 MB of literals) exceeded the 300 s / 8 GB compile limits. Two causes, two remedies:

1. `data% [e₀, …, eₙ]` is the list literal `[e₀, …, eₙ]` built directly: the same `List.cons` spine and the same
   `let` split as core's `[…]` / `%[…|…]` expansion, every element elaborated against the element type (numerals,
   negated numerals and tuples through the ordinary elaborator, each distinct one once). Core elaborates every
   `List.cons` of a literal through the general application elaborator. Only for definitions of extracted data.
2. `filter_bad_of`: a chunk `L.filter bad = E` from one kernel evaluation of `eqLLZ (filtK L) E`, where `filtK`
   filters by `badK`, proved equal to `bad` for every input (`badK_eq`): the same three tests (jump, descent,
   duplicate) on integer constructors and `Nat` literals, with `List.rec` instead of `brecOn`, and the duplicate
   test in one pass over bit masks instead of `dupTest`'s quadratic membership tests; `filter_badD_of` does the
   same for calendar chunks with `badDK` (= `badD`, `badDK_eq`). Nothing about `bad`, `badD`, `Clean`, `greg`
   or any national statement changes.
3. `jump_defect`, `repeat_defect`: a defect theorem (a jump, or a number written twice in a row) from one kernel
   evaluation of `adjK jmpZ` / `pairK`, instead of a witness checked by the elaborator. -/
set_option Elab.async false

namespace National.Data
open Lean Elab Term Meta

syntax (name := dataLit) "data% " term:max : term

private def listElem? (ty : Expr) : MetaM (Option Expr) := do
  let ty ← whnfR (← instantiateMVars ty)
  return if ty.isAppOfArity ``List 1 then some ty.appArg! else none

private def prodArgs? (ty : Expr) : MetaM (Option (Expr × Expr)) := do
  let ty ← whnfR (← instantiateMVars ty)
  return if ty.isAppOfArity ``Prod 2 then some (ty.appFn!.appArg!, ty.appArg!) else none

abbrev Cache := IO.Ref (Std.HashMap (Expr × String) Expr)

/-- A numeral of type `Int` or `Nat`: the term the numeral elaborator builds (`@OfNat.ofNat Int (nat_lit n)
(@instOfNat (nat_lit n))`, `@OfNat.ofNat Nat (nat_lit n) (instOfNatNat (nat_lit n))`), without instance search. -/
private def numFast? (α : Expr) (n : Nat) : Option Expr :=
  if α.isConstOf ``Int then
    some (mkApp3 (mkConst ``OfNat.ofNat [levelZero]) α (mkRawNatLit n) (mkApp (mkConst ``instOfNat) (mkRawNatLit n)))
  else if α.isConstOf ``Nat then
    some (mkApp3 (mkConst ``OfNat.ofNat [levelZero]) α (mkRawNatLit n) (mkApp (mkConst ``instOfNatNat) (mkRawNatLit n)))
  else none

/-- An element through the ordinary elaborator, once per distinct (type, text). -/
private def elabPlain (cache : Cache) (s : Syntax) (α : Expr) : TermElabM Expr := do
  if let some n := s.isNatLit? then
    if let some e := numFast? α n then return e
  let key := (α, match s.isNatLit? with | some n => toString n | none => s.reprint.getD "")
  if let some e := (← cache.get).get? key then return e
  let e ← elabTermEnsuringType s α
  synthesizeSyntheticMVarsNoPostponing
  let e ← instantiateMVars e
  if e.hasMVar then throwErrorAt s "data%: element did not elaborate to a closed term"
  cache.modify (·.insert key e)
  return e

mutual
/-- An element against `α`; `β?` is `some β` when `α` is `List β`, `isProd` when `α` is a product. -/
private partial def elabElem (cache : Cache) (s : Syntax) (α : Expr) (β? : Option Expr) (isProd : Bool) :
    TermElabM Expr := do
  if let some β := β? then
    if s.getKind == ``«term[_]» then return ← elabListLit cache s β
  if isProd && s.getKind == ``Lean.Parser.Term.tuple && s[1].getNumArgs == 3 then
    return ← elabTuple cache (#[s[1][0]] ++ s[1][2].getSepArgs) α
  elabPlain cache s α

/-- `(t₀, t₁, …)` against `β × γ`: `Prod.mk t₀ (t₁, …)`, as the tuple notation expands. -/
private partial def elabTuple (cache : Cache) (ts : Array Syntax) (α : Expr) : TermElabM Expr := do
  if ts.size == 1 then return ← elabElem cache ts[0]! α (← listElem? α) (← prodArgs? α).isSome
  let some (β, γ) ← prodArgs? α | throwErrorAt ts[0]! "data%: tuple against a non-product type{indentExpr α}"
  let a ← elabElem cache ts[0]! β (← listElem? β) (← prodArgs? β).isSome
  let b ← elabTuple cache (ts.extract 1 ts.size) γ
  return mkApp4 (mkConst ``Prod.mk [← getDecLevel β, ← getDecLevel γ]) β γ a b

/-- `[x₀, …, xₙ₋₁] : List α`: `List.cons` chain for at most 32 elements, else core's binary `let` split
`let y := %[x[m:] | k]; %[x[:m] | y]`. As in core, a `let` value is elaborated without an expected type, so the
element type inside it is `α` with its head unfolded (`Date` becomes `Nat × Nat × Nat`); the terms are then the
ones core builds. -/
private partial def elabListLit (cache : Cache) (s : Syntax) (α : Expr) : TermElabM Expr := do
  let elems := s[1].getSepArgs
  let β? ← listElem? α
  let isProd := (← prodArgs? α).isSome
  let xs ← elems.mapM (elabElem cache · α β? isProd)
  let u ← getDecLevel α
  let α' ← whnfR α
  let cons := fun (a x t : Expr) => mkApp3 (mkConst ``List.cons [u]) a x t
  let tailOr := fun (a : Expr) (k : Option Expr) => k.getD (mkApp (mkConst ``List.nil [u]) a)
  let rec split (ys : Array Expr) (k : Option Expr) (a : Expr) : TermElabM Expr := do
    if ys.size < 8 then return ys.foldr (cons a) (tailOr a k)
    let m := ys.size / 2
    let tail ← split (ys.extract m ys.size) k α'
    withLetDecl `y (mkApp (mkConst ``List [u]) α') tail fun y => do
      mkLetFVars #[y] (← split (ys.extract 0 m) (some y) a)
  if elems.size ≤ 32 then return xs.foldr (cons α) (tailOr α none)
  split xs none α
end

/-- Core's own expansion of `[x₀, …]` (`List.cons` chain up to 32 elements, else `%[… | List.nil]`). -/
private def coreExpand (s : Syntax) : MacroM Term := do
  let elems : Array Term := s[1].getSepArgs.map (⟨·⟩)
  if elems.size ≤ 32 then elems.foldrM (fun x acc => `(List.cons $x $acc)) (← `(List.nil))
  else `(%[ $elems,* | List.nil ])

@[term_elab dataLit] def elabDataLit : TermElab := fun stx expectedType? => do
  unless stx[1].getKind == ``«term[_]» do throwErrorAt stx[1] "data%: expected a list literal"
  tryPostponeIfNoneOrMVar expectedType?
  let α? ← match expectedType? with
    | some ty => do
      match ← listElem? ty with
      | some α => pure (if (← instantiateMVars α).hasMVar then none else some α)
      | none => pure none
    | none => pure none
  match α? with
  | some α =>
    let cache ← IO.mkRef {}
    elabListLit cache stx[1] α
  | none => elabTerm (← liftMacroM (coreExpand stx[1])) expectedType?

/-- With `open scoped National.Data`, every list literal `[…]` of the file is elaborated by `data%` (core's own
expansion when its element type is not known), so data in statements elaborates to the same terms, faster. -/
scoped macro_rules
  | `([ $elems,* ]) => `(data% [ $elems,* ])

end National.Data

namespace National
open Juris

/-- `decide (a = b)` on integers, by constructors (the kernel then meets `Nat.beq` on literals). -/
def eqZ : Int → Int → Bool
  | .ofNat a, .ofNat b => Nat.beq a b
  | .negSucc a, .negSucc b => Nat.beq a b
  | _, _ => false

/-- `leZ b a = decide (b ≤ a)`. -/
def leZ : Int → Int → Bool
  | .ofNat b, .ofNat a => Nat.ble b a
  | .negSucc _, .ofNat _ => true
  | .ofNat _, .negSucc _ => false
  | .negSucc b, .negSucc a => Nat.ble a b

/-- `jmpZ a b = decide (b > a + 1)`. -/
def jmpZ : Int → Int → Bool
  | .ofNat a, .ofNat b => Nat.blt (a + 1) b
  | .ofNat _, .negSucc _ => false
  | .negSucc a, .ofNat b => Nat.blt 0 (a + b)
  | .negSucc a, .negSucc b => Nat.blt (b + 1) a

theorem eqZ_eq (a b : Int) : eqZ a b = decide (a = b) := by
  cases a <;> cases b <;> rw [Bool.eq_iff_iff] <;>
    simp only [eqZ, Nat.beq_eq, decide_eq_true_eq, Int.negSucc_eq, Int.ofNat_eq_natCast, Bool.false_eq_true, false_iff] <;> omega

theorem leZ_eq (a b : Int) : leZ b a = decide (b ≤ a) := by
  cases a <;> cases b <;> rw [Bool.eq_iff_iff] <;>
    simp only [leZ, Nat.ble_eq, decide_eq_true_eq, Int.negSucc_eq, Int.ofNat_eq_natCast, Bool.false_eq_true, false_iff, true_iff] <;> omega

theorem jmpZ_eq (a b : Int) : jmpZ a b = decide (b > a + 1) := by
  cases a <;> cases b <;> rw [Bool.eq_iff_iff] <;>
    simp only [jmpZ, Nat.blt_eq, decide_eq_true_eq, Int.negSucc_eq, Int.ofNat_eq_natCast, Bool.false_eq_true, false_iff] <;> omega

/-- `adj p (a :: t)`, through `List.rec` (no `brecOn` tuples when the kernel evaluates it). -/
noncomputable def adjFrom (p : Int → Int → Bool) (a : Int) (t : List Int) : Bool :=
  List.rec (motive := fun _ => Int → Bool) (fun _ => false) (fun b _ ih a => p a b || ih b) t a

theorem adjFrom_eq (p : Int → Int → Bool) (t : List Int) : ∀ a, adjFrom p a t = adj p (a :: t) := by
  induction t with
  | nil => intro a; rfl
  | cons b t ih => intro a; show (p a b || adjFrom p b t) = adj p (a :: b :: t); rw [ih]; rfl

noncomputable def adjK (p : Int → Int → Bool) : List Int → Bool
  | [] => false
  | a :: t => adjFrom p a t

theorem adjK_eq (p : Int → Int → Bool) (xs : List Int) : adjK p xs = adj p xs := by
  cases xs with
  | nil => rfl
  | cons a t => exact adjFrom_eq p t a

/-- Membership in two bit masks (non-negative / negative integers). -/
def memM (p q : Nat) : Int → Bool
  | .ofNat n => p.testBit n
  | .negSucc n => q.testBit n
def addP (p : Nat) : Int → Nat
  | .ofNat n => p ||| 1 <<< n
  | .negSucc _ => p
def addQ (q : Nat) : Int → Nat
  | .ofNat _ => q
  | .negSucc n => q ||| 1 <<< n

theorem memM_add (p q : Nat) (x y : Int) : memM (addP p x) (addQ q x) y = (memM p q y || decide (y = x)) := by
  cases x <;> cases y <;>
    simp [memM, addP, addQ, Nat.testBit_or, Nat.one_shiftLeft, Nat.testBit_two_pow, eq_comm, Int.natCast_inj]

theorem memM_zero (y : Int) : memM 0 0 y = false := by
  cases y <;> simp [memM, Nat.zero_testBit]

/-- Linear duplicate test: one pass, the numbers seen so far as bits of two masks. -/
noncomputable def dupFrom (t : List Int) : Nat → Nat → Bool :=
  List.rec (motive := fun _ => Nat → Nat → Bool) (fun _ _ => false)
    (fun x _ ih p q => memM p q x || ih (addP p x) (addQ q x)) t

theorem dupFrom_iff (t : List Int) : ∀ p q, dupFrom t p q = true ↔ (∃ x ∈ t, memM p q x = true) ∨ ¬ t.Nodup := by
  induction t with
  | nil => intro p q; simp [dupFrom]
  | cons x t ih =>
    intro p q
    show (memM p q x || dupFrom t (addP p x) (addQ q x)) = true ↔ _
    rw [Bool.or_eq_true, ih]
    simp only [memM_add, Bool.or_eq_true, decide_eq_true_eq, List.mem_cons, List.nodup_cons]
    constructor
    · rintro (h | ⟨y, hy, h | rfl⟩ | h)
      · exact Or.inl ⟨x, Or.inl rfl, h⟩
      · exact Or.inl ⟨y, Or.inr hy, h⟩
      · exact Or.inr (fun h' => h'.1 hy)
      · exact Or.inr (fun h' => h h'.2)
    · rintro (⟨y, rfl | hy, h⟩ | h)
      · exact Or.inl h
      · exact Or.inr (Or.inl ⟨y, hy, Or.inl h⟩)
      · by_cases hx : x ∈ t
        · exact Or.inr (Or.inl ⟨x, hx, Or.inr rfl⟩)
        · exact Or.inr (Or.inr (fun hn => h ⟨hx, hn⟩))

noncomputable def dupK (xs : List Int) : Bool := dupFrom xs 0 0

theorem dupK_eq (xs : List Int) : dupK xs = dupTest xs := by
  rw [Bool.eq_iff_iff, dupK, dupFrom_iff, duplicate_spec]
  simp [memM_zero]

/-- `bad`, with the same three tests evaluated cheaply by the kernel. -/
noncomputable def badK (xs : List Int) : Bool := adjK jmpZ xs || (adjK (fun a b => leZ b a) xs && dupK xs)

theorem badK_eq (xs : List Int) : badK xs = bad xs := by
  have hj : jmpZ = fun a b => decide (b > a + 1) := by funext a b; exact jmpZ_eq a b
  have hd : (fun a b => leZ b a) = fun a b => decide (b ≤ a) := by funext a b; exact leZ_eq a b
  simp only [badK, bad, jumps, desc, adjK_eq, dupK_eq, hj, hd]

/-- Equality of integer lists, by `List.rec`. -/
noncomputable def eqLZ (a : List Int) : List Int → Bool :=
  List.rec (motive := fun _ => List Int → Bool) (fun b => List.casesOn (motive := fun _ => Bool) b true (fun _ _ => false))
    (fun x _ ih b => List.casesOn (motive := fun _ => Bool) b false (fun y t => eqZ x y && ih t)) a

theorem eqLZ_eq (a : List Int) : ∀ b, eqLZ a b = true → a = b := by
  induction a with
  | nil => intro b h; cases b with | nil => rfl | cons _ _ => exact absurd (show false = true from h) (by decide)
  | cons x a ih =>
    intro b h
    cases b with
    | nil => exact absurd (show false = true from h) (by decide)
    | cons y t =>
      have h' : (eqZ x y && eqLZ a t) = true := h
      rw [Bool.and_eq_true, eqZ_eq, decide_eq_true_eq] at h'
      rw [h'.1, ih t h'.2]

/-- Equality of lists of integer lists, by `List.rec`. -/
noncomputable def eqLLZ (a : List (List Int)) : List (List Int) → Bool :=
  List.rec (motive := fun _ => List (List Int) → Bool) (fun b => List.casesOn (motive := fun _ => Bool) b true (fun _ _ => false))
    (fun x _ ih b => List.casesOn (motive := fun _ => Bool) b false (fun y t => eqLZ x y && ih t)) a

theorem eqLLZ_eq (a : List (List Int)) : ∀ b, eqLLZ a b = true → a = b := by
  induction a with
  | nil => intro b h; cases b with | nil => rfl | cons _ _ => exact absurd (show false = true from h) (by decide)
  | cons x a ih =>
    intro b h
    cases b with
    | nil => exact absurd (show false = true from h) (by decide)
    | cons y t =>
      have h' : (eqLZ x y && eqLLZ a t) = true := h
      rw [Bool.and_eq_true] at h'
      rw [eqLZ_eq x y h'.1, ih t h'.2]

/-- `L.filter badK`, by `List.rec`. -/
noncomputable def filtK (L : List (List Int)) : List (List Int) :=
  List.rec (motive := fun _ => List (List Int)) [] (fun x _ ih => cond (badK x) (x :: ih) ih) L

theorem filtK_eq (L : List (List Int)) : filtK L = L.filter bad := by
  induction L with
  | nil => rfl
  | cons x L ih =>
    show cond (badK x) (x :: filtK L) (filtK L) = _
    rw [ih, List.filter_cons, badK_eq]
    cases bad x <;> rfl

/-- A chunk of a national theorem from one kernel evaluation of the cheap checker. -/
theorem filter_bad_of (L E : List (List Int)) (h : eqLLZ (filtK L) E = true) : L.filter bad = E := by
  rw [← filtK_eq]; exact eqLLZ_eq _ _ h

/-- `monthDays` on `Nat` literals with `Bool` tests. -/
def mdK (y m : Nat) : Nat :=
  cond (Nat.beq m 2) (cond (Nat.beq (y % 400) 0 || (Nat.beq (y % 4) 0 && !Nat.beq (y % 100) 0)) 29 28)
    (cond (Nat.beq m 4 || Nat.beq m 6 || Nat.beq m 9 || Nat.beq m 11) 30 31)

theorem mdK_eq (y m : Nat) : mdK y m = monthDays y m := by
  unfold mdK monthDays leap
  by_cases h2 : m = 2
  · subst h2
    by_cases hl : y % 400 = 0 ∨ (y % 4 = 0 ∧ y % 100 ≠ 0)
    · rw [ite_eq_left_of_eq_true _ _ (eq_true rfl), ite_eq_left_of_eq_true _ _ (eq_true hl)]
      have : (Nat.beq (y % 400) 0 || (Nat.beq (y % 4) 0 && !Nat.beq (y % 100) 0)) = true := by
        simp only [Bool.or_eq_true, Bool.and_eq_true, Bool.not_eq_true', Nat.beq_eq]
        rcases hl with h | ⟨h1, h2⟩
        · exact Or.inl h
        · exact Or.inr ⟨h1, by cases h : Nat.beq (y % 100) 0 <;> simp_all [Nat.beq_eq]⟩
      rw [this]; rfl
    · rw [ite_eq_left_of_eq_true _ _ (eq_true rfl), ite_eq_right_of_eq_false _ _ (eq_false hl)]
      have : (Nat.beq (y % 400) 0 || (Nat.beq (y % 4) 0 && !Nat.beq (y % 100) 0)) = false := by
        cases h : (Nat.beq (y % 400) 0 || (Nat.beq (y % 4) 0 && !Nat.beq (y % 100) 0)) with
        | false => rfl
        | true =>
          exfalso; apply hl
          simp only [Bool.or_eq_true, Bool.and_eq_true, Bool.not_eq_true', Nat.beq_eq] at h
          rcases h with h | ⟨h1, h2⟩
          · exact Or.inl h
          · refine Or.inr ⟨h1, fun h3 => ?_⟩
            have : Nat.beq (y % 100) 0 = true := by simp [h3]
            rw [this] at h2; exact absurd h2 (by decide)
      rw [this]; rfl
  · rw [ite_eq_right_of_eq_false _ _ (eq_false h2)]
    have hb : Nat.beq m 2 = false := by
      cases h : Nat.beq m 2 with
      | false => rfl
      | true => exact absurd (Nat.beq_eq ▸ h) h2
    rw [hb]
    show cond (Nat.beq m 4 || Nat.beq m 6 || Nat.beq m 9 || Nat.beq m 11) 30 31 = if m ∈ [4,6,9,11] then 30 else 31
    by_cases hm : m ∈ [4,6,9,11]
    · rw [ite_eq_left_of_eq_true _ _ (eq_true hm)]
      have : (Nat.beq m 4 || Nat.beq m 6 || Nat.beq m 9 || Nat.beq m 11) = true := by
        simp only [List.mem_cons, List.not_mem_nil, or_false] at hm
        rcases hm with rfl | rfl | rfl | rfl <;> rfl
      rw [this]; rfl
    · rw [ite_eq_right_of_eq_false _ _ (eq_false hm)]
      have : (Nat.beq m 4 || Nat.beq m 6 || Nat.beq m 9 || Nat.beq m 11) = false := by
        cases h : (Nat.beq m 4 || Nat.beq m 6 || Nat.beq m 9 || Nat.beq m 11) with
        | false => rfl
        | true =>
          exfalso; apply hm
          simp only [Bool.or_eq_true, Nat.beq_eq] at h
          simp only [List.mem_cons, List.not_mem_nil, or_false]
          omega
      rw [this]; rfl

/-- `badD`, on `Nat` literals with `Bool` tests. -/
def badDK (t : Date) : Bool :=
  Nat.beq t.1 0 || Nat.blt 9999 t.1 || Nat.beq t.2.1 0 || Nat.blt 12 t.2.1 || Nat.beq t.2.2 0 ||
    Nat.blt (mdK t.1 t.2.1) t.2.2

theorem badDK_eq (t : Date) : badDK t = badD t := by
  rw [Bool.eq_iff_iff]
  simp only [badDK, badD, badDate, mdK_eq, Bool.or_eq_true, Nat.beq_eq, Nat.blt_eq, decide_eq_true_eq]
  omega

/-- Equality of date lists, by `List.rec`. -/
noncomputable def eqLD (a : List Date) : List Date → Bool :=
  List.rec (motive := fun _ => List Date → Bool) (fun b => List.casesOn (motive := fun _ => Bool) b true (fun _ _ => false))
    (fun x _ ih b => List.casesOn (motive := fun _ => Bool) b false
      (fun y t => Nat.beq x.1 y.1 && Nat.beq x.2.1 y.2.1 && Nat.beq x.2.2 y.2.2 && ih t)) a

theorem eqLD_eq (a : List Date) : ∀ b, eqLD a b = true → a = b := by
  induction a with
  | nil => intro b h; cases b with | nil => rfl | cons _ _ => exact absurd (show false = true from h) (by decide)
  | cons x a ih =>
    intro b h
    cases b with
    | nil => exact absurd (show false = true from h) (by decide)
    | cons y t =>
      have h' : (Nat.beq x.1 y.1 && Nat.beq x.2.1 y.2.1 && Nat.beq x.2.2 y.2.2 && eqLD a t) = true := h
      simp only [Bool.and_eq_true, Nat.beq_eq] at h'
      obtain ⟨⟨⟨h1, h2⟩, h3⟩, h4⟩ := h'
      obtain ⟨x1, x2, x3⟩ := x
      obtain ⟨y1, y2, y3⟩ := y
      simp only at h1 h2 h3
      rw [h1, h2, h3, ih t h4]

/-- `L.filter badDK`, by `List.rec`. -/
noncomputable def filtD (L : List Date) : List Date :=
  List.rec (motive := fun _ => List Date) [] (fun x _ ih => cond (badDK x) (x :: ih) ih) L

theorem filtD_eq (L : List Date) : filtD L = L.filter badD := by
  induction L with
  | nil => rfl
  | cons x L ih =>
    show cond (badDK x) (x :: filtD L) (filtD L) = _
    rw [ih, List.filter_cons, badDK_eq]
    cases badD x <;> rfl

/-- A chunk of a calendar theorem from one kernel evaluation of the cheap checker. -/
theorem filter_badD_of (L E : List Date) (h : eqLD (filtD L) E = true) : L.filter badD = E := by
  rw [← filtD_eq]; exact eqLD_eq _ _ h

theorem jumps_eq_K (xs : List Int) : adjK jmpZ xs = jumps xs := by
  have hj : jmpZ = fun a b => decide (b > a + 1) := by funext a b; exact jmpZ_eq a b
  rw [adjK_eq, hj]; rfl

/-- A jump defect, from one kernel evaluation of the cheap jump test. -/
theorem jump_defect (xs : List Int) (h : adjK jmpZ xs = true) :
    ¬ Clean xs ∧ jumps xs = true ∧ ∃ l a b r, xs = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b := by
  rw [jumps_eq_K] at h
  refine ⟨?_, h, (jump_spec xs).mp h⟩
  rw [← bad_iff]; unfold bad; rw [h]; rfl

/-- `a, a` adjacent somewhere in `xs`, by constructors. -/
noncomputable def pairK (a : Int) (xs : List Int) : Bool := adjK (fun x y => eqZ x a && eqZ y a) xs

theorem pairK_spec (a : Int) (xs : List Int) (h : pairK a xs = true) : ∃ l r, xs = l ++ a :: a :: r := by
  unfold pairK at h
  rw [adjK_eq, adjacent_spec] at h
  obtain ⟨l, x, y, r, e, hp⟩ := h
  rw [Bool.and_eq_true, eqZ_eq, eqZ_eq, decide_eq_true_eq, decide_eq_true_eq] at hp
  obtain ⟨rfl, rfl⟩ := hp
  exact ⟨l, r, e⟩

/-- A repeated-number defect `a, a`, from one kernel evaluation of the cheap pair test. -/
theorem repeat_defect (xs : List Int) (a : Int) (h : pairK a xs = true) :
    ¬ Clean xs ∧ doubled xs = true ∧ ∃ l r, xs = l ++ a :: a :: r := by
  obtain ⟨l, r, e⟩ := pairK_spec a xs h
  refine ⟨?_, (doubled_spec xs).mpr ⟨l, a, r, e⟩, ⟨l, r, e⟩⟩
  intro hc
  have hn := hc.1
  rw [e, List.nodup_append, List.nodup_cons] at hn
  exact hn.2.1.1 (List.mem_cons_self ..)

end National
