"""Emit an auditable manifest from fully replayable query text. Lean checks one batch
of distinct formulas; no solver tactic, no trust in reported cores. Intentionally
partial: refusing to serialize an operator is not a proof of anything."""
from pathlib import Path
import json,glob,gzip
from functools import reduce
from collections import Counter
from plant import deck,pair,families,limited,Engine,extract

def tr(atoms,fs):
 vs=[];mask=set()
 def var(v):
  assert type(v)==dict and 'unit'in v
  if v not in vs:vs.append(v)
  return vs.index(v)
 def ae(n):
  if type(n)==int:return f'(.lit ({n}))'
  if 'terms'not in n:return f'(.var {var(n)})'
  e=ae(n['constant'])
  for k,v in n['terms']:e=f'(.add {e} (.mul ({k}) {ae(v)}))'
  return e
 def expr(e):
  if type(e)==bool:return '(.always)' if e else '(.unless .always .always)'
  if type(e)==str:
   mask.add(e);a=atoms[e];v=a['var'];n=a['value'];op=a['op']
   if v['unit']=='bool':
    assert op=='=' and type(n)==bool
    return f'(.flag {var(v)})' if n else f'(.unless .always (.flag {var(v)}))'
   x=ae(v);y=ae(n)
   if op.startswith('>'):x,y=y,x;op='<'+op[1:]
   return '(.%s %s %s)'%({'<':'lt','<=':'le','=':'eq'}[op],x,y)
  k,*args=e
  if k=='not':return f'(.unless .always {expr(args[0])})'
  name={'and':'both','or':'either','iff':'means'}[k];assert args
  return reduce(lambda x,y:f'(.{name} {x} {y})',map(expr,args))
 g=expr(['and',*[f for _,f in fs]])
 return dict(g=g,vars=vs,formulas=fs,atoms={i:atoms[i]for i in sorted(mask)})

def rows(root):
 for a in sorted(glob.glob(root+'/replay/*.proof.gz')):
  for d in map(json.loads,gzip.open(a)):
   for z in d['answers']:
    if z['positive']['result']=='unsat':
     fs=[d['component'][str(i)][:2] for i in z['background_indices']]+z['question']['test']
     yield root,d['meta']['cc'],d['meta']['act_id'],z['question']['kind'],tr(d['atoms'],fs)

def pilot():
 from ir import dump
 for f,a,h,action in deck():
  for k in families:
   for flag in [False,True]:
    p=extract(pair(a,h,action,k,flag));s=Engine(p)
    for q in limited(p):
     if not any(p.rules[t].frame=='schedule'for t in q.rules):continue
     z=s.answer(q)
     if z['positive']['result']=='unsat':
      yield 'pilot '+str(int(flag)),a['cc'],f,k,tr(json.loads(dump(p.atoms)),[p.bg[i][:2]for i in z['background_indices']]+q.test)

def emit(folder,it):
 folder=Path(folder);folder.mkdir(exist_ok=True);batch=[];ct=Counter()
 with gzip.open(folder/'claims.gz','wt',compresslevel=4)as w:
  for src,cc,file,k,d in it:
   ct[src]+=1;s=d.pop('g')
   if s not in batch:batch.append(s)
   w.write(json.dumps(dict(src=src,cc=cc,id=file,kind=k,index=batch.index(s),**d),ensure_ascii=False)+'\n')
 print(ct,'distinct',len(batch))
 (folder/'check.leanpart').write_text('''
namespace Compose
private def batch : List Guard := [\n  '''+',\n  '.join(batch)+''']
set_option maxHeartbeats 3200000 in
theorem batch_checked : ∀ g ∈ batch, ∀ ρ c, ¬ g.holds ρ c := by
  have ok : batch.all check = true := by decide +kernel
  intro g hg
  exact certificate g (List.all_eq_true.mp ok g hg)
#print axioms Compose.batch_checked
end Compose
''')
if __name__=='__main__':
 from itertools import chain
 emit('cert',chain(rows('wide'),pilot()))
