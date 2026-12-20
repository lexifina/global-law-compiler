import Audit
open Lean Elab Command Meta
namespace Live

-- Only explicit outer Pi nodes; a negation in the conclusion is not a premise.
-- Construct an existential with the identical dependent domains, ending in True.
partial def premises (e : Expr) : MetaM Expr := do
  match e with
  | .forallE n d b _ =>
    let u ← getLevel d
    let body ← withLocalDeclD n d fun x => do
      let q ← premises (b.instantiate1 x)
      mkLambdaFVars #[x] q
    return mkApp2 (mkConst ``Exists [u]) d body
  | _ => return mkConst ``True

elab "canApply% " t:ident : term => do
  let n ← realizeGlobalConstNoOverloadWithInfo t
  let ci ← getConstInfo n
  unless ci.levelParams.isEmpty do throwError "only monomorphic profiles"
  premises ci.type

elab "#assert_live " t:ident " via " w:ident : command => do
  let n ← liftCoreM (realizeGlobalConstNoOverloadWithInfo t)
  let wn ← liftCoreM (realizeGlobalConstNoOverloadWithInfo w)
  let env ← getEnv
  let .thmInfo th ← LawAudit.statement env n | throwError "expected theorem"
  let .thmInfo cert ← LawAudit.statement env wn | throwError "expected certificate"
  unless th.levelParams.isEmpty && cert.levelParams.isEmpty do throwError "polymorphic"
  if th.type.getForallBody.isConstOf ``False then throwError "refutation only, not live: {n}"
  let want ← liftTermElabM <| premises th.type
  unless Expr.equal want cert.type do throwError "wrong domain for {n}"
end Live
