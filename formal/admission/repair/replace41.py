import re,json,hashlib,subprocess,sys,os
from pathlib import Path as P
D={}; cases=[]; keys=[];answers=[];consumers={}
for line in P('pre41.sha').read_text().splitlines():
 h,p=line.split();b=P('src/'+p[6:] if p.startswith('../') and 'check' not in sys.argv else p).read_bytes()
 assert hashlib.sha256(b).hexdigest()==h
 if p.endswith('json'):continue
 for name,expr,sign in re.findall(r'^theorem (q_\w+) : verifiedClaim (\(.*\)) (true|false) := by$',b.decode(),re.M):
  key=p[6:]+':'+name
  assert key not in keys
  keys.append(key);cases.append(expr);answers.append(sign)
  consumers[key]=[p[6:]+':checked',expr.split(' ')[0][1:],hashlib.sha256(expr.encode()).hexdigest()]
assert len(cases)==177
spec='''import Juris
open Juris
namespace Observe41
-- A test adapter; no theorem credit. Neither Boolean nor sign comparison supplied.
structure Reading (P : Prop) where
  bit : Bool
  sound : bit = true ↔ P

def read {b : Bool} {P : Prop} (proof : b = true ↔ P) : Reading P := ⟨b, proof⟩

theorem interpret {P : Prop} (r : Reading P) : (if r.bit then P else ¬ P) := by
  rcases r with ⟨b, e⟩
  cases b <;> simp [← e]
#print axioms interpret
'''
unique=list(dict.fromkeys(cases))
for i,c in enumerate(unique):
 spec+=f'#eval (read {c}).bit\n'
spec+='end Observe41\n'
if 'check' not in sys.argv:
 # gate comparison is external and is made only after the adapter returns.
 cp=subprocess.run(['tool/bin/lean','-j1','--stdin'],input=spec,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=56)
 if cp.returncode:print(cp.stdout[:550]);sys.exit(1)
 lines=cp.stdout.splitlines();print(lines[0]);assert lines[0].startswith("'Observe41.interpret' depends on axioms: [propext") and not any(x in lines[0] for x in ['sorry','native']); assert len(lines)==len(unique)+1
 P('adapter41.lean').write_text(spec);P('answers41.log').write_text(cp.stdout)
assert spec==P('adapter41.lean').read_text()
m=dict(zip(unique,P('answers41.log').read_text().splitlines()[1:],strict=True));got=[m[c] for c in cases]
assert set(got)=={'true','false'} and got==answers
for i in range(len(keys)):
 broken=answers.copy(); broken[i]='true' if answers[i]=='false' else 'false';assert [j for j in range(len(keys))if got[j]!=broken[j]]==[i]
if 'check' in sys.argv:
 IDs={x['id']:x['kernel'] for x in json.load(open('routes14.json'))if x['code']=='L003'}
 other=json.load(open('key35.json'))[0];assert len(IDs)==102 and len(other)==75 and set(IDs)|set(other)==set(keys)
 for key,f in IDs.items():assert f==consumers[key][1]
 for i,k in enumerate(keys):consumers[k].extend([unique.index(cases[i]),got[i],14 if k in IDs else 35])
 data=json.dumps(consumers,sort_keys=True,separators=(',',':'))+'\n'
 if 'emit' in sys.argv:P('consumers41.json').write_text(data)
 assert P('consumers41.json').read_text()==data
print(len(unique),len(keys),got.count('true'),got.count('false'))
