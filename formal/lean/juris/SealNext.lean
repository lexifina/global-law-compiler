import Lean
open Lean Elab Command
elab "#seal " id:ident " qas " target:ident : command => do
  let nm ← resolveGlobalConstNoOverload id
  let some ci := (← getEnv).find? nm | throwError "missing"
  let newName := (← getCurrNamespace) ++ target.getId
  liftCoreM <| addDecl <| .opaqueDecl { name := newName, levelParams := ci.levelParams, type := ci.type, value := mkConst nm (ci.levelParams.map mkLevelParam), isUnsafe := false }
open Meta in
elab "#probe " id:ident : command => liftTermElabM do
  let nm ← resolveGlobalConstNoOverload id
  let ci ← getConstInfo nm
  let some v := ci.value? (allowOpaque := true) | throwError "no body"
  let ns := (ci.type.getUsedConstants ++ v.getUsedConstants).toList.eraseDups
  logInfo m!"DEPS {nm} {String.intercalate "," (ns.map toString)}"
  forallTelescope ci.type fun xs _ => do
    let body := mkAppN v xs |>.headBeta
    for x in xs do
      if ← isProp (← inferType x) then
        let n := (← x.fvarId!.getDecl).userName
        logInfo m!"HYP {nm} {n} {body.containsFVar x.fvarId!}"
