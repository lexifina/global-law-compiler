import Audit
open Lean Elab Command
namespace LawAudit
-- A separate outer unit. This does NOT add the IO module to the statement frontier.
elab "#assert_shell " m:ident " entry " f:ident " uses " n:ident " and " k:ident : command => do
  let env ← getEnv
  let some md := moduleData? env m.getId | throwError "missing shell"
  for imp in (importClosure env m.getId).toList do
    unless isLeanModule imp || boundary env imp do throwError "unexpected dependency {imp}"
  for ci in md.constants do
    if let some why := specProblem env ci then throwError "{why}"
    if ((Compiler.CSimp.ext.getState env).map.find? ci.name).isSome then throwError "compiler substitution"
    checkAxioms ci.name
  let entry ← liftCoreM (realizeGlobalConstNoOverloadWithInfo f)
  let mid ← liftCoreM (realizeGlobalConstNoOverloadWithInfo n)
  let leaf ← liftCoreM (realizeGlobalConstNoOverloadWithInfo k)
  for (x,y) in [(entry,mid),(mid,leaf)] do
    unless moduleOf? env x == some m.getId do throwError "outside shell: {x}"
    let some (.defnInfo d) := env.find? x | throwError "missing definition"
    unless d.value.getUsedConstants.contains y do throwError "no call from {x} to {y}"
  unless (moduleOf? env leaf).any (checked.getState env |>.contains) do throwError "unchecked calculation"
  for why in codeProblems env entry do throwError "{why}"
end LawAudit
