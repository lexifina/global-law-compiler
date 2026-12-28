-- proof-id: pf-4dfd60ca0923
/-
EXPLORE-D2 · Argentina, Codigo Civil y Comercial (Ley 26.994, in force 1 Aug 2015)
arts 392, 1895, 2248, 2254, 2255, 2258, 2259, 2260 and Decreto-Ley 6582/58 arts 2-3.
Alchourron-Bulygin normative system for the owner's claim (reivindicacion) against
the present holder of a thing that left the owner through a defective act.
Solution true = the claim lies ("procede"), false = it does not.
Core Lean 4, no axioms beyond the kernel; all checks by `decide +kernel`.
-/
inductive Kind | inm | auto | reg | mue
  deriving DecidableEq, Repr

structure C where
  k   : Kind   -- inm immovable, auto motor vehicle (DL 6582/58), reg other registrable movable, mue non-registrable movable
  H   : Bool   -- hurtado o robado (stolen or robbed)
  P   : Bool   -- perdido (lost)
  I   : Bool   -- the owner intervened in the act that took the thing out of his patrimony
  BF  : Bool   -- holder in good faith (registrables: good-faith inscription, art 1895(2))
  On  : Bool   -- holder acquired for value (a titulo oneroso)
  Sub : Bool   -- holder is a sub-acquirer (took from someone other than the owner)
  deriving DecidableEq, Repr

def bs : List Bool := [false, true]
/-- the admissible universe of cases: theft or loss means no intervention of the owner;
    immovables are neither stolen nor lost; stolen and lost exclusive. 112 cases. -/
def cases : List C :=
  ([Kind.inm, Kind.auto, Kind.reg, Kind.mue].flatMap fun k =>
    [(false,false),(true,false),(false,true)].flatMap fun hp =>
    bs.flatMap fun i => bs.flatMap fun bf => bs.flatMap fun on => bs.map fun s =>
      (⟨k, hp.1, hp.2, i, bf, on, s⟩ : C)).filter fun c =>
        (!(c.H || c.P) || !c.I) && (c.k != Kind.inm || (!c.H && !c.P))

def regist (c : C) : Bool := c.k == Kind.inm || c.k == Kind.auto || c.k == Kind.reg

structure Norm where
  ant  : C → Bool
  reiv : Bool

/-- 0 G   arts 2248(1), 2255(1): the action lies against the possessor or holder -/
def G  : Norm := ⟨fun _ => true, true⟩
/-- 1 A1  art 2254(1), DL 6582/58 art 2: good-faith inscribed motor vehicles not stolen are not claimable -/
def A1 : Norm := ⟨fun c => c.k == Kind.auto && c.BF && !c.H, false⟩
/-- 2 A3  DL 6582/58 art 3, art 2255(3): a stolen vehicle is claimable from its inscribed holder -/
def A3 : Norm := ⟨fun c => c.k == Kind.auto && c.H, true⟩
/-- 3 R1  art 392(1) rule: rights passed on over a registrable thing can be claimed from the third party -/
def R1 : Norm := ⟨fun c => regist c && c.Sub, true⟩
/-- 4 R2  art 392(1) exception, as limited by 392(2): not from a good-faith sub-acquirer for value, if the owner intervened -/
def R2 : Norm := ⟨fun c => regist c && c.Sub && c.BF && c.On && c.I, false⟩
/-- 5 R3  arts 392(2), 2260(2): the sub-acquirer cannot rely on good faith and value if the owner did not intervene -/
def R3 : Norm := ⟨fun c => regist c && c.Sub && !c.I, true⟩
/-- 6 M1  arts 1895(1), 2260(1): good-faith sub-acquirer for value of a non-registrable movable, not stolen or lost -/
def M1 : Norm := ⟨fun c => c.k == Kind.mue && c.Sub && c.BF && c.On && !c.H && !c.P, false⟩
/-- 7 M2  art 2258 c): gratuitous transfer without right, claimable even from a good-faith sub-acquirer -/
def M2 : Norm := ⟨fun c => c.k == Kind.mue && c.Sub && !c.On, true⟩
/-- 8 M3  arts 1895(1), 2259(1): stolen or lost non-registrable movable claimable from a good-faith possessor -/
def M3 : Norm := ⟨fun c => c.k == Kind.mue && (c.H || c.P), true⟩
/-- 9 R4  art 2259(2): stolen or lost registrable movable with good-faith inscription, claimable against reimbursement -/
def R4 : Norm := ⟨fun c => (c.k == Kind.auto || c.k == Kind.reg) && (c.H || c.P) && c.BF, true⟩

def NS : List Norm := [G, A1, A3, R1, R2, R3, M1, M2, M3, R4]
def idx : List Nat := List.range 10
def ant (i : Nat) (c : C) : Bool := match NS[i]? with | some n => n.ant c | none => false
def sol (i : Nat) : Bool := match NS[i]? with | some n => n.reiv | none => false

/-- specificity: antecedent of i included in antecedent of j over the admissible universe -/
def subR (i j : Nat) : Bool := cases.all fun c => !ant i c || ant j c

/-- the inclusion table, checked below against subR -/
def tbl : List (Nat × Nat) :=
  [(0,0),(1,0),(1,1),(2,0),(2,2),(3,0),(3,3),(4,0),(4,3),(4,4),(5,0),(5,3),(5,5),
   (6,0),(6,6),(7,0),(7,7),(8,0),(8,8),(9,0),(9,9)]
def subT (i j : Nat) : Bool := tbl.contains (i, j)

theorem tbl_ok : idx.all (fun i => idx.all fun j => subT i j == subR i j) = true := by
  decide +kernel

def app (c : C) : List Nat := idx.filter fun i => ant i c
def conflict (c : C) : Bool := (app c).any (fun i => sol i) && (app c).any (fun i => !sol i)
/-- lex specialis decides c iff some applicable norm is strictly more specific than
    every applicable norm with the opposite solution -/
def specialis (c : C) : Bool :=
  (app c).any fun i => (app c).all fun j => sol j == sol i || (subT i j && !subT j i)
def unresolved (c : C) : Bool := conflict c && !specialis c

/-- Theorem 1 (no gaps): every case has an applicable norm. -/
theorem complete : cases.all (fun c => !(app c).isEmpty) = true := by decide +kernel

/-- Theorem 2 (exact region of unresolvable inconsistency): -/
def region (c : C) : Bool :=
  c.k == Kind.auto && c.BF && !c.H && (c.P || (c.Sub && (!c.On || !c.I)))
theorem unresolved_iff : cases.all (fun c => unresolved c == region c) = true := by
  decide +kernel

/-- Theorem 3: outside the motor-vehicle corner every conflict is settled by lex specialis
    (immovables, other registrables, non-registrable movables are consistent after specialis). -/
theorem others_fine : cases.all (fun c => c.k == Kind.auto || !unresolved c) = true := by
  decide +kernel

/-- Theorem 4 (mutual idleness on car sub-acquirers).
    (a) wherever art 2260(2) [R3] applies to a car, either art 2254(1) [A1] applies with the
        opposite solution, or no norm denying the claim applies at all;
    (b) wherever art 2254(1) applies to a car sub-acquirer, either art 392 [R2] already denies
        the claim with a strictly more specific antecedent, or a norm granting the claim applies
        and is not less specific (so 2254(1) only contradicts). -/
theorem idle_2260 : cases.all (fun c =>
    !(c.k == Kind.auto && ant 5 c) || ant 1 c || (app c).all (fun i => sol i)) = true := by
  decide +kernel
theorem idle_2254 : cases.all (fun c =>
    !(c.k == Kind.auto && c.Sub && ant 1 c) || ant 4 c || (ant 3 c && !subT 1 3)) = true := by
  decide +kernel

/-- Witness: a car entrusted to a garage, the transfer form signed with the owner's forged
    signature, sold on to a buyer who registers in good faith and pays. -/
def forged : C := ⟨Kind.auto, false, false, false, true, true, true⟩
theorem forged_case : (cases.contains forged && unresolved forged
    && (app forged).contains 1 && (app forged).contains 5) = true := by decide +kernel

/-- 112 cases in all, 7 of them unresolved. -/
theorem sizes : cases.length = 112 ∧ (cases.filter unresolved).length = 7 := by decide +kernel

/-- Conflicts left by lex specialis when norm `n` is taken out of the system. -/
def unresolvedWithout (n : Nat) (c : C) : Bool :=
  let a := (app c).filter (· != n)
  a.any (fun i => sol i) && a.any (fun i => !sol i) &&
    !a.any fun i => a.all fun j => sol j == sol i || (subT i j && !subT j i)
/-- Control: without norm 1 (art 2254(1), DL 6582/58 art 2) no case stays unresolved, so that norm is the source of all 7. -/
theorem without_2254 : cases.all (fun c => !unresolvedWithout 1 c) = true := by decide +kernel

#print axioms complete
#print axioms unresolved_iff
#print axioms sizes
#print axioms without_2254
