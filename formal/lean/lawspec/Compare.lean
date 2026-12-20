import Lean
open Lean
namespace Move

def load (dir : String) (mod : Name) : IO Environment := do
  searchPathRef.set [⟨dir⟩, ← getLibDir (← findSysroot)]
  importModules #[{ module := mod }] {}

def check (ok : Bool) (reason : String) : IO Unit :=
  unless ok do throw (IO.userError reason)

def origin (env : Environment) (n : Name) : IO Name := do
  let some i := env.getModuleIdxFor? n | throw (IO.userError s!"no owner {n}")
  return env.header.moduleNames[i]!

def builtinModule (m : Name) := (`Init).isPrefixOf m || (`Std).isPrefixOf m

def rehome (n : Name) :=
  if n == `Juris.rup.match_6 then `Juris.enumerate.match_1 else n

def canonical (rename : Name → Name) : Expr → Expr
  | .forallE _ t b bi => .forallE .anonymous (canonical rename t) (canonical rename b) bi
  | .lam _ t b bi => .lam .anonymous (canonical rename t) (canonical rename b) bi
  | .letE _ t v b i => .letE .anonymous (canonical rename t) (canonical rename v) (canonical rename b) i
  | .app f x => .app (canonical rename f) (canonical rename x)
  | .const n us => .const (rename n) us
  | .mdata d x => .mdata d (canonical rename x)
  | .proj s i x => .proj s i (canonical rename x)
  | e => e

def compareExpr (n : Name) (role : String) (a b : Expr) : IO Unit := do
  if Expr.equal a b then return
  let c := canonical id b
  let renamed := !Expr.equal (canonical id a) c
  check (Expr.equal (canonical rehome a) c) s!"difference {n}/{role}"
  IO.eprintln s!"{n}\t{role}\t{if renamed then "shared-matcher" else "binder-labels"}"

def pairDecl (x y : ConstantInfo) : IO (String × Array Name) := do
  let n := x.name
  let msg := s!"declaration {n}"
  check (rehome n == y.name && x.levelParams == y.levelParams) msg
  check (!(x.isUnsafe || y.isUnsafe || x.isPartial || y.isPartial)) msg
  compareExpr n "type" x.type y.type
  let deps := x.type.getUsedConstants
  match x, y with
  | .thmInfo _, .thmInfo _ => return ("statement", deps)
  | .defnInfo a, .defnInfo b =>
    check (a.hints == b.hints && a.safety == b.safety && a.all.map rehome == b.all) msg
    compareExpr n "body" a.value b.value
    return ("definition", deps ++ a.value.getUsedConstants ++ a.all.toArray)
  | .inductInfo a, .inductInfo b =>
    check (a.numParams == b.numParams && a.numIndices == b.numIndices && a.ctors == b.ctors &&
      a.all == b.all && a.numNested == b.numNested && a.isRec == b.isRec &&
      a.isReflexive == b.isReflexive) msg
    return ("inductive", deps ++ (a.all ++ a.ctors).toArray)
  | .ctorInfo a, .ctorInfo b =>
    check (a.induct == b.induct && a.cidx == b.cidx && a.numParams == b.numParams &&
      a.numFields == b.numFields) msg
    return ("constructor", deps.push a.induct)
  | .recInfo a, .recInfo b =>
    check (a.all == b.all && a.numParams == b.numParams && a.numIndices == b.numIndices &&
      a.numMotives == b.numMotives && a.numMinors == b.numMinors && a.k == b.k &&
      a.rules.length == b.rules.length) msg
    let mut refs := deps ++ a.all.toArray
    for (l,r) in a.rules.zip b.rules do
      check (l.nfields == r.nfields && l.ctor == r.ctor) msg
      compareExpr n "recursor" l.rhs r.rhs
      refs := (refs.push l.ctor) ++ l.rhs.getUsedConstants
    return ("recursor", refs)
  | _, _ => throw (IO.userError s!"unexpected kind {n}")

def compare (old new : Environment) : IO Unit := do
  let mut pending : Array (Name × String × Name) := #[]
  for line in ← IO.FS.lines "names.tsv" do
    let [n,k,m] := line.splitOn "\t" | throw (IO.userError "name list")
    pending := pending.push (n.toName,k,m.toName)
  check (pending.size == 174) "root count"
  let mut seen : NameSet := {}
  let mut i := 0
  let mut done := 0
  let mut external := 0
  while i < pending.size do
    let (n,role,unit) := pending[i]!
    i := i+1
    if seen.contains n then
      check (role == "dependency") s!"duplicate {n}"
      continue
    seen := seen.insert n
    let a ← origin old n
    let b ← origin new (rehome n)
    if role != "dependency" then check (a == unit) s!"wrong source {n}"
    if builtinModule a then
      check (a == b) s!"different kit origin {n}"
      external := external + 1
      continue
    check (!builtinModule b) s!"changed owner {n}"
    let some x := old.find? n | throw (IO.userError s!"missing old {n}")
    let some y := new.find? (rehome n) | throw (IO.userError s!"missing new {n}")
    let (kind,refs) ← pairDecl x y
    if role == "theorem" then
      check (kind == "statement" && b == (if a == `Replay then `CertificateTheorems else `GeneralTheorems)) s!"proof target {n}"
    else check ([`Library,`Civil,`Sequence,`Cells,`Certificates].contains b) s!"definition target {n}"
    done := done + 1
    IO.println s!"{n}\t{role}\t{a}\t{b}\t{kind}\t{rehome n}\t{String.intercalate "," ((refs.toList.eraseDups.mergeSort Name.quickLt).map (·.toString))}"
    for c in refs do pending := pending.push (c,"dependency",.anonymous)
  check (done == 255 && external == 161) "dependency counts"
  IO.println s!"checked\t{done}\tkit\t{external}"
end Move

def main : IO Unit := do
  let a ← Move.load "old" `Replay
  let b ← Move.load "new" `CertificateTheorems
  Move.compare a b
