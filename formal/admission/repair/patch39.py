from pathlib import Path as P
import hashlib,subprocess,sys,os
run='run' in sys.argv; here=not os.getenv('L')
inputs=[]
for l in P('pre39.sha').read_text().splitlines():
 h,p=l.split(); data=(P('src')/p[6:] if run and here else P(p)).read_bytes();assert hashlib.sha256(data).hexdigest()==h; inputs.append(data.decode())
a,b=inputs
# Fresh namespace, identical definitions, unchanged helper theorems.
a=a[:a.index('#print axioms relay_bound')].replace('namespace Macro','namespace Repair39')
a=a.replace('exact_criterion (nd : roster.Nodup)','exact_any')
a=a.replace('theorem exact_any', '''private theorem support : ∃ R : List Country, R.Nodup ∧ ∀ z, z ∈ R ↔ z ∈ roster := by
    classical
    induction roster with
    | nil => exact ⟨[], by simp, by simp⟩
    | cons x xs ih =>
      obtain ⟨ys, uniq, same⟩ := ih
      by_cases present : x ∈ ys
      · refine ⟨ys, uniq, fun z => ?_⟩
        simp only [List.mem_cons, ← same]
        exact ⟨Or.inr, fun h => h.elim (fun e => by rw [e]; exact present) id⟩
      · exact ⟨x :: ys, List.nodup_cons.mpr ⟨present, uniq⟩, by intro z; simp only [List.mem_cons, same]⟩
theorem exact_any''')
a=a.replace('  let D := roster.filter', '''  obtain ⟨R, nr, eq⟩ := support roster
  let D := R.filter''').replace('List.mem_filter, decide_eq_true_eq','List.mem_filter, eq, decide_eq_true_eq').replace('filter_sublist.nodup nd','filter_sublist.nodup nr')
a+='''
#print axioms exact_any
end Repair39
namespace Repair39
''' + b[b.index('def majority ('):b.index('#print axioms overOthers')].replace('overOthers','majority_any').replace(' (h : v ≤ t)','') + '''#print axioms majority_any
-- Concrete omitted inputs not covered by the two prior domains.
example : ¬ ([0,0] : List Nat).Nodup := by simp
example : ¬ ((1 : Nat) ≤ 0) := by decide
end Repair39
'''
p=P('Drop39.lean')
if not run:p.write_text(a);sys.exit()
assert p.read_text()==a
for tag,src in [('ok',a),('tie',a.replace('v ≥ t-v','v > t-v')),('link',a.replace('x ≠ y ∧ ∃ c','x = y ∧ ∃ c')),('distinct',a.replace('∃ l : List α, l.Nodup','∃ l : List α, True'))]:
 assert tag=='ok' or src!=a
 t=subprocess.run([os.getenv('L','tool/bin/lean'),'-j1','--stdin'],input=src,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=25)
 if tag=='ok':
  print(t.stdout[:1200],flush=True);assert t.returncode==0
  for th in ['exact_any','majority_any']:
   assert "'Repair39."+th+"' depends on axioms: [propext, Classical.choice, Quot.sound]" in t.stdout or "'Repair39."+th+"' depends on axioms: [propext, Quot.sound]" in t.stdout
 else:
  lines=[l for l in t.stdout.splitlines() if 'error' in l];print(tag,lines[:1]);assert t.returncode==1 and lines
