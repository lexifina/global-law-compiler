"""Use only in disposable, isolated trees. Require exact target coverage.

For every package: the build, a kernel replay of every module, and an audit of every declaration of every module.
The audit fails on any axiom other than propext, Classical.choice and Quot.sound, and it needs a control for every
source theorem: the kernel must reject the theorem's own proof for a statement changed in one place."""
import os, re, subprocess, sys, tempfile, tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AUDIT = r'''import Lean
open Lean Meta

/-- Statements that differ from `e` in one place of the conclusion: a constant, a truth value, a comparison, a connective. -/
partial def places (e : Expr) : Array (Nat × Expr) :=
  let sub (xs : Array (Nat × Expr)) (k : Expr → Expr) := xs.map fun (r, x) => (r, k x)
  match e with
  | .forallE n t b i => sub (places b) (.forallE n t · i)
  | .lam n t b i => sub (places b) (.lam n t · i)
  | .letE n t v b d => sub (places b) (.letE n t v · d)
  | .mdata _ b => places b
  | .const ``Bool.true [] => #[(0, .const ``Bool.false [])]
  | .const ``Bool.false [] => #[(0, .const ``Bool.true [])]
  | .lit (.natVal k) => #[(0, .lit (.natVal (k+1)))]
  | .app f a =>
    match e.getAppFnArgs with
    | (``OfNat.ofNat, #[.const ``Nat [], .lit (.natVal k), _]) => #[(0, .lit (.natVal (k+1)))]
    | (``OfNat.ofNat, #[.const ``Int [], .lit (.natVal k), _]) => #[(0, mkApp (.const ``Int.ofNat []) (.lit (.natVal (k+1))))]
    | (``OfNat.ofNat, _) => #[]
    | (``LE.le, #[t, i, x, y]) => #[(1, mkAppN e.getAppFn #[t, i, y, x])] ++ sub (places x) (fun z => mkAppN e.getAppFn #[t, i, z, y]) ++ sub (places y) (fun z => mkAppN e.getAppFn #[t, i, x, z])
    | (``LT.lt, #[t, i, x, y]) => #[(1, mkAppN e.getAppFn #[t, i, y, x])] ++ sub (places x) (fun z => mkAppN e.getAppFn #[t, i, z, y]) ++ sub (places y) (fun z => mkAppN e.getAppFn #[t, i, x, z])
    | (``Eq, #[t, x, y]) => #[(2, mkNot e)] ++ sub (places x) (fun z => mkAppN e.getAppFn #[t, z, y]) ++ sub (places y) (fun z => mkAppN e.getAppFn #[t, x, z])
    | (``And, #[x, y]) => #[(2, mkApp2 (.const ``Or []) x y)] ++ sub (places x) (mkApp2 (.const ``And []) · y) ++ sub (places y) (mkApp2 (.const ``And []) x ·)
    | (``Or, #[x, y]) => #[(2, mkApp2 (.const ``And []) x y)] ++ sub (places x) (mkApp2 (.const ``Or []) · y) ++ sub (places y) (mkApp2 (.const ``Or []) x ·)
    | (``Iff, #[x, y]) => #[(3, mkApp2 (.const ``Iff []) x (mkNot y))] ++ sub (places x) (mkApp2 (.const ``Iff []) · y) ++ sub (places y) (mkApp2 (.const ``Iff []) x ·)
    | (``Not, #[x]) => #[(2, x)] ++ sub (places x) mkNot
    | _ => sub (places f) (.app · a) ++ sub (places a) (.app f ·)
  | _ => #[]

partial def negate : Expr → Expr
  | .forallE n t b i => .forallE n t (negate b) i
  | e => mkNot e

/-- axioms below `n` that no earlier declaration of this run already reached -/
partial def reach (env : Environment) (n : Name) : StateM (NameSet × List Name) Unit := do
  if (← get).1.contains n then return
  modify fun (s, l) => (s.insert n, l)
  let some ci := env.find? n | return
  if ci matches .axiomInfo _ then modify fun (s, l) => (s, n :: l)
  let us := ci.type.getUsedConstants ++ (ci.value? (allowOpaque := true) |>.map (·.getUsedConstants) |>.getD #[])
  for u in us do reach env u
  if let .inductInfo i := ci then for c in i.ctors do reach env c

unsafe def main (args : List String) : IO UInt32 := do
  initSearchPath (← findSysroot)
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  let mut bad := false
  for m in args do
    let mn := m.toName
    enableInitializersExecution
    let env ← importModules #[{module := mn}] {} (trustLevel := 0) (loadExts := true)
    let some idx := env.getModuleIdx? mn | throw (IO.userError s!"no module {m}")
    let mut decls := 0; let mut thms := 0; let mut killed := 0; let mut same := 0
    let mut seen : NameSet := {}
    let ctx : Core.Context := {fileName := "", fileMap := default, maxHeartbeats := 0, maxRecDepth := 100000}
    for n in env.header.moduleData[idx.toNat]!.constNames do
      let some ci := env.find? n | continue
      decls := decls + 1
      let act : MetaM (Nat × Bool × Bool) := do
        let .thmInfo v := ci | return (0, true, false)
        if (privateToUserName n).isInternalDetail || (← findDeclarationRanges? n).isNone then return (0, true, false)
        -- a changed numeral is the sharpest fault for a closed statement; under variables the kernel may count it out in unary
        let ground := (v.type.find? (·.isForall)).isNone
        let ps := (places v.type).filterMap fun (r, x) => if r > 0 then some (r, x) else if ground then some (0, x) else some (4, x)
        let ps := ps.qsort (fun a b => a.1 < b.1) |>.map Prod.snd
        -- spread the attempts over the statement; its plain negation comes last
        let k := ps.size
        let pick := if k ≤ 6 then ps else #[ps[0]!, ps[k/5]!, ps[2*k/5]!, ps[3*k/5]!, ps[4*k/5]!]
        let mut accepted := 0
        for t in pick.push (negate v.type) do
          if t == v.type then continue
          unless ← isTypeCorrect t do continue
          IO.setNumHeartbeats 0 -- the kernel limit counts from here, not from the last attempt
          let answer ← IO.lazyPure fun _ => env.addDeclCore 20000000 2000 (.thmDecl {v with name := `planted, type := t, all := [`planted]}) none
          match answer with
          | .ok _ => accepted := accepted + 1
          | .error .deterministicTimeout | .error .excessiveMemory | .error .deepRecursion | .error .interrupted => pure ()
          | .error _ => return (accepted, true, true)
        return (accepted, false, true)
      let ((), found) := (reach env n).run (seen, [])
      seen := found.1
      let wrong := found.2.filter fun a => !allowed.contains a
      let ((acc, ok, real), _) ← (act.run' {} {}).toIO ctx {env}
      if ci matches .thmInfo _ then thms := thms + 1
      if ok then killed := killed + (if real then 1 else 0) else bad := true; IO.println s!"NOCONTROL {m} {n}"
      if acc > 0 then same := same + 1; IO.println s!"SAME {m} {n} {acc}"
      unless wrong.isEmpty do bad := true; IO.println s!"AXIOM {m} {n} {wrong}"
    IO.println s!"MODULE {m} {decls} {thms} {killed} {same}"
  return if bad then 1 else 0
'''

def run(pkg,*args):
    p=subprocess.run(args,cwd=pkg,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                     env={**os.environ,'LEAN_NUM_THREADS':'2'},text=True,timeout=1500)
    if p.returncode:
        print(p.stdout[-4000:],file=sys.stderr)
        raise RuntimeError(f'{pkg.name}: {args[0]} {args[1]} failed: {p.returncode}')
    return p.stdout

def audit(pkg,modules):
    with tempfile.TemporaryDirectory() as tmp:
        prog=Path(tmp)/'Audit.lean';prog.write_text(AUDIT)
        # a few modules per process keeps the memory small; one package never holds two builds of a module at once
        groups=[modules[i:i+6] for i in range(0,len(modules),6)]
        with ThreadPoolExecutor(int(os.environ.get('AUDIT_JOBS','2'))) as pool:
            out=''.join(pool.map(lambda g:run(pkg,'lake','env','lean','--run',str(prog),*g),groups))
    rows=re.findall(r'^MODULE (\S+) (\d+) (\d+) (\d+) \d+$',out,re.M)
    if sorted(r[0] for r in rows)!=sorted(modules):raise ValueError('Audit coverage mismatch')
    n=[sum(int(r[i]) for r in rows) for i in (1,2,3)]
    print(pkg.name,'audited',len(rows),'modules',n[0],'declarations',n[1],'theorems; controls rejected',n[2],flush=True)

def verify(pkg):
    modules=tomllib.loads((pkg/'lakefile.toml').read_text())['lean_lib'][0]['roots']
    found={'.'.join(p.relative_to(pkg).with_suffix('').parts) for p in pkg.rglob('*.lean') if '.lake' not in p.parts}
    if found!=set(modules) or not found:raise ValueError('Target mismatch')
    log=run(pkg,'lake','build')
    if 'declaration uses `sorry`' in log: raise ValueError('Incomplete proof')
    print(pkg.name,'built',len(modules),flush=True)
    replay=run(pkg,'lake','env','leanchecker','-v',*modules)
    checked=re.findall(r'^replaying (\S+)',replay,re.M)
    if sorted(checked)!=sorted(modules):raise ValueError('Replay coverage mismatch '+str(found.symmetric_difference(checked))[:200])
    print(pkg.name,'replayed',len(checked),flush=True)
    audit(pkg,sorted(modules))
    if pkg.name=='juris':
        lines=run(pkg,'lake','env','lean','-j1','Audit.lean').strip().splitlines()
        if not lines:raise ValueError('Missing audit')
        for line in lines:
            if 'does not depend' in line:continue
            m=re.search(r'axioms: \[(.*)\]',line)
            if not m or set(m[1].split(', '))-{'propext','Quot.sound','Classical.choice'}:
                raise ValueError('Unexpected audit entry: '+line[:100])
        print(pkg.name,'audit',len(lines),flush=True)

if __name__=='__main__':
    dirs=([Path(p) for p in sys.argv[1:]] or sorted(Path('formal/lean').glob('*/lakefile.toml')))
    if not dirs:raise ValueError('No builds')
    failed=[]
    for d in dirs:
        try:verify(d if d.is_dir() else d.parent)
        except Exception as e:print(d,str(e),flush=True);failed.append(d)
    if failed:raise SystemExit('Failed: '+' '.join(map(str,failed)))
