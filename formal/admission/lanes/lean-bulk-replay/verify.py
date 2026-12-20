import gzip,hashlib,json,sys,re,collections,tarfile
from pathlib import Path as P
sha=lambda b:hashlib.sha256(b).hexdigest()
def records(p):return map(json.loads,gzip.open(p))
assert __debug__
E=P(sys.argv[1]);A=P(sys.argv[2]);src=P('src')
for f in ['Run.lean','Fan.lean']:assert (src/f).read_bytes()==(E/f).read_bytes()
for p in E.glob('*.lean'):
 assert not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide|implemented_by|extern|opaque|partial)\b',p.read_text())
# projections optionally verified against live frozen source hashes on lint, not needed for offline replay
if len(sys.argv)>3:
 root=P(sys.argv[3]);n=0
 for row in P('sources.sha').read_text().splitlines():
  h,f=row.split();assert sha((root/f).read_bytes())==h,f;n+=1
  if f.endswith('.gz'):
   v=json.load(gzip.open(root/f))
   if f.endswith('U.gz'):v={k:v[k] for k in ['coverage','pairs']}
   assert v==json.load(gzip.open(P(f).stem+'.json.gz'))
 print('source hashes matched',n,'including four checked projections')
for row in (E/'evidence.sha').read_text().splitlines():
 h,f=row.split();assert sha((E/f).read_bytes())==h,f
with tarfile.open(E/'kernel.tgz') as t:
 o={p.name:sha(t.extractfile(p).read()) for p in t}
assert o=={r.split()[1]:r.split()[0] for r in (E/'olean.sha').read_text().splitlines()} and len(o)==18
meta=(E/'dependencies').read_text()
for p in ['../U.json.gz','../t4.json.gz','../t5.json.gz','../t6.json.gz','../build.py','../rebuild.sh','../sources.sha','Fan.lean','Run.lean']:assert sha((E/p).read_bytes())+'  '+p+'\n' in meta
profile=sha(meta.encode());rows={};pred={}
for q,k,r,y,n in records(E/'keys.jsonl.gz'):
 assert k==sha((profile+':'+r).encode()) and q not in rows
 rows[q]=r;pred[q]=(y,n)
assert len(set(rows.values()))==len(rows)==6543
real={q:(t,i,j,l,m) for t,i,j,l,q,m in records(E/'calls.jsonl.gz')};assert len(real)==5799
result={q:(y,n) for q,y,n,b in records(E/'results.jsonl.gz')};assert result==pred
apps=json.load((E/'selected').open());pairs=set();pos=0
for idx,q in enumerate(apps):
 t,i,j,l,m=real[q];pairs.add((i,j));s=(E/('Use%02d.lean'%(idx//8))).read_text()
 a=re.search(r'^def p'+str(q)+r' : Input := ⟨(\d+), #\[(.*)\], (\d+)⟩$',s,re.M)
 d,legs,keep=a.groups();legbits=re.findall(r'\d+',legs)
 assert ' '.join([d,keep,'1',*legbits])==rows[q] and len(legbits)==374
 y,n=result[q];pos+=y
 assert f"theorem app{q} : {'' if y else '¬ '}safe p{q} 1 := " in s and f"'app{q}' depends on axioms: [propext, Classical.choice, Quot.sound]" in (E/('Use%02d.ax'%(idx//8))).read_text()
assert len(apps)==len(pairs)==128 and pos==96
for name in ['reorder','either','same']:
 preds=json.load(gzip.open(A/(name+'.pred.gz')));obs={}
 for l in gzip.open(A/(name+'.out.gz'),'rt'):
  q,m,v,n=l.split();assert v in ('true','false') and (v=='true',int(n))==tuple(preds[q]);obs[int(q)]=v=='true'
 assert set(obs)==set(rows)
 assert sum(obs[q]!=result[q][0] for q in real)=={'reorder':0,'either':376,'same':1115}[name]
print('digest, source scan, 18 archived oleans, 6543 keys & answers, 128 pair-distinct applications (96 positive / 32 negative), 3 source controls matched')
