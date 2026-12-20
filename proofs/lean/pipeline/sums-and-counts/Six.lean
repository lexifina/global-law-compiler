-- proof-id: pf-9ad538a326d5
-- Count rows, not distinct labels. Half-open; none means no ceiling.
structure Band where
  lo : Nat
  stop : Option Nat

def covers (b : Band) (x : Nat) : Bool :=
  decide (b.lo ≤ x) && match b.stop with
  | none => true
  | some y => decide (x < y)

def count (t : List Band) (x : Nat) := (t.filter (fun b => covers b x)).length

def cuts : List Band → List Nat
  | [] => []
  | b :: t => b.lo :: (b.stop.toList ++ cuts t)

def check (t : List Band) : Bool :=
  (0 :: cuts t).all fun x => count t x == 1

theorem steady (t : List Band) (x : Nat) (h : x+1 ∉ cuts t) :
    count t (x+1) = count t x := by
  induction t with
  | nil => rfl
  | cons b t ih =>
    simp only [cuts, List.mem_cons, List.mem_append, not_or] at h
    have eq : covers b (x+1) = covers b x := by
      obtain ⟨l,s⟩ := b
      have left : (l ≤ x+1) ↔ (l ≤ x) := by simp at h; omega
      cases s <;> simp [covers, left] at h ⊢
      congr 1
      simp only [decide_eq_decide]
      omega
    specialize ih h.2.2
    unfold count at *
    simp only [List.filter_cons, eq]
    split <;> simp [ih]

theorem exactCover (t : List Band) : check t = true ↔ ∀ x, count t x = 1 := by
  simp only [check, List.all_eq_true, beq_iff_eq]
  constructor
  · intro h x
    induction x with
    | zero => exact h 0 (by simp)
    | succ x ih =>
      by_cases m : x+1 ∈ cuts t
      · exact h (x+1) (by simp [m])
      · exact (steady t x m).trans ih
  · exact fun h x _ => h x


set_option maxRecDepth 4096
set_option maxHeartbeats 3000000
-- spain-law/estatal/ley-organica/1985/BOE-A-1985-11672/acientosetentaynueve.md; index = residents - 1
def ES : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
theorem passES : ∀ x, count ES x = 1 := (exactCover _).mp (by decide)
#print axioms passES
example : check (ES.set 9 ⟨100001,none⟩) = false := by decide
example : count (ES.set 9 ⟨100001,none⟩) 100000 = 0 := by decide
-- romania-law/oug/2019/57/art-112.md; index = residents - 1
def RO : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
theorem passRO : ∀ x, count RO x = 1 := (exactCover _).mp (by decide)
#print axioms passRO
example : check (RO.set 9 ⟨400001,none⟩) = false := by decide
example : count (RO.set 9 ⟨400001,none⟩) 400000 = 0 := by decide
-- netherlands-law/wet/1992/96/art-008.md; index = residents - 1
def NL : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
theorem passNL : ∀ x, count NL x = 1 := (exactCover _).mp (by decide)
#print axioms passNL
example : check (NL.set 16 ⟨200001,none⟩) = false := by decide
example : count (NL.set 16 ⟨200001,none⟩) 200000 = 0 := by decide
-- finland-law/laki/2015/410/pykala-016.md; index = residents - 1
def FI : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
theorem passFI : ∀ x, count FI x = 1 := (exactCover _).mp (by decide)
#print axioms passFI
example : check (FI.set 6 ⟨500001,none⟩) = false := by decide
example : count (FI.set 6 ⟨500001,none⟩) 500000 = 0 := by decide
-- france-law/codes/code-general-des-collectivites-territoriales/L2121-2.md; index = residents - 1
def FR : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
theorem passFR : ∀ x, count FR x = 1 := (exactCover _).mp (by decide)
#print axioms passFR
example : check (FR.set 18 ⟨300000,none⟩) = false := by decide
example : count (FR.set 18 ⟨300000,none⟩) 299999 = 0 := by decide
-- brazil-law/constituicao/art-029-a.md; index = residents - 1
def BR : List Band := [⟨0,some 100000⟩, ⟨99999,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000001,none⟩]
example : check BR = false := by decide
