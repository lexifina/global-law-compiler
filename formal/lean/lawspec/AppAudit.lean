import Audit
open Lean Elab Command
namespace LawAudit

-- Check direct *proof terms*, not imports or theorem names in source comments.
elab "#assert_use " app:ident " via " p:ident " and " q:ident " and " a:ident : command => do
  let n ← liftCoreM (realizeGlobalConstNoOverloadWithInfo app)
  let env ← getEnv
  let .thmInfo t ← statement env n | throwError "not theorem"
  if t.type.isForall then throwError "conditional application"
  for s in [p,q,a] do
    let name ← liftCoreM (realizeGlobalConstNoOverloadWithInfo s)
    unless t.value.getUsedConstants.contains name do throwError "no direct use of {name} in {n}"

elab "#assert_entry " n:ident : command => do
  let name ← liftCoreM (realizeGlobalConstNoOverloadWithInfo n)
  let env ← getEnv
  unless (moduleOf? env name).any (checked.getState env |>.contains) do throwError "foreign entry"
  for why in codeProblems env name do throwError "{why}"
end LawAudit
