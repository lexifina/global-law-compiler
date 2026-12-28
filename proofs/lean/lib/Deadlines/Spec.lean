/-
  Deadlines.Spec  (17 Dec 2026)  FROZEN MEANING.
  Written before any checker. Nothing below names a program: the claims at the end take the
  checkers as parameters, so this file pins what any checker must mean.

  Time is in whole days (integers). An event is a number (service, publication, filing, decision...).
  `Con`: event `dst` is at most `w` days after event `src` (strictly fewer if `strict`).
  A legal period ("step B no earlier than a days and no later than b days after event A")
  is a `Period`; its plain meaning `PeriodHolds` is written directly from those words.
  Calendar days only in this layer: working-day periods are converted by a separate, stated layer.
-/
namespace Deadlines

structure Con where
  src : Nat
  dst : Nat
  w : Int
  strict : Bool
  deriving Repr, DecidableEq

/-- plain meaning of one constraint at schedule `t` (day number of each event) -/
def holds (t : Nat → Int) (c : Con) : Prop :=
  if c.strict then t c.dst - t c.src < c.w else t c.dst - t c.src ≤ c.w

/-- some choice of days meets every constraint -/
def Feasible (S : List Con) : Prop := ∃ t : Nat → Int, ∀ c ∈ S, holds t c

/-- the constraints at the listed positions of `S`, in order (none if a position is missing) -/
def pick (S : List Con) : List Nat → Option (List Con)
  | [] => some []
  | i :: is => match S[i]?, pick S is with
    | some c, some cs => some (c :: cs)
    | _, _ => none

/-- each constraint's later event is the next constraint's earlier event -/
def Linked : List Con → Prop
  | a :: b :: rest => a.dst = b.src ∧ Linked (b :: rest)
  | _ => True

/-- days a constraint allows; over whole days "fewer than w" allows at most w - 1 -/
def allowance (c : Con) : Int := if c.strict then c.w - 1 else c.w

def total : List Con → Int
  | [] => 0
  | c :: cs => allowance c + total cs

/-- A clash: positions of `S` whose constraints chain head to tail, return to the first one's
  start, and together allow a negative number of days. -/
def IsClash (S : List Con) (cyc : List Nat) : Prop :=
  ∃ cs, pick S cyc = some cs ∧ Linked cs ∧
    (∃ a z, cs.head? = some a ∧ cs.getLast? = some z ∧ z.dst = a.src) ∧ total cs < 0

/-- a checker's answer: a schedule (day of event i = entry i, 0 past the end) or a clash
  (positions of the constraints, or of the periods, that cannot all hold) -/
inductive Verdict where
  | schedule (s : List Int)
  | clash (cyc : List Nat)
  deriving Repr

def dayOf (s : List Int) (i : Nat) : Int := s.getD i 0

/-! Legal layer: one period of a procedure, read from the words of one provision. -/
structure Bound where
  days : Int
  strict : Bool      -- "more than" / "fewer than" (exclusive); false = "at least" / "at most"
  deriving Repr, DecidableEq

structure Period where
  frm : Nat                 -- the event the period runs from
  step : Nat                -- the event it limits
  atLeast : Option Bound    -- step no earlier than `days` after frm (negative = before)
  atMost : Option Bound     -- step no later than `days` after frm (negative = before)
  deriving Repr, DecidableEq

def meetsLow (gap : Int) : Option Bound → Prop
  | none => True
  | some b => if b.strict then b.days < gap else b.days ≤ gap

def meetsHigh (gap : Int) : Option Bound → Prop
  | none => True
  | some b => if b.strict then gap < b.days else gap ≤ b.days

def PeriodHolds (t : Nat → Int) (p : Period) : Prop :=
  meetsLow (t p.step - t p.frm) p.atLeast ∧ meetsHigh (t p.step - t p.frm) p.atMost

def ProcFeasible (P : List Period) : Prop := ∃ t : Nat → Int, ∀ p ∈ P, PeriodHolds t p

/-- the named periods (positions in P) cannot all be met, whatever the days -/
def ProcClash (P : List Period) (ps : List Nat) : Prop :=
  (∀ i ∈ ps, i < P.length) ∧
  ¬ ∃ t : Nat → Int, ∀ i ∈ ps, ∀ p, P[i]? = some p → PeriodHolds t p

/-! The claims (frozen; the checkers are parameters). -/
def SoundSchedule (chk : List Con → Verdict) : Prop :=
  ∀ S s, chk S = .schedule s → ∀ c ∈ S, holds (dayOf s) c

def SoundClash (chk : List Con → Verdict) : Prop :=
  ∀ S cyc, chk S = .clash cyc → IsClash S cyc

def ClashInfeasible : Prop := ∀ S cyc, IsClash S cyc → ¬ Feasible S

def Exact : Prop := ∀ S, Feasible S ↔ ¬ ∃ cyc, IsClash S cyc

def Decides (chk : List Con → Verdict) : Prop :=
  ∀ S, Feasible S ↔ ∃ s, chk S = .schedule s

def ProcSound (chkP : List Period → Verdict) : Prop :=
  (∀ P s, chkP P = .schedule s → ∀ p ∈ P, PeriodHolds (dayOf s) p) ∧
  (∀ P ps, chkP P = .clash ps → ProcClash P ps)

def ProcDecides (chkP : List Period → Verdict) : Prop :=
  ∀ P, ProcFeasible P ↔ ∃ s, chkP P = .schedule s

def Claim (chk : List Con → Verdict) (chkP : List Period → Verdict) : Prop :=
  SoundSchedule chk ∧ SoundClash chk ∧ ClashInfeasible ∧ Exact ∧ Decides chk ∧
  ProcSound chkP ∧ ProcDecides chkP

end Deadlines
