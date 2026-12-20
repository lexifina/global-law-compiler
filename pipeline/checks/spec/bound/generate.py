from verify import *

def application(r):
 m=r['mode'];base=MOD[m];xs,v=fact(r);x=J(xs);b=J(v);t=comma(xs)
 if m=='week':t=comma(xs[:3])+',⟨'+str(xs[-1])+',by decide⟩'
 inp=x if m=='seq' else '('+t+')'
 src=' '.join(J(q) for q in [r['provision'],r['file'],anchors(r)])
 return f'''theorem {ID(r)} : Held.run "{m}" {src} = some ({x},{b}) ∧ {base}.packet {x} {b} ∧ ({b} = true ↔ {base}.deviation {inp}) := by
  have read : Held.read "{m}" {src} = some {x} := by decide +kernel
  have h := ({base}.sent {x} {b}).mp (by decide +kernel)
  have f : {base}.flag {inp} = {b} := by decide +kernel
  have e := {base}.correct {inp}
  rw [f] at e
  exact ⟨(Held.{m} _ _ _ _ _).mpr ⟨read,h⟩,h,e⟩
'''

def generate(rows):
 parts=[]
 for i in range(0,len(rows),40):
  name='Cases'+str(i//40);parts.append(name)
  Path(name+'.lean').write_text('import BoundTheorems\nset_option maxRecDepth 8192\nset_option maxHeartbeats 3000000\nnamespace Use\n'+''.join(map(application,rows[i:i+40]))+'end Use\n')
 t='import AppAudit\n'+''.join(f'import {n}\n' for n in parts)
 rev=Path('../Review.lean').read_text().splitlines()
 t+=''.join(l+'\n' for l in rev if l.startswith('#assert_') and not l.startswith('#assert_statement') and not l.endswith((' Library',' Certificates')))
 t+='#assert_spec_module ReadPage\n#assert_entry Held.entry\n'
 t+=''.join('#assert_statement Held.'+n+'\n#print axioms Held.'+n+'\n' for n in ['bridge',*MOD])
 for r in rows:
  m=r['mode'];base=MOD[m];name='Use.'+ID(r)
  t+=f'#assert_use {name} via {base}.sent and {base}.correct and Held.{m}\n#print axioms {name}\n'
 Path('BoundReview.lean').write_text(t)
if __name__=='__main__':generate(load())
