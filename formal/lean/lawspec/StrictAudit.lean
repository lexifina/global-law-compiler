import AppAudit
import BoundTheorems
open Lean Elab Command
namespace LawAudit

-- No argument for values, sign, propositions, or labels of supporting theorems.
-- Compute from source strings and require the same closed claim, not a convertible type.
def target (m key digest : String) (ss : List String) (xs : List Int) (b : Bool) : CommandElabM Expr := do
  let texts := (ss.map Syntax.mkStrLit).toArray
  if xs.any (· < 0) then throwError "negative value"
  let ns := (xs.map fun x => Syntax.mkNumLit (toString x.toNat)).toArray
  let x ← `([$ns,*])
  let bit ← if b then `(true) else `(false)
  let lhs ← `(Held.run $(Syntax.mkStrLit m) $(Syntax.mkStrLit key) $(Syntax.mkStrLit digest) [$texts,*] = some ($x,$bit))
  let claim ← match m,ns.toList with
  | "seq",_::_::_ => `($lhs ∧ Numbering.packet $x $bit ∧ ($bit = true ↔ Numbering.deviation $x))
  | "band",[a,h,c,d] => `($lhs ∧ Bounds.packet $x $bit ∧ ($bit = true ↔ Bounds.deviation ($a,$h,$c,$d)))
  | "cal",[y,k,d] => `($lhs ∧ Calendar.packet $x $bit ∧ ($bit = true ↔ Calendar.deviation ($y,$k,$d)))
  | "week",[y,k,d,w] => `($lhs ∧ Week.packet $x $bit ∧ ($bit = true ↔ Week.deviation ($y,$k,$d,⟨$w,by decide⟩)))
  | _,_ => throwError "shape"
  liftTermElabM do
    let e ← Term.elabType claim
    Term.synthesizeSyntheticMVarsNoPostponing
    let t ← instantiateMVars e
    if t.hasMVar || t.hasFVar || t.hasLooseBVars then throwError "unresolved variable"
    return t

elab "#assert_bound " decl:ident " from_source " origin:str mode:str key:str sha:str " [" words:str,* "]" : command => do
  let owner := origin.getString
  let m := mode.getString
  unless (["CFR-Para","CFR-Table","UK-Lex","cfr","proof-audit"] : List String).contains owner do
    throwError "unregistered issuer"
  let n ← liftCoreM (realizeGlobalConstNoOverloadWithInfo decl)
  let .thmInfo t ← statement (← getEnv) n | throwError "not a theorem"
  let ss := words.getElems.toList.map (·.getString)
  let some (xs,b) := Held.run m key.getString sha.getString ss | throwError "source or guards not satisfied"
  let expected ← target m key.getString sha.getString ss xs b
  unless t.type == expected do throwError "not exact closed source result: {n}"
  let (u,v,w) ← match m with
    | "seq" => pure (``Numbering.sent,``Numbering.correct,``Held.seq)
    | "band" => pure (``Bounds.sent,``Bounds.correct,``Held.band)
    | "cal" => pure (``Calendar.sent,``Calendar.correct,``Held.cal)
    | "week" => pure (``Week.sent,``Week.correct,``Held.week)
    | _ => throwError "unsupported"
  for d in [u,v,w] do
    unless t.value.getUsedConstants.contains d do throwError "missing proof dependency {d}"
end LawAudit
