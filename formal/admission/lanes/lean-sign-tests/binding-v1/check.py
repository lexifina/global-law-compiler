"""Reconcile the held fixture sources, prior decisions, replay and new attacks."""
import os,subprocess,tempfile
from guard import *
RUN='proofimp-lean-20261217-1425'
SEAL='26044a642fc3a984f708de501d450546fede2f39bb35a62fd9060b46efffdede'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def pins():
 assert sha('pins')==SEAL
 for d,seal in [('.','pins'),('trial','../trial.sha')]+[('../'+x+'-v1','SHA256SUMS') for x in ['sign-attacks','basis','reading']]:
  subprocess.run(['sha256sum','--quiet','-c',seal],cwd=d,check=True)
def live():
 files=[F/p for p in ['Control.lean','validation/Approved.lean','events/Results.lean']]
 for p in files:assert p.read_bytes()==(P/p.name).read_bytes()
 assert not guard(files) and not guard(['trial/Order.lean'],True)
 bad=guard(['trial/Swap.lean'],True)
 assert collections.Counter(map(tuple,bad.values()))=={('arguments','exact'):132,('arguments','sign','exact'):45}
 return bad

def rebuilt(r,pairs):
 base=P.parent/'result';extra=['Swap','Order']
 assert {p.name for p in r.iterdir()}=={p.name for p in base.iterdir()}|{v for m in extra for v in (m+'.log','kernel.'+m)}
 for p in base.iterdir():
  q=r/p.name
  if p.name=='objects':
   # Only require the expected set of 20 objects; absolute build path may differ.
   def objs(f):return sorted(row.split()[1] for row in f.read_text().splitlines())
   assert len(objs(q))==20 and objs(q)==objs(p)
  elif p.name.startswith('kernel'):assert sorted(q.read_bytes().splitlines())==sorted(p.read_bytes().splitlines())
  else:assert q.read_bytes()==p.read_bytes(),p.name
 for m in extra:
  assert (r/('kernel.'+m)).read_text().splitlines()==['replaying '+m]
  assert not re.search(r'sorry|native_decide|^axiom |^unsafe ',Path('trial',m+'.lean').read_text(),re.M)
  content=(r/(m+'.log')).read_text()
  query=r"'([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)\n"
  got=re.findall(query,content);assert not re.sub(query,'',content)
  assert sorted(t for t,_ in got)==sorted(['checked']+['q_'+h for h in pairs])
  for t,deps in got:
   assert not deps or set(map(str.strip,deps.split(',')))<={'Classical.choice','Quot.sound','propext'}

def make():
 pins()
 for d,p in [('basis','check'),('reading','review')]:
  subprocess.run([sys.executable,'-B',p+'.py'],cwd='../'+d+'-v1',check=True,stdout=subprocess.DEVNULL)
 bad=live();summary,pairs,cases=run();out,rows=load()
 for m,text in cases.items():assert text.encode()==Path('trial',m+'.lean').read_bytes()
 for f,v in [('prediction',summary),('pairs',pairs)]:assert js(v)+'\n'==Path('trial',f+'.json').read_text()
 misplaced=input_challenge(pairs)
 assert sum(misplaced.values())==2496 and all(v==summary["counts"][k] for k,v in misplaced.items())
 summary["input_body_rejected"]=misplaced
 rebuilt(Path(sys.argv[2]) if len(sys.argv)==3 else Path('result'),pairs)
 prior={r['original_id']:r for r in map(json.loads,Path('../sign-attacks-v1/status.jsonl').read_text().splitlines())}
 uses=collections.Counter(d['closest'] for d in rows.values());assert len(uses)==30
 records=[];erasures=collections.Counter()
 for i,d in rows.items():
  m,h=i;p=pairs[h];a=prior[d['original_id']];k,x,b=out[i][2]
  assert d['before']==d['after'] and d['before']['q']==0 and d['before']['failed'] and d['test_q'] is None
  assert not d['admission_requested'] and d['disposition']=='retired'
  assert a['affirm'] is b and a['reverse_rejected'] and a['swap_rejected']
  erased=': verifiedClaim ('+a['erase_call']+') '+str(b).lower()
  e=check((i,out[i]),i,erased)
  assert e['valid']==(a['erased_observed']==b) and e['operator'] and e['sign']
  erasures['same' if e['arguments'] else ('silent' if e['valid'] else 'changed_sign')]+=1
  assert (p['probe_kind']=='silent')==('sign' not in bad[h])
  dx=d['reading']['diagnostics'].copy();assert len(dx)==19
  dx['L015']='Bound to '+('generated control; sign follows pair position.' if m=='Control' else 'canonical packet and routing result; no external authentication.')
  dx['L018']='Exact module bytes matched; origin outside held data unchecked.'
  dx['L019']+=' Operand guard: '+('no typed change' if e['arguments'] else 'rejected')+'.'
  reviews=dict(faithfulness=['block',dx['L015']+' Not evidence for a fact outside the fixture.'],
    reuse=['block',f"Use {d['closest']} ({uses[d['closest']]} occurrences); do not add a literal instance as a theorem."],
    generality=['block','No variables to quantify or input hypotheses to weaken. '+dx['L016']],
    robustness=['changes needed','Reordering passed. Signed donor still proved under this ID; external guard necessary.'],
    scope=d['reading']['reviews']['scope'])
  row={f:d[f] for f in ('original_id','new_id','kind','claim','closest','before','after','after_scope','test_q','disposition','reason','canonical','admission_requested')}
  row.update(producer=RUN,parent_row_sha=digest(d),diagnostics=dx,producer_only=reviews,
   change='Retain plain test; verify fixture digest, projection and sign separately. Challenge ID binding with valid declarations.',
   binding=dict(fixture=h,typed_sha=p['typed_sha'],paired=len(sum(p['pairs'].values(),[])),
    swaps={k:len(v) for k,v in p['pairs'].items()},probe=p['probe_source'],probe_rejection=bad[h],
    erased=e,probe_kernel=True,order_kernel=True,order_guard=True))
  records.append(js(row)+'\n')
 assert len(records)==len(prior)==177
 summary.update(run=RUN,group='lean-sign-tests',cycle=3,excellent_before=0,excellent_after=0,mean_q_before=0,mean_q_after=0,
  retired=0,prior_retired=177,errors_found=0,admissions=0,erasures=erasures,uses=uses,modules=22,axiom_queries=277+356,
  kernel_accepted={'Order':177,'Swap':177},guard_rejected={'live':0,'Order':0,'Swap':len(bad)})
 return {'summary.json':js(summary)+'\n','manifest.jsonl':''.join(records)}

def own():
 for f in ('lean-sign-tests','lean-sign-tests.lock'):
  p=Path('../../../LOCKS',f)
  assert not p.is_symlink() and p.read_text().strip()==RUN+' 2026-12-17T14:25:38Z'

def immutable():
 files=[Path(s) for s in ['bind.py','experiments.py','guard.py','check.py','rebuild.sh','README.md','pins','trial.sha']]
 files+=sorted(Path('trial').iterdir())+sorted(Path('result').iterdir())
 assert all(p.is_file() and not p.is_symlink() for p in files)
 return {str(p):sha(p) for p in files}

if __name__=='__main__':
 assert sys.argv[1:] in ([],['--seal']) or (len(sys.argv)==3 and sys.argv[1]=='--compare')
 publish=sys.argv[1:]==['--seal']
 if publish:own()
 else:subprocess.run(['sha256sum','--quiet','-c','SHA256SUMS'],check=True)
 inputs=immutable();outputs=make();pins();assert immutable()==inputs
 sums={**inputs,**{f:hashlib.sha256(v.encode()).hexdigest() for f,v in outputs.items()}}
 outputs['SHA256SUMS']=''.join(sums[f]+'  '+f+'\n' for f in sorted(sums))
 if publish:
  with tempfile.TemporaryDirectory(dir='.') as tmp:
   for f,body in outputs.items():Path(tmp,f).write_bytes(body.encode())
   for f in ('summary.json','SHA256SUMS','manifest.jsonl'):
    own();assert immutable()==inputs
    if f=='manifest.jsonl':
     live();pins();assert sha('SHA256SUMS')==sha(Path(tmp,'SHA256SUMS')) and sha('summary.json')==sums['summary.json']
    os.link(Path(tmp,f),Path(f))
 for f,body in outputs.items():assert Path(f).read_bytes()==body.encode(),f
 print('PASS 177 bindings, 2496 directed transplants, 22 modules, 633 axiom queries, historical v3 unchanged; seal',sha('SHA256SUMS'))
