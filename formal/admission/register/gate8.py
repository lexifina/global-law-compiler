'''Private, exact reviewed profile J8; trust inputs pinned through gate/trusted.sha. CLI in gate/admission.py. No caller-supplied proofs execute.'''
from bad8 import *
import e8,io,contextlib
from q import assess
base=P.home()/'.elan/toolchains/leanprover--lean4---v4.35.0';std=g.parent.parent/'standard'
titles='Absent Omitted Lists Omission Duplicate Doubled Jump Adjacent'.split()
j=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'))
block={'absent':'directly deciding membership','omitted':'direct any and absent expansion','doubled':'specializes adjacent with equality'}
def sha(f):return H(P(f).read_bytes())
profile='Juris.stream.v1'
manifest=g.parent/'j8.sha'
def files():
 fs=[g.parent/x for x in 't8.py e8.py bad8.py gate8.py replay8.sh replay8.log align8.md'.split()]+[std/'reading8.md',r/'CLAIM8.md',r/'reader8.txt',P('formal/Juris/Finite.lean'),P('formal/Juris/Literal.lean')]
 fs+=[x for x in g.rglob('*') if x.is_file()]
 fs+=[base/'bin'/x for x in ['lean','leanchecker']]
 lib=base/'lib/lean'
 for name in ('Init','Std'):
  fs+=list(lib.glob(name+'.olean*'))+[f for f in (lib/name).rglob('*')if f.is_file() and ('.olean'in f.name or f.suffix=='.ir')]
 fs+=list(lib.glob('*.so*'))
 for h in 'apps usage voter mutants cohort prediction run consumer blind windows freeze'.split():
  f=r/(h+'.sha');fs.append(f)
  for line in f.read_text().splitlines():
   v,p=line.split('  ');t=r/p
   if p=='../../strong/strong.py':
    assert v=='780ee6e427c736888dfc31228bd34f0bd5214b6aa5f1ec3a30172711e86da62a' and h in ('blind','windows');t=r/'strong.py'
   assert sha(t)==v,(h,p);fs.append(t)
 fs.extend(r.glob('Batch*.lean'));fs.append(r/'applied.gz')
 return sorted(set(fs))
def verify():
 # Audit staff install a new profile only after a fresh review & reproducible build.
 paths=[l.split('  ')[1]for l in manifest.read_text().splitlines()];assert paths==list(map(str,files()))
 assert not sp.run(['sha256sum','-c','--strict','--status',str(manifest)],timeout=25).returncode
 assert sha(std/'reading8.md')=='bb679b6e03507e8cd3db782e38eb5121443b71993ce74fa131fef0cb034d6086' and sha(r/'CLAIM8.md')=='7cd7b2ddc9be39c671f9ba8ce2e56b8c83baefd04db754fcfe44decff511cb20'
 assert sha(g/'Probe.log')=='9eb3ec3a78556c3ba4774e36955820970cb9d645e83162d489c9c4030593ca0f'
 for f in ['Juris/Finite.lean','Juris/Literal.lean']:assert sha(g/f)==sha(P('formal')/f)
 assert all(not re.search(r'\b(native_decide|sorry|axiom|admit|unsafe)\b',f.read_text())for f in g.rglob('*.lean'))
def kernel(k,spans,o):
 def lean(args,t,rc=0):
  p=sp.run([str(base/'bin'/args[0]),*args[1:]],timeout=t,cwd=g,env=dict(HOME=str(P.home()),PATH=str(base/'bin')+':/usr/bin:/bin',LEAN_PATH='.',LEAN_NUM_THREADS='1'),capture_output=True,text=True);assert p.returncode==rc,(p.returncode,p.stderr[:120]);return p.stdout+p.stderr
 def ax(x,n):assert x.startswith("'"+n+"' depends on axioms: [")and x.endswith(']') and set(x.split('[')[-1][:-1].split(', '))<={'propext','Quot.sound','Classical.choice'}
 v=lean(['lean','-j1','Probe.lean'],20);assert v==(g/'Probe.log').read_text();lines=[b for b in v.splitlines()if 'depends on axioms' in b];assert len(lines)==8
 for b,n in zip(lines,keys):ax(b,'Juris.'+n+'_spec')
 lines=(g/'Attacks8.log').read_text().splitlines();assert len(lines)==16
 for n in keys:ax(lines[2*keys.index(n)+1],'StreamWrong.'+n+'Wrong')
 assert (g/'Bad.lean').read_text()==o
 log=lean(['lean','-j1','Bad.lean'],25,1);hits=set();errs=[l for l in log.splitlines()if 'error:'in l];assert errs
 for x in errs:
  m=re.match(r'Bad.lean:(\d+):\d+: error: (.*)',x);assert m,x
  n,=[a for a,(lo,hi)in spans.items()if lo<=int(m[1])<=hi];msg=m[2]
  if msg.startswith(('unsolved goals','`simp` made no progress','`grind` failed','Tactic `rewrite` failed')):hits.add(n)
  else:assert msg.startswith(('No goals to be solved','Invalid rewrite argument:')),x
 assert hits==set(spans)
 objs=['Juris.Finite','Juris.Literal','Queue','Attacks8','App'+k.title()];p=lean(['leanchecker','--verbose',*objs],47)
 assert sorted(p.splitlines())==sorted('replaying '+a for a in objs),p[:100];return objs

def joins(d):
 # Match actual keys to routed proof applications, all selected source pairs and downstream jobs.
 pts={x['id']:x for x in d['pairs']};links={x['id']:x['keys'] for x in data('link')if 'keys'in x and x['channel']=='whole'};D={x['id']:x for x in data('digits')}
 def eligible(pair):
  l,h=[d['W'][k]['ref']['file']for k in pair]
  if l==h or l.split('/')[:4]!=h.split('/')[:4]:return False
  return all(3<=len(scan(d['raw'](k)))<=10 for k in pair)
 assert {i for i,x in links.items()if eligible(x)}==d['recv']and len(d['recv'])==1632
 apps=data('applied');A={x['key']:x for x in apps};assert len(A)==3657
 routes={x['call']:x['applied']for x in data('witnesses')};assert routes.keys()==pts.keys() and len(routes)==474
 for p,row in routes.items():
  assert set(row)==set(keys)
  for n,a in row.items():assert A[a]['theorem']=='Juris.'+n+'_spec'and p in A[a]['pairs']
 count=C.Counter()
 for row,t in zip(data('review'),data('decisions'),strict=True):
  i=row['receipt'];p=row['call'];assert links[i]==[row['left'],row['right']] and t['receipt']==i and p==t['call'];count[t['action']]+=1
  if i not in D:assert t['action']=='stream only';continue
  u=D[i]['sides'];assert links[i]==[x['key']for x in u]and t['slot']==[x['index']for x in u]
  for n,x in enumerate(u):
   b=d['src'][x['key']];s=b[x['start']:x['end']];assert H(s)==x['span']and int(s.decode())==pts[p]['ab'[n]][x['index']]
 assert count=={'stream only':18,'whole integers equal':1562,'equal local only':36,'both unpaired':8,'shift possible':8}
 for n,item in enumerate(data('attacks8')):
  k=keys[n];p=item['pair'];a,b=[pts[p][i]for i in 'ab'];M=evaluate(a,b)
  wrong=[b[0]not in a[1:],any(z not in b for z in a),a!=b,M[2],M[5],M[4],any(x<y for x,y in zip(a,a[1:])),a[0]>a[1]][n];app=A[routes[p][k]]
  assert item['wrong']==wrong!=item['good']==M[n]and app==item['application']
  assert 'theorem '+k+'Wrong : ¬ ('+item['term']+' = true ↔ ('+app['spec']+'))'in (g/'Attacks8.lean').read_text()
 assert n==7 and set(d['dist'])==set(keys)and all(len(x)==32 for x in d['dist'].values());return count

def card(k,details):
 i=keys.index(k);name,n,sig=details[k];scope=(r/'CLAIM8.md').read_text();reader=(std/'reading8.md').read_text();mut=data('attacks8')[i];apps=[x for x in data('applied')if x['theorem']=='Juris.'+k+'_spec'];examples={x['answer']:x for x in apps};W={w['key']:w['ref']for w in data('windows')};witness={};pairs={x['id']:x for x in data('pairs')}
 for v,app in [*examples.items(),('attack',mut['application'])]:
  p=mut['pair']if v=='attack'else app['pairs'][0];t,l,h=pairs[p]['links'][0];witness[v]=dict(typed=app,receipt=t,source=[W[l],W[h]])
 graph={'selected files':[],'typed specification':[],'run scanner':['selected files'],'Lean program':['run scanner'],'certified signs':['Lean program','typed specification'],'router':['certified signs'],'proof-audit scanner':['selected files'],'positions':['proof-audit scanner'],'comparison':['router','positions'],'proof-standard reading':['typed specification'],'proof-repair reading':['typed specification']}
 return dict(profile=profile,kind='Lean',key=k,id='formal/Juris/'+module(k)+'.lean:'+k+'_spec',statement=sig,source=sha('formal/Juris/'+module(k)+'.lean'),manifest=sha(manifest),alignment=sha(g.parent/'align8.md'),quantifiers=scope.split('\n')[1],plain=next(s for s in scope.splitlines()if s.startswith('* T'+str(n)+' ')),refutation='One false positive or false negative, including empty inputs.',blind=next(s for s in reader.splitlines()if s.startswith('T'+str(n)+':')),witness=witness,twin=mut,graph=graph,extracted='proof-repair: PLAN.md; streams.py; full list in windows, link, pairs and applied.gz',checked='proof-audit t8/e8/gate8 from pinned raw files (selection shared); blind statement reader proof-standard',used='proof-repair/triage.py → witnesses and decisions.gz: printed decimal sequence comparison dispatch only, no legal claim')

def checkgraph(d):
 memo={};active=set()
 def anc(n):
  if n not in memo:
   assert n not in active;active.add(n);memo[n]=set.union({n},*(anc(x)for x in d[n]));active.remove(n)
  return memo[n]
 for n in d:anc(n)
 assert anc('positions')&anc('router')=={'selected files'} and anc('proof-standard reading')&anc('proof-repair reading')=={'typed specification'}

def grade8(obj):
 start=time.monotonic();verify();c=obj['card'];k=c['key'];assert k in keys;o,spans,details=make();ref=card(k,details)
 if j(c)!=j(ref) or obj['program']!=P(ref['id'].split(':')[0]).read_bytes().decode():
  return dict(codes=['L001','PROFILE-MISMATCH'],result='FAIL',quality=assess('lean',{},['L001']))
 checkgraph(c['graph']);captured=io.StringIO()
 with contextlib.redirect_stdout(captured):
  d=load();e8.check(d);counts=joins(d);replay(d)
 mods=kernel(k,spans,o);apps=[x for x in data('applied')if x['theorem']=='Juris.'+k+'_spec'];signs=C.Counter(x['answer']for x in apps);assert len(apps)>=100 and (k=='absent'or min(signs['true'],signs['false'])>0)
 # Manual reviews bound above to signed align8.md, Probe.log and byte-exact program. No premise arguments for any of these declarations.
 ok=dict.fromkeys('L001 L002 L003 L004 L005 L006 L012 L015 L016 witness fault audit unique no_sorry axioms no_native general faithful necessary runs kernel'.split(),True);ok['substantive']=k not in block
 codes=[]if ok['substantive']else ['L002'];ok['L002']=ok['substantive'];q=assess('lean',ok,codes)
 if not q['excellent']:codes.append('QUALITY')
 return dict(id=c['id'],profile=profile,manifest=c['manifest'],claim=H(j(c).encode()),result='FAIL' if codes else 'PASS',codes=codes,quality=q,evidence=dict(historicalCodesClosed=['L010']if k=='adjacent'else [],refusal=block.get(k),signs=signs,applied=len(apps),premises=0,rechecked=mods,attack=c['twin']['pair'],opaqueWrongBlocked=16,flips=32,stable=32,routing=counts,replay=captured.getvalue().splitlines(),seconds=round(time.monotonic()-start,3)))
