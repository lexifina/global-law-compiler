-- proof-id: pf-c1c98b1612ed
namespace BgPH

/-! Bulgarian forum: PIL Code art 83(1)-(2), art 48(2)-(4); Family Code art 61(2);
Citizenship Act art 8; Philippine Family Code art 168, Constitution art IV s.1(2). -/

inductive St | BG | PH | X deriving Repr
inductive Who | H1 | H2 deriving Repr

def stEq : St → St → Bool
  | .BG, .BG => true | .PH, .PH => true | .X, .X => true | _, _ => false
def whoEq : Who → Who → Bool
  | .H1, .H1 => true | .H2, .H2 => true | _, _ => false

structure Prof where
  m : St        -- mother's nationality
  a : St        -- ex-husband H1 (marriage ended < 300 days before the birth)
  b : St        -- current husband H2 (married before the birth)
  r : St        -- child's habitual residence when paternity is established
  early : Bool  -- born < 180 days after the remarriage (PH FC 168(1)); else 168(2)
  vX : Who      -- the man X's law designates (after any reference it makes)
  xFa : Bool    -- X passes nationality through the father
  xMo : Bool    -- X passes nationality through the mother
  broad : Bool  -- art 83(2) options open (broad reading) or closed (narrow reading)
deriving Repr

def sts : List St := [.BG, .PH, .X]
def whos : List Who := [.H1, .H2]
def bs : List Bool := [false, true]

def allProfs : List Prof :=
  sts.flatMap fun m => sts.flatMap fun a => sts.flatMap fun b => sts.flatMap fun r =>
  bs.flatMap fun e => whos.flatMap fun v => bs.flatMap fun f => bs.flatMap fun g =>
  bs.map fun w => ⟨m, a, b, r, e, v, f, g, w⟩

/-- Which man each law makes the father, for a birth within 300 days of the end of the
first marriage and after the second: BG FC art 61(2) the new husband; PH FC art 168. -/
def verdictG (bgV : Who) (p : Prof) : St → Who
  | .BG => bgV
  | .PH => if p.early then .H1 else .H2
  | .X => p.vX

def fatherSt (p : Prof) : Who → St
  | .H1 => p.a
  | .H2 => p.b

/-- BG Citizenship Act art 8 and PH Constitution art IV s.1(2): either parent. -/
def passes (p : Prof) (s : St) (viaFather : Bool) : Bool :=
  match s with
  | .BG => true
  | .PH => true
  | .X => if viaFather then p.xFa else p.xMo

def mem (s : St) (l : List St) : Bool := l.any (stEq s)

/-- Nationalities the child acquires at birth if candidate c is the father. -/
def nats (p : Prof) (c : Who) : List St :=
  let l1 := if passes p p.m false then [p.m] else []
  let f := fatherSt p c
  if passes p f true && !mem f l1 then l1 ++ [f] else l1

/-- Art 83(1) with art 48(2) (Bulgarian among several: Bulgarian law), 48(3) (several
foreign: residence among them, else closest connection: either), 48(4) (none: residence). -/
def primary (p : Prof) (c : Who) : List St :=
  let n := nats p c
  if mem .BG n then [.BG]
  else match n with
    | [] => [p.r]
    | [s] => [s]
    | _ => if mem p.r n then [p.r] else n

/-- Art 83(2) item 2 with art 79: common nationality of the parents, else their (assumed)
common residence, taken to be the child's. -/
def parentsLaw (p : Prof) (c : Who) : St :=
  if stEq p.m (fatherSt p c) then p.m else p.r

/-- Laws a Bulgarian authority may apply on the hypothesis that c is the father. -/
def permitted (p : Prof) (c : Who) : List St :=
  if p.broad then primary p c ++ [p.r, parentsLaw p c] else primary p c

def okG (bgV : Who) (p : Prof) (c : Who) : Bool := (permitted p c).any fun L => whoEq (verdictG bgV p L) c
def answersG (bgV : Who) (p : Prof) : List Who := whos.filter (okG bgV p)

/-- Bulgarian law as in force: FC art 61(2) designates the new husband. -/
def verdict := verdictG .H2
def answers := answersG .H2


/-! ## Census over all 2,592 profiles -/
theorem allProfs_length : allProfs.length = 2592 := by decide +kernel

theorem count_zero : (allProfs.filter fun p => (answers p).length == 0).length = 108 := by
  decide +kernel
theorem count_two : (allProfs.filter fun p => (answers p).length == 2).length = 552 := by
  decide +kernel

/-- Under the broad reading of art 83(2) some answer always exists. -/
theorem broad_never_zero :
    allProfs.all (fun p => !p.broad || (answers p).length ≥ 1) = true := by decide +kernel

/-- No answer needs the narrow reading, a non-Bulgarian mother and a non-Bulgarian new husband. -/
theorem zero_needs :
    allProfs.all (fun p => (answers p).length != 0 ||
      (!p.broad && !stEq p.m .BG && !stEq p.b .BG)) = true := by decide +kernel

/-- With a Bulgarian ex-husband and the narrow reading: no answer exactly when the mother and
the new husband are not Bulgarian and every law art 83(1) selects on the hypothesis that the
new husband is the father designates the ex-husband. -/
theorem bg_exhusband_zero_iff :
    allProfs.all (fun p => !stEq p.a .BG || p.broad ||
      ((answers p).isEmpty ==
        (!stEq p.m .BG && !stEq p.b .BG &&
          (primary p .H2).all fun L => whoEq (verdict p L) .H1))) = true := by decide +kernel

/-- The gap does not need any Bulgarian party: 18 no-answer profiles have none. -/
theorem count_zero_no_bulgarian :
    (allProfs.filter fun p => (answers p).length == 0 &&
      !stEq p.m .BG && !stEq p.a .BG && !stEq p.b .BG).length = 18 := by decide +kernel

/-- Under the broad reading, wherever art 83(1) leaves no answer, the residence law alone decides
(unless X passes nationality through neither parent: 2 profiles, which get two answers). -/
theorem broad_residence_decides :
    allProfs.all (fun p => !p.broad || !(p.xFa || p.xMo) ||
      (answers { p with broad := false }).length != 0 ||
      ((answers p).length == 1 && (answers p).all fun c => whoEq c (verdict p p.r))) = true := by
  decide +kernel

/-- A Bulgarian mother: one answer under the narrow reading, the new husband. -/
theorem bg_mother_narrow :
    allProfs.all (fun p => !stEq p.m .BG || p.broad ||
      ((answers p).length == 1 && (answers p).all fun c => whoEq c .H2)) = true := by decide +kernel

/-- A Bulgarian new husband is always an answer. -/
theorem bg_new_husband_always :
    allProfs.all (fun p => !stEq p.b .BG || (answers p).any fun c => whoEq c .H2) = true := by
  decide +kernel

/-! ## The real configuration: Filipino mother, Bulgarian ex-husband, Filipino new husband,
birth within 300 days of the divorce and fewer than 180 days after the remarriage. -/
def pReal : Prof := ⟨.PH, .BG, .PH, .BG, true, .H1, true, true, false⟩

theorem real_no_answer : (answers pReal).isEmpty = true := by decide
theorem real_no_answer_any_residence :
    sts.all (fun r => (answers { pReal with r := r }).isEmpty) = true := by decide
theorem real_broad_lives_in_bg : (answers { pReal with broad := true }).map (whoEq .H2) = [true] := by
  decide
theorem real_broad_lives_in_ph :
    (answers { pReal with broad := true, r := .PH }).map (whoEq .H1) = [true] := by decide
/-- Reversed nationalities of the two men: two answers. -/
theorem real_reversed_two :
    (answers { pReal with a := .PH, b := .BG }).length = 2 := by decide
/-- Born 180 days or more after the remarriage: one answer. -/
theorem real_late_one : (answers { pReal with early := false }).length = 1 := by decide

/-- Bulgarian citizenship (art 8) under the broad reading follows the residence: the child is
Bulgarian (its father the Bulgarian ex-husband) iff it lives in the Philippines, not if it lives in Bulgaria. -/
theorem real_broad_citizenship_by_residence :
    ((answers { pReal with broad := true, r := .PH }).any (whoEq .H1) &&
     !(answers { pReal with broad := true, r := .BG }).any (whoEq .H1)) = true := by decide

/-! ## Mutation: if Bulgarian law kept the ex-husband (as Philippine law does here) -/
theorem mutation_bg_first : (answersG .H1 pReal).length = 1 := by decide
/-- Narrow reading: 132 profiles with two answers; broad reading: 420. -/
theorem count_two_narrow :
    (allProfs.filter fun p => !p.broad && (answers p).length == 2).length = 132 := by decide +kernel

/-! ## Why existence holds under the broad reading (general, any candidates and laws) -/
/-- Exact: some candidate is confirmed iff some law is open on the hypothesis that its own choice is the father. -/
theorem answer_iff {C L : Type} (perm : C → List L) (v : L → C) :
    (∃ c, ∃ l ∈ perm c, v l = c) ↔ ∃ l, l ∈ perm (v l) :=
  ⟨fun ⟨_, l, h, e⟩ => ⟨l, e ▸ h⟩, fun ⟨l, h⟩ => ⟨v l, l, h, rfl⟩⟩

theorem common_law_gives_answer {C L : Type} (perm : C → List L) (v : L → C) (l0 : L)
    (h : ∀ c, l0 ∈ perm c) : ∃ c, ∃ l ∈ perm c, v l = c :=
  ⟨v l0, l0, h (v l0), rfl⟩

end BgPH

#print axioms BgPH.count_zero
#print axioms BgPH.broad_residence_decides
#print axioms BgPH.bg_exhusband_zero_iff
#print axioms BgPH.real_no_answer
#print axioms BgPH.common_law_gives_answer
