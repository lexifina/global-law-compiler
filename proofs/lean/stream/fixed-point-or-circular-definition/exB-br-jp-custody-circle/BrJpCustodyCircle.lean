-- proof-id: pf-d1a30e1bb106
namespace BrJp

/-! Brazilian forum: LINDB (Decreto-Lei 4.657/1942) art 7 caput, para 7, para 8, art 16; Civil Code (Lei 10.406/2002)
art 76 sole para, 1.631, 1.632, 1.634, 1.635 I. Japanese law: Civil Code art 819 (as amended by Act 33 of 2024, in force
1 Apr 2026), art 838(1). Parental authority is governed by the law of the child's domicile; the child's domicile is that of
its representative(s), or its residence if it has none; the representatives are whoever that law makes holders. -/

inductive C | BR | JP deriving Repr
/-- Kept: every living parent holds parental authority whatever the divorce (BR CC 1.631, 1.632, 1.634).
    Court: only the holders fixed on divorce hold it; a survivor needs a court change (JP CC 819(1),(6), 838(1)). -/
inductive RT | Kept | Court deriving Repr
inductive Arr | Joint | SoleM | SoleF deriving Repr
inductive Died | Nobody | Mo | Fa deriving Repr
/-- Strict: a plural domicile needs every domicile law to agree. Lax: one domicile law suffices.
    Fixed: the domicile does not depend on the answer ("chefe da familia" read as the father, else the mother). -/
inductive Rd | Strict | Lax | Fixed deriving Repr

structure Prof where
  dm : C      -- mother's domicile
  df : C      -- father's domicile
  res : C     -- child's residence
  arr : Arr   -- holders fixed on divorce
  died : Died -- who died at the instant considered
  tBR : RT    -- rule type of Brazilian law (actual: Kept)
  tJP : RT    -- rule type of Japanese law (actual: Court)
  rd : Rd
deriving Repr

def cs : List C := [.BR, .JP]
def rts : List RT := [.Kept, .Court]
def arrs : List Arr := [.Joint, .SoleM, .SoleF]
def dieds : List Died := [.Nobody, .Mo, .Fa]
def rds : List Rd := [.Strict, .Lax, .Fixed]

def allProfs : List Prof :=
  cs.flatMap fun dm => cs.flatMap fun df => cs.flatMap fun res =>
  arrs.flatMap fun arr => dieds.flatMap fun died => rts.flatMap fun tBR =>
  rts.flatMap fun tJP => rds.map fun rd => ⟨dm, df, res, arr, died, tBR, tJP, rd⟩

def aliveM (p : Prof) : Bool := match p.died with | .Nobody => true | .Mo => false | .Fa => true
def aliveF (p : Prof) : Bool := match p.died with | .Nobody => true | .Mo => true | .Fa => false
def namedM : Arr → Bool | .Joint => true | .SoleM => true | .SoleF => false
def namedF : Arr → Bool | .Joint => true | .SoleM => false | .SoleF => true

def typeOf (p : Prof) : C → RT | .BR => p.tBR | .JP => p.tJP
def isKept : RT → Bool | .Kept => true | .Court => false
def isStrict : Rd → Bool | .Strict => true | .Lax => false | .Fixed => false
def isFixed : Rd → Bool | .Strict => false | .Lax => false | .Fixed => true
def isSoleM : Arr → Bool | .Joint => false | .SoleM => true | .SoleF => false
def isSoleF : Arr → Bool | .Joint => false | .SoleM => false | .SoleF => true
def isMo : Died → Bool | .Nobody => false | .Mo => true | .Fa => false
def isFa : Died → Bool | .Nobody => false | .Mo => false | .Fa => true

/-- holders (mother, father) that a law of rule type t gives -/
def law (p : Prof) : RT → Bool × Bool
  | .Kept => (aliveM p, aliveF p)
  | .Court => (aliveM p && namedM p.arr, aliveF p && namedF p.arr)

def heq (a b : Bool × Bool) : Bool := a.1 == b.1 && a.2 == b.2

/-- the child's domiciles if r are the holders (CC 76 sole para, LINDB 7 para 7); none -> residence (para 8) -/
def doms (p : Prof) (r : Bool × Bool) : List C :=
  let d := (if r.1 then [p.dm] else []) ++ (if r.2 then [p.df] else [])
  if d.isEmpty then [p.res] else d

def fixedDom (p : Prof) : C := if aliveF p then p.df else p.dm

/-- r is a consistent answer: the law of the domicile that r produces gives r (LINDB 7 caput; art 16: no renvoi) -/
def ok (p : Prof) (r : Bool × Bool) : Bool :=
  match p.rd with
  | .Strict => (doms p r).all fun c => heq (law p (typeOf p c)) r
  | .Lax => (doms p r).any fun c => heq (law p (typeOf p c)) r
  | .Fixed => heq (law p (typeOf p (fixedDom p))) r

def cands : List (Bool × Bool) := [(false, false), (true, false), (false, true), (true, true)]
def answers (p : Prof) : List (Bool × Bool) := cands.filter (ok p)

/-- after a death: the deceased was the sole holder, the survivor's domicile has a Court-type law,
    the child's residence a Kept-type law -/
def deathZeroCond (p : Prof) : Bool :=
  ((isMo p.died && isSoleM p.arr && !isKept (typeOf p p.df)) ||
   (isFa p.died && isSoleF p.arr && !isKept (typeOf p p.dm))) && isKept (typeOf p p.res)
def deathTwoCond (p : Prof) : Bool :=
  ((isMo p.died && isSoleM p.arr && isKept (typeOf p p.df)) ||
   (isFa p.died && isSoleF p.arr && isKept (typeOf p p.dm))) && !isKept (typeOf p p.res)

/-- the real case: Japanese divorce, mother sole custodian; mother and child in Brazil; mother dies;
    father domiciled in Japan; actual rule types -/
def real (rd : Rd) : Prof := ⟨.BR, .JP, .BR, .SoleM, .Mo, .Kept, .Court, rd⟩

theorem allProfs_length : allProfs.length = 864 := by decide +kernel

theorem count_zero : (allProfs.filter fun p => (answers p).length == 0).length = 24 := by decide +kernel
theorem count_two : (allProfs.filter fun p => (answers p).length == 2).length = 24 := by decide +kernel
theorem count_more : (allProfs.filter fun p => (answers p).length > 2).length = 0 := by decide +kernel

/-- a domicile that does not depend on the answer always gives exactly one answer -/
theorem fixed_unique :
    allProfs.all (fun p => !isFixed p.rd || (answers p).length == 1) = true := by decide +kernel

/-- after a death, under either plural reading: no answer exactly when deathZeroCond holds -/
theorem death_zero_iff :
    allProfs.all (fun p => isFixed p.rd || (!isMo p.died && !isFa p.died) ||
      ((answers p).isEmpty == deathZeroCond p)) = true := by decide +kernel

/-- after a death, under either plural reading: two answers exactly when deathTwoCond holds -/
theorem death_two_iff :
    allProfs.all (fun p => isFixed p.rd || (!isMo p.died && !isFa p.died) ||
      (((answers p).length == 2) == deathTwoCond p)) = true := by decide +kernel

/-- with both parents alive, the lax reading always has an answer; zero needs the strict reading -/
theorem alive_lax_some :
    allProfs.all (fun p => isMo p.died || isFa p.died || isStrict p.rd || isFixed p.rd ||
      (answers p).length ≥ 1) = true := by decide +kernel

theorem real_no_answer :
    (answers (real .Strict)).length = 0 ∧ (answers (real .Lax)).length = 0 := by decide +kernel

/-- the "chefe da familia" = father reading: one answer, no holder (guardianship under JP CC 838(1)) -/
theorem real_fixed : answers (real .Fixed) = [(false, false)] := by decide +kernel

/-- same facts, rule types swapped: two answers -/
theorem real_swapped_types :
    (answers { real .Strict with tBR := .Court, tJP := .Kept }).length = 2 := by decide +kernel

/-- actual rule types, child in Japan, father domiciled in Brazil: two answers -/
theorem real_swapped_places :
    (answers { real .Strict with dm := .JP, df := .BR, res := .JP }).length = 2 := by decide +kernel

end BrJp

#print axioms BrJp.count_zero
#print axioms BrJp.fixed_unique
#print axioms BrJp.death_zero_iff
#print axioms BrJp.death_two_iff
#print axioms BrJp.alive_lax_some
#print axioms BrJp.real_no_answer
#print axioms BrJp.real_fixed
#print axioms BrJp.real_swapped_types
#print axioms BrJp.real_swapped_places
