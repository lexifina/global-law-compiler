'''Pinned application profile S. Only the auditor may freeze a reviewed build.'''
from Sab import *
import subprocess as sp,time
from q import assess
base=P.home()/'.elan/toolchains/leanprover--lean4---v4.35.0';profile='RuleSpan.S.v1';manifest=R/'sealS.sha';reader=s.parent/'repair/span-reader.md'
nums=['%02d'%i for i in range(1,11)];mods='RuleSpan Packet SpanProof AttacksS Consumer Streams AppsS Twins'.split()
def sha(f):return H(P(f).read_bytes())
def J(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'))
def pins():
 f=s/'spanS.sha';assert sha(f)=='9a385c79ce0eda1cd3a1fc137a38326b70f78d256ec71c5c48dfea452ac073e3'and sha(reader)=='0c1808b81d300d4e1347a4f2292b9be1f8918653459effc2e5b51273c71ca2f6'
 L=[f,reader]+[R/x for x in 's45.py Sab.py dropS.txt rsraw.py rawS.json rsraw.log replayS.sh replayS.log alignS.md gateS.py'.split()]+[x for x in g.rglob('*')if x.is_file()]
 for line in f.read_text().splitlines():
  h,n=line.split('  ');L.append(s/n);assert sha(s/n)==h
  if n.endswith('.lean'):assert sha(g/n)==h
 for row in (R/'rsraw.log').read_text().splitlines():
  cc,h,_=row.split();p=P('/data/lint/index')/cc/'provisions.parquet';assert sha(p)==h;L.append(p)
 assert sha(R/'rawS.json')=='1bb7e1c087e47c48245fb549c36a133628b93ea7b010b2d7d9e426cff79116c3'
 L+=[base/'bin'/x for x in ['lean','leanchecker']];lib=base/'lib/lean'
 for name in ('Init','Std'):
  L+=list(lib.glob(name+'.olean*'))+[p for p in (lib/name).rglob('*')if p.is_file()and('.olean'in p.name or p.suffix=='.ir')]
 L+=list(lib.glob('*.so*'));return sorted(set(L))
def verify():
 assert [l.split('  ')[1]for l in manifest.read_text().splitlines()]==list(map(str,pins()))
 assert not sp.run(['sha256sum','-c','--strict','--status',str(manifest)],timeout=25).returncode
 assert all(not re.search(r'\b(native_decide|sorry|axiom|admit|unsafe|partial|run_cmd)\b',f.read_text())for f in g.rglob('*.lean'))
def lean(d,args,t,rc=0):
 p=sp.run([str(base/'bin'/args[0]),*args[1:]],timeout=t,cwd=d,env=dict(HOME=str(P.home()),PATH=str(base/'bin')+':/usr/bin:/bin',LEAN_PATH='.',LEAN_NUM_THREADS='1'),capture_output=True);assert p.returncode==rc,(p.returncode,p.stderr[:120]);return p.stdout+p.stderr
def kernel(payload):
 v=lean(g,['lean','-j1','Probe.lean'],15);assert v==(g/'Probe.log').read_bytes()
 for k in nums:
  assert (f'RuleSpan.span{k} : ∀ (xs : List RuleSpan.Piece), RuleSpan.S{k} xs\n'+f"'RuleSpan.span{k}' depends on axioms: [propext, Classical.choice, Quot.sound]").encode()in v
 a,b,c=build();assert a==(g/'Sab.lean').read_text()and c==(g/'Twins.lean').read_text()
 l=lean(g,['lean','-j1','Sab.lean'],25,1).decode();hits=set();assert l==(g/'Sab.log').read_text()
 for x in l.splitlines():
  if 'error:'not in x:continue
  m=re.match(r'Sab.lean:(\d+):\d+: error: (.*)',x);assert m,x
  name,=[n for n,(lo,hi)in b.items()if lo<=int(m[1])<=hi];hits.add(name)
 assert hits==set(b) and len(b)==20
 p=lean(g,['leanchecker','--verbose',*mods],44).decode();assert sorted(p.splitlines())==sorted('replaying '+n for n in mods)
 assert lean(g,['lean','-j1','--run','RunS.lean'],25)==payload
def graphcheck(d,a,b):
 memo={};active=set()
 def anc(n):
  if n not in memo:
   assert n not in active;active.add(n);memo[n]=set.union({n},*(anc(x)for x in d[n]));active.remove(n)
  return memo[n]
 for n in d:anc(n)
 assert anc(a)&anc(b)=={'selected inputs'} and anc('producer claim')&anc('blind claim')=={'typed statement'}
def card(k):
 assert k in nums;scope=(s/'plainS.md').read_text();q=(g/'Packet.lean').read_text().split('def S'+k)[1].split('\n\n')[0];name='RuleSpan.span'+k;source=s/'SpanProof.lean';tw=(g/'Twins.lean').read_text();a=tw.split('theorem w'+k)[1].split('\ntheorem w')[0].split('-- S03: remove')[0].strip();db=list(map(json.loads,gzip.open(s/'inputs.gz')))
 graph={'selected inputs':[],'typed statement':[],'annotations':['selected inputs'],'Lean execution':['annotations'],'audit positions':['selected inputs'],'audit output':['audit positions'],'comparison':['Lean execution','audit output'],'producer claim':['typed statement'],'blind claim':['typed statement']}
 return dict(profile=profile,kind='Lean',key=k,id=str(source)+':'+name,manifest=sha(manifest),alignment=sha(R/'alignS.md'),source=sha(source),statement=f'{name} : ∀ xs : List Piece, S{k} xs\ndef S{k}'+q,quantifiers=scope.splitlines()[0],plain=next(l for l in scope.splitlines()if l.startswith(k+'.')),blind=next(l for l in reader.read_text().splitlines()if l.startswith('S'+k+'.')),refutation='One violation even at an empty input suffices. Concrete changed function falsified by the checked twin.',witness={stream:dict(source=db[idx]['source'],ordinal=db[idx]['ordinal'],fileSHA=db[idx]['file_sha']) for stream,idx in [('s0',0),('s92',42)]},twin='proofs/register/rs/Twins.lean: theorem w'+k+' '+a,graph=graph,extracted='proof-standard spans.py and apps.py: 105 original calls; no reading credited',checked='proof-audit from held decoded bytes (rsraw, s45, Sab, gateS); proof-repair blind statement reader',used='Consumer.diagnostic → HBR (RunS, got.gz), AppsS.t*_'+k+' compiled separately. No legal interpretation.')
def gradeS(obj):
 t=time.monotonic();verify();c=obj['card'];k=c['key'];ref=card(k)
 if J(c)!=J(ref) or obj['program']!=P(ref['id'].split(':')[0]).read_bytes().decode():return dict(codes=['L001','PROFILE-MISMATCH'],result='FAIL',quality=assess('lean',{},['L001']))
 graphcheck(c['graph'],'Lean execution','audit output');cov,cases,pay=check();assert len(cases)==105 and all(cases[key][1]==v['source']['sha256']for key,v in c['witness'].items());kernel(pay)
 ok=dict.fromkeys('L001 L002 L003 L004 L005 L006 L012 L015 L016 witness fault audit unique no_sorry axioms no_native substantive general faithful necessary runs kernel'.split(),True);q=assess('lean',ok);assert q['excellent']
 return dict(id=c['id'],profile=profile,manifest=c['manifest'],claim=H(J(c).encode()),result='PASS',codes=[],quality=q,evidence=dict(applied=len(cases),premises=0,innerDrops={'03':1,'09':2,'10':2}.get(k,0),rechecked=mods,attack='Hostile.w'+k,opaqueWrongBlocked=20,originalsAndControls=cov,output=H(pay),seconds=round(time.monotonic()-t,3)))
