import Init
namespace Page
structure Edition where
  work : String
  version : String
  digest : String
structure Day where
  year : Nat
  month : Nat
  day : Nat
structure Force where
  first : Option Day
  untilExclusive : Option Day
  qualification : String
structure Scope where
  place : String
  subject : String
  condition : String
structure Reference where
  asPrinted : String
  candidateKeys : List String
structure Span where
  label : String
  start : Nat
  stop : Nat
  literal : String
deriving BEq
structure PrintedList where
  entries : List Span
structure Range where
  lower : Span
  upper : Span
  lowerClosed : Option Bool
  upperClosed : Option Bool
inductive Reading where
  | printed
  | proposed (name : String) (changes : List (Span × String))
structure Provision where
  edition : Edition
  key : String
  force : List Force
  scope : Scope
  clauses : PrintedList
  tables : List (List Range)
  references : List (Span × Reference)
structure Assumptions where
  edition : Edition
  day : Option Day
  subject : String
  completeness : String
  reading : Reading
  uncheckedSavings : String
inductive Result (α : Type) where
  | answered (answer : α)
  | missing (why : String)
  | unfinished (stage : String)
-- No attempt to infer a binding legal effect or silently resolve a reference.
structure Step (α : Type) where
  anchor : Span
  applyRule : Assumptions → α → Result α

def applySteps {α : Type} (a : Assumptions) (steps : List (Step α)) (x : α) : Result α :=
  steps.foldl (fun r step => match r with
    | .answered v => step.applyRule a v
    | .missing s => .missing s
    | .unfinished s => .unfinished s) (.answered x)

def literalRun {α : Type} (p : Provision) (a : Assumptions) (steps : List (Step α)) (x : α) : Result α :=
  match a.reading with
  | .proposed .. => .missing "separate reading required"
  | .printed =>
    if a.edition.digest == p.edition.digest && !p.edition.digest.isEmpty &&
       steps.map (·.anchor) == p.clauses.entries && !steps.isEmpty then applySteps a steps x
    else .missing "unbound print order or edition"
end Page
