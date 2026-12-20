from pathlib import Path as P
import re,json,hashlib,subprocess as sp,os,gzip,time
r=P('proofs/register');H=lambda s:hashlib.sha256(s.encode()).hexdigest();b=(r/'FMA.lean').read_text();w=P('compose/Witness.leanpart').read_text();assert H(w)=='e01f5be301c4b946e1a057ed16d1df7e96dca47d2db054385e85872cf2b87210'
def run(label,s,ok):
 p=r/'WS.lean';p.write_text(s);t=time.monotonic();a=sp.run(['timeout','110',os.path.expanduser('~/.elan/bin/lean'),'+leanprover/lean4:v4.35.0','-j1',str(p)],stdout=sp.PIPE,stderr=sp.STDOUT);l=a.stdout.decode();gzip.open(r/('ws'+label+'.log.gz'),'wb').write(a.stdout); e=[x for x in l.splitlines() if 'error:' in x];o=dict(rc=a.returncode,t=round(time.monotonic()-t,3),sha=H(s),errors=e[:3],ax=[x for x in l.splitlines() if 'axioms' in x]);print(label,o['rc'],o['t'],e[:1],flush=True);assert a.returncode==(0 if ok else 1) and (ok or len(e)>0);return o
obs={'fma':H(b),'witness':H(w)};cases={}
for env,n in re.findall(r'^example : Guard.holds (⟨[^\n]+⟩) \(fun _ => False\) (\w+) :=',b,re.M):
 d=re.search('^def '+n+' : Guard := (.*)',b,re.M)[1];cases[n]=(env,sorted(set(re.findall(r'\.flag (\d+)',d))))
assert len(cases)==22
x='namespace Compose.Lia\n#print axioms Formula.run_ok\n'
for n,(env,flags) in cases.items():
 x+=f'example : witness {n} {env} = true := by decide +kernel\n'
 for i in flags:
  e=env.replace('fun _ => true',f'fun k => decide (k ≠ {i})')
  x+=f'example : witness {n} {e} = false := by decide +kernel\n'
x+='''example : witness g0 ⟨(fun i => ([5, 1, 50, 53, 1, 0] : List Int)[i]?.getD 0),fun _ => true⟩ = false := by decide +kernel
example : witness (.unknown 1) (receipt true true) = false := by decide +kernel
example : Formula.run (receipt true true) (fun _ => true) (Guard.compile (.unknown 1)) = true := by decide +kernel
example : witness (.unless .always (.unknown 1)) (receipt true true) = true := by decide +kernel
example : Formula.run (receipt true true) (fun _ => true) (Guard.compile (.unless .always (.unknown 1))) = false := by decide +kernel
end Compose.Lia
'''
obs.update(cases=cases,probes=x.count('example :'));obs['base']=run('base',b+'\n'+w+'\n'+x,True); (r/'WS.lean').rename(r/'WSbase.lean')
a=b.split('namespace Compose.Lia')[0]; v=w.split('-- External sample')[0]+'\nend Compose\n'
for n,p,q in [('bit','=> ρ.bit i','=> !(ρ.bit i)'),('run',v[v.index('def Formula.run'):v.index('theorem Formula.run_ok')],'opaque Formula.run (ρ : Env) (c : Nat → Bool) : Formula → Bool := fun _ => false\n\n'),('hole','| .hole k => c k','| .hole k => false'),('default','g.compile.run ρ (fun _ => false)','g.compile.run ρ (fun _ => true)'),('check','def witness','opaque witness')]:
 assert v.count(p)==1
 obs[n]=run(n,a+v.replace(p,q),False)
(r/'ws.json').write_text(json.dumps(obs,indent=2)+'\n')
