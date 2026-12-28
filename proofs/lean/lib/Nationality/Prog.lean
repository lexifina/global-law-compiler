import Nationality.Meaning
/-! Nationality at birth: the programs (17 Dec 2026). Boolean evaluation of
clauses, coverage, the finite domain of cases a set of countries distinguishes, the representative
map, the checker and the safeguard lister. Proved against Meaning.lean in Proof.lean. -/
namespace Natl

def atomB (i : Nat) (x : Case) (os : Bool) : Atom → Bool
  | .bornIn => x.b == i
  | .mNat => x.m == .nat i
  | .fNat => x.f == .nat i
  | .mDescAbroad => x.m == .nat i && x.mDesc
  | .fDescAbroad => x.f == .nat i && x.fDesc
  | .married => x.married
  | .paternity => x.paternity || x.married
  | .mKnown => !(x.m == .unknown)
  | .fKnown => !(x.f == .unknown)
  | .mStateless => x.m == .stateless
  | .fStateless => x.f == .stateless
  | .mRes => x.b == i && x.mRes
  | .fRes => x.b == i && x.fRes
  | .mBornX => x.pm == i && !(x.m == .nat i && x.mDesc)
  | .fBornX => x.pf == i && !(x.f == .nat i && x.fDesc)
  | .foundling => x.b == i && x.m == .unknown && x.f == .unknown
  | .registered => x.reg
  | .otherwise => os

def evalB (i : Nat) (x : Case) (os : Bool) : Cl → Bool
  | .atom a => atomB i x os a
  | .tt => true
  | .ff => false
  | .neg p => !evalB i x os p
  | .conj p q => evalB i x os p && evalB i x os q
  | .disj p q => evalB i x os p || evalB i x os q

def mentionsB (a : Atom) : Cl → Bool
  | .atom b => b == a
  | .tt => false
  | .ff => false
  | .neg p => mentionsB a p
  | .conj p q => mentionsB a p || mentionsB a q
  | .disj p q => mentionsB a p || mentionsB a q

def isSgB (r : Rule) : Bool := r.sg || mentionsB .otherwise r.cond

def countsB (o : Opts) (r : Rule) : Bool := (o.sg || !isSgB r) && (o.disc || r.auto)

def plainB (cs : List Country) (o : Opts) (x : Case) : Bool :=
  cs.any fun k => k.rules.any fun r => countsB o r && !isSgB r && evalB k.code x false r.cond

/-- Covered: a plain grant, or else a counted safeguard that grants with "otherwise stateless". -/
def coveredB (cs : List Country) (o : Opts) (x : Case) : Bool :=
  plainB cs o x || cs.any fun k => k.rules.any fun r => countsB o r && isSgB r && evalB k.code x true r.cond

def wfB (x : Case) : Bool :=
  (!x.married || (!(x.m == .unknown) && !(x.f == .unknown) && !x.paternity)) &&
  (!x.paternity || !(x.f == .unknown)) &&
  (!x.mDesc || (match x.m with | .nat _ => true | _ => false)) &&
  (!x.fDesc || (match x.f with | .nat _ => true | _ => false)) &&
  (!x.mRes || !(x.m == .unknown)) &&
  (!x.fRes || !(x.f == .unknown))

def maxL : List Nat → Nat
  | [] => 0
  | a :: l => max a (maxL l)

def codes (cs : List Country) : List Nat := cs.map (·.code)

/-- One code standing for every country outside the set. -/
def other (cs : List Country) : Nat := maxL (codes cs) + 1

def mentionsK (a : Atom) (k : Country) : Bool := k.rules.any fun r => mentionsB a r.cond

/-- Some rule of the set reads the atom. -/
def relevant (cs : List Country) (a : Atom) : Bool := cs.any (mentionsK a)

/-- Codes of the countries whose rules read the atom. -/
def codesWith (cs : List Country) (a : Atom) : List Nat := (cs.filter (mentionsK a)).map (·.code)

def absCode (D : List Nat) (o c : Nat) : Nat := if c ∈ D then c else o

def absPN (D : List Nat) (o : Nat) : PN → PN
  | .nat c => .nat (absCode D o c)
  | .stateless => .stateless
  | .unknown => .unknown

def relMarried (cs : List Country) : Bool := relevant cs .married || relevant cs .paternity
def relMDesc (cs : List Country) : Bool := relevant cs .mDescAbroad || relevant cs .mBornX
def relFDesc (cs : List Country) : Bool := relevant cs .fDescAbroad || relevant cs .fBornX

/-- The representative of a case: codes the set does not read become `other cs`; facts no rule reads
become false. -/
def absCase (cs : List Country) (x : Case) : Case :=
  { m := absPN (codes cs) (other cs) x.m
    f := absPN (codes cs) (other cs) x.f
    b := absCode (codes cs) (other cs) x.b
    pm := absCode (codesWith cs .mBornX) (other cs) x.pm
    pf := absCode (codesWith cs .fBornX) (other cs) x.pf
    married := x.married && relMarried cs
    paternity := x.paternity && relevant cs .paternity
    mDesc := x.mDesc && relMDesc cs
    fDesc := x.fDesc && relFDesc cs
    mRes := x.mRes && relevant cs .mRes
    fRes := x.fRes && relevant cs .fRes
    reg := x.reg && relevant cs .registered }

def bools (r : Bool) : List Bool := if r then [false, true] else [false]

def pns (cs : List Country) : List PN :=
  .stateless :: .unknown :: (codes cs ++ [other cs]).map PN.nat

/-- The cases with mother `m` and father `f`. -/
def domSlice (cs : List Country) (m f : PN) : List Case :=
  ((codes cs ++ [other cs]).flatMap fun b =>
   (codesWith cs .mBornX ++ [other cs]).flatMap fun pm =>
   (codesWith cs .fBornX ++ [other cs]).flatMap fun pf =>
   (bools (relMarried cs)).flatMap fun married =>
   (bools (relevant cs .paternity)).flatMap fun paternity =>
   (bools (relMDesc cs)).flatMap fun mDesc =>
   (bools (relFDesc cs)).flatMap fun fDesc =>
   (bools (relevant cs .mRes)).flatMap fun mRes =>
   (bools (relevant cs .fRes)).flatMap fun fRes =>
   (bools (relevant cs .registered)).map fun reg =>
     ({ m, f, b, pm, pf, married, paternity, mDesc, fDesc, mRes, fRes, reg } : Case)).filter wfB

def dom (cs : List Country) : List Case :=
  (pns cs).flatMap fun m => (pns cs).flatMap fun f => domSlice cs m f

def checkSlice (cs : List Country) (o : Opts) (m f : PN) : List Case :=
  (domSlice cs m f).filter fun x => !coveredB cs o x

def check (cs : List Country) (o : Opts) : List Case :=
  (dom cs).filter fun x => !coveredB cs o x

/-- Rule j of country k is a counted safeguard that grants on x (with the given "otherwise stateless"). -/
def sgAt (o : Opts) (x : Case) (os : Bool) (k : Country) (j : Nat) : Bool :=
  match k.rules[j]? with
  | some r => countsB o r && isSgB r && evalB k.code x os r.cond
  | none => false

/-- Counted safeguard rules that grant on x: (country code, rule index). -/
def closers (cs : List Country) (o : Opts) (x : Case) : List (Nat × Nat) :=
  cs.flatMap fun k => ((List.range k.rules.length).filter (sgAt o x (!plainB cs o x) k)).map fun j => (k.code, j)

end Natl
