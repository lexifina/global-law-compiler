from pathlib import Path as P
import re,subprocess,hashlib,gzip,json,time
r=P('proofs/register');d=P('compose');h=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
assert [h(x)for x in (d/'Compose.lean',d/'Priority.leanpart',d/'review5/ie.json')]==['a6b7962562972dece94839ade25ed1b6cbd70f88fbaac8e17068db9b226f79d3','5b5be7da204c5e9978f6f162d338f66cf97f161505718827204badc06b775e81','3023ff638a34b6c10fc55f4f41e4f83c2cb4fa0289eade1927dc6ed1a369f991']
raw=(d/'Compose.lean').read_text();t=(d/'Priority.leanpart').read_text();probe=(r/'PriorityProbe.txt').read_text();F=r/'PP.lean';lean=P.home()/'.elan/bin/lean';data=[]
with gzip.open(r/'priority.log.gz','wt') as o:
 def test(name,s,ok=False):
  F.write_text(s);st=time.time();p=subprocess.run([lean,'+leanprover/lean4:v4.35.0','-j1',str(F)],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=112)
  print(name,p.returncode,round(time.time()-st,2),file=o);o.write(p.stdout);o.flush();errs=re.findall(r'PP.lean:(\d+):\d+: error: ([^\n]+)',p.stdout);print(name,p.returncode,errs[:1],flush=True)
  flag=p.returncode==0;assert flag==ok and (ok or errs) and (not ok or 'sorry' not in p.stdout) and not re.search('timeout|low on memory',p.stdout),(name,p.stdout[:300]);data.append(dict(name=name,accepted=flag,sha=h(F),errors=errs))
 test('base, witness, self edge, two-cycle, underfuel',raw+t+probe,True)
 for a,b in [(').unless (sub j)',').both (sub j)'),('inhibit (resolve k)','inhibit base'),('base refs i i','base refs 0 i'),('start\n  | j','Guard.always\n  | j'),('j < i','j ≤ i'),('¬v j','v j')]:
  assert t.count(a)==1;test(a+' to '+b,raw+t.replace(a,b))
 for name in ['Backward','inhibit','Stable','truth','resolve']:
  u=t.replace('def '+name,'opaque '+name,1)
  # for recursive definition hide implementation after termination checking instead
  if name in ['resolve','inhibit']:
   u=t.replace('def '+name,'private def impl'+name,1);i=u.index('private def impl'+name);j=u.index('\n\n',i);u=u[:i]+u[i:j].replace('('+name+' ','(impl'+name+' ')+'\nopaque '+name+ (' (sub : Nat → Guard) (start : Guard) : List Nat → Guard := implinhibit sub start' if name=='inhibit' else ' : Nat → Nat → Guard := implresolve base refs')+u[j:]
  test('hide '+name,raw+u)
 flip=raw.replace('ρ.bit k = true','ρ.bit k = false')
 test('shared sign convention for flag; unchanged bound interpretation',flip+t)
 both=flip.replace('yes k => a.bit k = true','yes k => a.bit k = false').replace('no k => a.bit k = false','no k => a.bit k = true')
 test('shared sign convention for flag and bounds; no external case',both+t,True)
 test('shared sign convention for flag and bounds; held guard interface',both+t+probe)
 F.unlink()
(r/'priority.json').write_text(json.dumps(dict(tests=data,probe=h(r/'PriorityProbe.txt'),source=h(d/'review5/ie.json'),lean=h(d/'Compose.lean'),part=h(d/'Priority.leanpart')),indent=1))
