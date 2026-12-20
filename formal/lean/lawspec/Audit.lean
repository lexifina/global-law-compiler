import Lean
/- Modified for lawspec, module frontier instead of package sets. Apache-2.0; see LICENSE, NOTICE. -/
open Lean Elab Command
namespace LawAudit
/-- The module that declares `c`, if it is imported. -/
def moduleOf? (env : Environment) (c : Name) : Option Name :=
  (env.getModuleIdxFor? c).bind (env.header.moduleNames[·]?)

def moduleData? (env : Environment) (m : Name) : Option ModuleData := do
  let i ← env.header.moduleNames.idxOf? m
  env.header.moduleData[i]?

/-- Every module `m` imports, directly or not. -/
def importClosure (env : Environment) (m : Name) : NameSet := Id.run do
  let mut seen : NameSet := {}
  let mut todo : List Name := [m]
  -- Each module enters `todo` at most once per importer, so this many rounds
  -- always suffice.
  for _ in [0:env.header.moduleNames.size * env.header.moduleNames.size + 1] do
    match todo with
    | [] => break
    | x :: rest =>
      todo := rest
      for imp in (moduleData? env x).map (·.imports) |>.getD #[] do
        unless seen.contains imp.module do
          seen := seen.insert imp.module
          todo := imp.module :: todo
  return seen

/-- What makes the code of `n` other than its definition, if anything. -/
def codeProblem (env : Environment) (n : Name) : Option String :=
  if (Compiler.getImplementedBy? env n).isSome then some s!"{n} has @[implemented_by]"
  else if isExtern env n then some s!"{n} has @[extern]"
  else if (getInitFnNameFor? env n).isSome then some s!"{n} has @[init]"
  else none

/-- What is wrong with a constant of a spec module, if anything. -/
def specProblem (env : Environment) (ci : ConstantInfo) : Option String :=
  let n := ci.name
  if ci.isUnsafe then some s!"{n} is unsafe"
  else codeProblem env n <|> match ci with
    | .axiomInfo _ => some s!"{n} is an axiom"
    | .opaqueInfo _ => some s!"{n} is opaque (a `partial def` or `opaque`)"
    | .quotInfo _ => some s!"{n} is a quotient primitive"
    | _ => none

/-- `m` is a module of Lean itself, whose code the build trusts. -/
def isLeanModule (m : Name) : Bool := [`Init, `Std, `Lean].any (·.isPrefixOf m)

/-- The code problems of the constants whose code `c` runs, outside Lean's own modules. A
`@[csimp]` theorem replaces a constant's code with another constant's. -/
partial def codeProblems (env : Environment) (c : Name) : Array String :=
  go [c] {} #[]
where
  go : List Name → NameSet → Array String → Array String
    | [], _, problems => problems
    | n :: todo, seen, problems =>
      if seen.contains n || (moduleOf? env n).any isLeanModule then go todo seen problems
      else
        let seen := seen.insert n
        match codeProblem env n with
        | some p => go todo seen (problems.push p)
        | none =>
          let used := match env.find? n with
            | some (.defnInfo d) => d.value.getUsedConstants
            | some (.opaqueInfo d) => d.value.getUsedConstants
            | _ => #[]
          let replaced := ((Compiler.CSimp.ext.getState env).map.find? n).map (·.toDeclName)
          go (used.toList ++ replaced.toList ++ todo) seen problems

/-- The axioms a theorem in a spec, or an implementation, may rest on. -/
def standardAxioms : List Name := [``propext, ``Classical.choice, ``Quot.sound]

-- This state is populated afresh by the audit driver. No registration in a spec.
initialize checked : EnvExtension NameSet ← registerEnvExtension (pure {}) (asyncMode := .sync)

def checkAxioms (n : Name) : CommandElabM Unit := do
  for a in ← collectAxioms n do
    unless standardAxioms.contains a do throwError "{n} depends on {a}"

def boundary (env : Environment) (m : Name) := (`Init).isPrefixOf m || (checked.getState env).contains m

elab "#assert_spec_module " m:ident : command => do
  let env ← getEnv
  let n := m.getId
  let some md := moduleData? env n | throwError "not imported: {n}"
  for imp in (importClosure env n).toList do
    unless boundary env imp do throwError "{n}: unaudited import {imp}"
  for ci in md.constants do
    if let some why := specProblem env ci then throwError "{why}"
    if ((Compiler.CSimp.ext.getState env).map.find? ci.name).isSome then
      throwError "{ci.name}: compiler substitution"
    checkAxioms ci.name
  modifyEnv fun e => checked.modifyState e (·.insert n)

def statement (env : Environment) (n : Name) : CommandElabM ConstantInfo := do
  let some ci := env.find? n | throwError "missing: {n}"
  for c in ci.type.getUsedConstants do
    unless (moduleOf? env c).any (boundary env) do throwError "{n} mentions unchecked {c}"
  checkAxioms n
  return ci

elab "#assert_statement " t:ident : command => do
  let n ← liftCoreM (realizeGlobalConstNoOverloadWithInfo t)
  let .thmInfo _ ← statement (← getEnv) n | throwError "expected theorem"

-- One unary arrow, one relation, no side hypotheses. Strong syntactic test, not defeq.
elab "#assert_implementation " c:ident " against " r:ident " via " p:ident : command => do
  let n ← liftCoreM (realizeGlobalConstNoOverloadWithInfo c)
  let rel ← liftCoreM (realizeGlobalConstNoOverloadWithInfo r)
  let pn ← liftCoreM (realizeGlobalConstNoOverloadWithInfo p)
  let env ← getEnv
  for d in [n, rel] do
    unless (moduleOf? env d).any (checked.getState env |>.contains) do throwError "unchecked: {d}"
    let .defnInfo _ ← statement env d | throwError "expected definition: {d}"
  let .thmInfo th ← statement env pn | throwError "expected proof"
  let some (.defnInfo fn) := env.find? n | throwError "expected implementation"
  let .forallE _ src (.const ``Bool []) .default := fn.type | throwError "expected A → Bool"
  let x := mkBVar 0
  let lhs := mkApp3 (mkConst ``Eq [Level.succ Level.zero]) (mkConst ``Bool) (mkApp (mkConst n) x) (mkConst ``Bool.true)
  let rhs := mkApp (mkConst rel) x
  let want := mkForall `x .default src (mkApp2 (mkConst ``Iff) lhs rhs)
  unless th.type == want do throwError "{pn}: need exactly {want}"
  for why in codeProblems env n do throwError "{why}"
  -- The four admitted domains also have a closed witness, without premises.
  unless ← liftTermElabM <| Meta.isProp src <&> (!·) do throwError "propositional input"
  let ty ← liftTermElabM <| Meta.mkAppM ``Inhabited #[src]
  unless (← liftTermElabM <| Meta.synthInstance? ty).isSome do throwError "no inhabited domain"

elab "#assert_dispatch " fn:ident mode:str " against " rel:ident " via " t:ident : command => do
  let f ← liftCoreM (realizeGlobalConstNoOverloadWithInfo fn)
  let r ← liftCoreM (realizeGlobalConstNoOverloadWithInfo rel)
  let p ← liftCoreM (realizeGlobalConstNoOverloadWithInfo t)
  let env ← getEnv
  for d in [f,r] do
    unless (moduleOf? env d).any (checked.getState env |>.contains) do throwError "unchecked: {d}"
    let .defnInfo _ ← statement env d | throwError "expected definition: {d}"
  let .thmInfo th ← statement env p | throwError "expected proof"
  let a := mkBVar 1
  let b := mkBVar 0
  let typ := mkConst ``Bool
  let result := mkApp (mkConst ``Option [.zero]) typ
  let someB := mkApp2 (mkConst ``Option.some [.zero]) typ b
  let ans := mkApp2 (mkConst f) (mkStrLit mode.getString) a
  let lhs := mkApp3 (mkConst ``Eq [.succ .zero]) result ans someB
  let rhs := mkApp2 (mkConst r) a b
  let want := mkForall `xs .default (mkApp (mkConst ``List [.zero]) (mkConst ``Int)) <|
    mkForall `b .default typ (mkApp2 (mkConst ``Iff) lhs rhs)
  unless th.type == want do throwError "{p}: dispatch must state {want}"
  for why in codeProblems env f do throwError "{why}"
end LawAudit
