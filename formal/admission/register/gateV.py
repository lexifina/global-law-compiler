'''Pinned application profile V. Only the auditor may freeze a reviewed build.'''
import gateS
from Vab import *
import subprocess as sp,time
from q import assess
base=P.home()/'.elan/toolchains/leanprover--lean4---v4.35.0';profile='RuleSpan.V.v1';manifest=R/'sealV.sha';reader=s.parent/'repair/readingV.txt'
nums=['%02d'%i for i in range(1,11)];mods='RuleSpan Packet SpanProof AttacksS Consumer Streams MaskV PacketV MaskProof AttacksV ConsumerV AppsV Twins'.split()
def sha(f):return H(P(f).read_bytes())
def J(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'))
def pins():
 gateS.verify()
 f=s/'maskV.sha';assert sha(f)=='ae5a962388b63c05acc3584ae8e3307dac05a69f075e7cbcc162a3854ffa140e'and sha(reader)=='3723c49cea654dc11a48ee57376ebfb8d160daf4228fada8bc00e1ce86f21ee5'
 L=[f,gateS.manifest]+[R/x for x in 'v48.py Vab.py dropV.txt replayV.sh replayV.log alignV.md gateV.py'.split()]+[x for x in g.rglob('*')if x.is_file()]
 for line in f.read_text().splitlines():
  h,n=line.split('  ');L.append(s/n);assert sha(s/n)==h
  if n.endswith('.lean'):assert sha(g/n)==h
 for name in 'RuleSpan Packet SpanProof AttacksS Consumer Streams'.split():
  n=name+'.lean';assert sha(g/n)==sha(gateS.g/n)
 return sorted(set(L))
def verify():
 assert [l.split('  ')[1]for l in manifest.read_text().splitlines()]==list(map(str,pins()))
 assert not sp.run(['sha256sum','-c','--strict','--status',str(manifest)],timeout=25).returncode
 assert all(not re.search(r'\b(native_decide|sorry|axiom|admit|unsafe|partial|run_cmd)\b',f.read_text())for f in g.rglob('*.lean'))
def lean(d,args,t,rc=0):
 p=sp.run([str(base/'bin'/args[0]),*args[1:]],timeout=t,cwd=d,env=dict(HOME=str(P.home()),PATH=str(base/'bin')+':/usr/bin:/bin',LEAN_PATH='.',LEAN_NUM_THREADS='1'),capture_output=True);assert p.returncode==rc,(p.returncode,p.stderr[:120]);return p.stdout+p.stderr
def kernel(payload):
 v=lean(g,['lean','-j1','Probe.lean'],15);assert v==(g/'Probe.log').read_bytes()
 for k in nums:
  assert (f'RuleSpan.mask{k} : ∀ (xs : List RuleSpan.Piece), RuleSpan.M{k} xs\n'+f"'RuleSpan.mask{k}' depends on axioms: [propext, Classical.choice, Quot.sound]").encode()in v
 a,b,c=build();assert a==(g/'Sab.lean').read_text()and c==(g/'Twins.lean').read_text()
 l=lean(g,['lean','-j1','Sab.lean'],25,1).decode();hits=set();assert l==(g/'Sab.log').read_text()
 for x in l.splitlines():
  if 'error:'not in x:continue
  m=re.match(r'Sab.lean:(\d+):\d+: error: (.*)',x);assert m,x
  name,=[n for n,(lo,hi)in b.items()if lo<=int(m[1])<=hi];hits.add(name)
 assert hits==set(b) and len(b)==20
 p=lean(g,['leanchecker','--verbose',*mods],44).decode();assert sorted(p.splitlines())==sorted('replaying '+n for n in mods)
 assert lean(g,['lean','-j1','--run','RunV.lean'],25)==payload
def graphcheck(d,a,b):
 memo={};active=set()
 def anc(n):
  if n not in memo:
   assert n not in active;active.add(n);memo[n]=set.union({n},*(anc(x)for x in d[n]));active.remove(n)
  return memo[n]
 for n in d:anc(n)
 assert anc(a)&anc(b)=={'selected inputs'} and anc('producer claim')&anc('blind claim')=={'typed statement'}
def card(k):
 assert k in nums;scope=(s/'plainV.md').read_text();q=(g/'PacketV.lean').read_text().split('def M'+k)[1].split('\n\n')[0];name='RuleSpan.mask'+k;source=s/'MaskProof.lean';tw=(g/'Twins.lean').read_text();a=tw.split('theorem w'+k)[1].split('\ntheorem w')[0].split('-- M07 drop')[0].strip();db=list(map(json.loads,gzip.open(s/'inputs.gz')))
 graph={'selected inputs':[],'typed statement':[],'annotations':['selected inputs'],'Lean execution':['annotations'],'audit positions':['selected inputs'],'audit output':['audit positions'],'comparison':['Lean execution','audit output'],'producer claim':['typed statement'],'blind claim':['typed statement']}
 return dict(profile=profile,kind='Lean',key=k,id=str(source)+':'+name,manifest=sha(manifest),alignment=sha(R/'alignV.md'),source=sha(source),statement=f'{name} : ∀ xs : List Piece, M{k} xs\ndef M{k}'+q,quantifiers=scope.splitlines()[1],plain=next(l for l in scope.splitlines()if l.startswith(k+'.')),blind=next(l for l in reader.read_text().splitlines()if l.startswith('M'+k+' ')),refutation='One violation even at an empty input suffices. Concrete changed function falsified by the checked twin.',witness={stream:dict(source=db[idx]['source'],ordinal=db[idx]['ordinal'],fileSHA=db[idx]['file_sha']) for stream,idx in [('s0',0),('s92',42)]},twin='proofs/register/rv/Twins.lean: theorem w'+k+' '+a,graph=graph,extracted='proof-standard spans.py and appsV.py: 105 original calls; no reading credited',checked='proof-audit from held decoded bytes (rsraw, s45, v48, Vab, gateV); proof-repair blind statement reader',used='ConsumerV.traceV → DQ (RunV, got.gz), AppsV.v*_'+k+' compiled separately. No legal interpretation.')
def gradeV(obj):
 t=time.monotonic();verify();c=obj['card'];k=c['key'];ref=card(k)
 if J(c)!=J(ref) or obj['program']!=P(ref['id'].split(':')[0]).read_bytes().decode():return dict(codes=['L001','PROFILE-MISMATCH'],result='FAIL',quality=assess('lean',{},['L001']))
 graphcheck(c['graph'],'Lean execution','audit output');cov,cases,pay=check();assert len(cases)==105 and all(cases[key][1]==v['source']['sha256']for key,v in c['witness'].items());kernel(pay)
 ok=dict.fromkeys('L001 L002 L003 L004 L005 L006 L012 L015 L016 witness fault audit unique no_sorry axioms no_native substantive general faithful necessary runs kernel'.split(),True);codes=[]
 if k=='08':ok['L005']=ok['witness']=False;codes=['L005','QUALITY']
 q=assess('lean',ok,codes[:1]);assert q['excellent']==(k!='08')
 return dict(id=c['id'],profile=profile,manifest=c['manifest'],claim=H(J(c).encode()),result='FAIL' if codes else 'PASS',codes=codes,quality=q,evidence=dict(applied=len(cases),premises=0,innerDrops={'07':2,'08':1}.get(k,0),rechecked=mods,attack='Hostile.w'+k,opaqueWrongBlocked=20,originalsAndControls=cov,output=H(pay),seconds=round(time.monotonic()-t,3)))
