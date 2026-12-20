from split import *
from collections import defaultdict
import subprocess,os,gzip
src=json.loads((out/'lean.json').read_text());files=defaultdict(list)
for a in src:files[a['path']].append(a)
work=out/'MacroAgain.lean'
def run(s):
 work.write_text(s)
 proc=subprocess.run([os.path.expanduser('~/.elan/bin/lean'),'+leanprover/lean4:v4.35.0','-j1','-DmaxErrors=10000',str(work)],capture_output=True,text=True,timeout=110)
 return proc.returncode,proc.stdout+proc.stderr
def prepare(path,alist):
 s=P(path).read_text();chunks=list(re.finditer(r'^(?:\S[^\n]*)(?:\n(?:[ \t][^\n]*)?)*',s,re.M));pieces=[];idx={a['line']:a for a in alist}
 for m in chunks:
  ln=s.count('\n',0,m.start())+1;c=m[0];a=idx.get(ln)
  if a is not None:
   a['chunk']=c.rstrip();c=c+'\n#probe '+a['name']+'\n#print axioms '+a['name']
  if not re.match(r'^(example\b|#print|#eval|#check)',c):pieces.append(c)
 return 'import Seal\n'+'\n'.join(pieces)+'\n'
def tok(d):return r"(?<![\w'])"+re.escape(d)+r"(?![\w'])"
def attack(path,alist):
 s=prepare(path,alist);rc,log=run(s);print(path,rc,log.count('DEPS '),next((l[:120] for l in log.splitlines()if 'error:'in l),''),flush=True)
 traces.write(path+'\n'+log+'\n');traces.flush();defs=set(re.findall(r'^(?:private )?(?:partial )?(?:def|abbrev) (\w+)',s,re.M))
 ns='namespace Juris\n' if 'namespace Juris' in s else '';changes=[];seals={};group={};extra='';results=[]
 if 'namespace Macro' in s:ns='namespace Macro\n'+re.search(r'variable [^\n]+\n  [^\n]+',s)[0]+'\n'
 for a in alist:
  n=a['name'];r=dict(id=a['id'],clean=rc==0,hyp={},hide={},remove={},sign=None)
  results.append(r)
  dep=re.search(r'^DEPS ((?:[^ ]*\.)?'+re.escape(n)+r') (.*)',log,re.M)
  if not dep:continue
  full=dep[1];r['deps']=dep[2].split(',');r['axioms']=next((l for l in log.splitlines() if "'"+full+"'" in l and 'axiom' in l),'?')
  for h,u in re.findall(r'^HYP '+re.escape(full)+r' (\S+) (true|false)',log,re.M):r['hyp'][h]=u=='true'
  if rc:continue
  body=a['chunk'];rename=lambda b: re.sub(r'(theorem |lemma )'+re.escape(n)+r'\b',r'\1auditDecl'+str(len(changes)),b,1)
  for d in sorted(defs):
   if re.search(tok(d),body):
    if d not in seals:seals[d]='auditSeal'+str(len(seals))
    changes.append((r,'hide',d,re.sub(tok(d),seals[d],rename(body))))
  for h in r['hyp']:
   if not re.match(r"^\w+'*$",h):continue
   v=re.sub(r'\('+re.escape(h)+r'\s*:\s*(?:[^()]|\([^()]*\))*\)', '',rename(body),1)
   if v!=rename(body):changes.append((r,'remove',h,v))
  if n.startswith('q_'):
   v=re.sub(r' (true|false)\s*:=',lambda m:' '+str(m[1]=='false').lower()+' :=',rename(body),1)
   if v!=rename(body):changes.append((r,'sign',None,v))
 if changes:
  pre=s+ns+''.join('#seal '+d+' as '+target+'\n'for d,target in seals.items());ll=[]
  for _,_,_,b in changes:
   ll.append(pre.count('\n')+1);pre+=b+'\n#print axioms auditDecl'+str(len(ll)-1)+'\n\n'
  ll.append(pre.count('\n')+1);rc2,log2=run(pre);traces.write('ATTACK\n'+log2+'\n');err=list(map(int,re.findall(r'MacroAgain.lean:(\d+):\d+: error',log2)))
  if any(x<ll[0] for x in err) or rc2 and not err:print('prelude error',path,flush=True)
  else:
   for j,(r,k,d,b) in enumerate(changes):
    survives=not any(ll[j]<=x<ll[j+1]for x in err)
    if survives and not re.search(r"'(?:(?:Juris|Macro)\.)?auditDecl"+str(j)+r"' (?:depends on|does not depend on)",log2):
     print('missing',path,j,flush=True);survives=None
    if d is None:r[k]=survives
    else:r[k][d]=survives
 return results
with gzip.open(out/'relay.log.gz','wt')as traces,open(out/'relay.jsonl','w')as f:
 for path,alist in files.items():
  if path!='macro/Relay.lean':continue
  for r in attack(path,alist):print(json.dumps(r),file=f,flush=True)
work.unlink(missing_ok=True)
