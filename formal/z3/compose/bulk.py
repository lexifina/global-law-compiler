from run import *
from collections import defaultdict
from pathlib import Path
import os,random,statistics

def link(p,q):
 # Variable identity is a hypothesis even if both solvers agree.
 rs=[p.rules[k] for k in q.rules];groups=[p.vars(AND(r.guard,r.unless,r.effect)) for r in rs]
 return dict(frame=rs[0].frame,subject=rs[0].subject,action=rs[0].action,common=sorted(v.key() for v in set.intersection(*groups)),clauses=[r.source.clause for r in rs],intervals=[(r.source.start,r.source.end) for r in rs])

def unit(a,detail=False):
 t=time.perf_counter();p=extract(a);qs=list(limited(p));s=Engine(p) if qs else None;rows=[s.answer(q) for q in qs]
 line={k:a[k] for k in ('cc','unit','lang','act_id','sig','batch')};line.update(metrics=p.metrics(),drop=p.drop,counts=totals(rows),check=s.proofs if s else {},bg=s.background['result'] if s else 'not asked',us=round((time.perf_counter()-t)*1e6),trace=[])
 for n,z in enumerate(rows):
  q=z['question'];w=link(p,q);w.update(quality=z["quality"],id=n,kind=q.kind,variables=z['variables'],comparisons=z['comparisons'],signal=z['signal'],hit=z['hit'],reason=z.get('reason'),checked=z.get('cvc5') is not None)
  for k in ['positive','negative']:
   r=z.get(k,{});w[k]=r.get('result','unknown');w[k+'_us']=r.get('us',0)
  w['contrast']=[z.get(f'contrast{j}',{}).get('result','unknown') for j in range(len(q.contrast))]
  line['trace'].append(w)
 if not detail and not line['counts'].get('signals'):return line,None
 keep=set();atom=set();bg=set();evidence=[]
 for z in rows:
  if not detail and not z['signal']:continue
  q=z['question'];bg.update(z['background_indices']);keep.update(q.rules);evidence.append(z);atom.update(z['unresolved'])
  atom.update(leaves(q.f))
  for _,ctrl in q.controls+q.contrast:atom.update(leaves(ctrl))
 for k in keep:
  r=p.rules[k];atom.update(leaves(AND(r.guard,r.unless,r.effect)))
 for i in bg:atom.update(leaves(p.bg[i][1]))
 proof=None if not qs else dict(meta=p.meta,background=s.background,clauses={c:dict(p.scopes[c],sha=digest(p.text[c])) for c in {p.atoms[t].source.clause for t in atom}|{p.rules[k].source.clause for k in keep}},rules={k:p.rules[k] for k in sorted(keep)},atoms={k:p.atoms[k] for k in sorted(atom)},component={i:p.bg[i] for i in sorted(bg)},answers=evidence)
 return line,proof

def runset(acts,path,detail=False):
 start=time.monotonic();cpu=time.process_time();ct=Counter();diag=Counter();m=Counter();r=Counter();kinds=Counter();n=0;cc=set();l=set();errors=0
 with gzip.open(str(path)+'.jsonl.gz','wt',compresslevel=2) as out,gzip.open(str(path)+'.proof.gz','wt',compresslevel=4) as tr:
  for a in acts:
   while os.getloadavg()[0]>=87.5:time.sleep(7)
   try:x,y=unit(a,detail)
   except Exception as e:
    import traceback
    print(a['unit'],digest(a['act_id']),type(e).__name__);traceback.print_exc();errors+=1;continue
   if y:tr.write(dump(y)+'\n')
   out.write(dump(x)+'\n');n+=1;ct.update(x['counts']);diag.update(x['check']);m.update(x['metrics']);cc.add(x['cc']);l.add(x['lang']);r.update(x['drop']);kinds.update(z['kind'] for z in x['trace'])
   if n%1000==0:print(n,dict(ct),round(time.monotonic()-start,2),flush=True)
 summary=dict(acts=n,countries=len(cc),languages=len(l),metrics=m,drop=r,counts=ct,checks=diag,kinds=kinds,wall_s=time.monotonic()-start,cpu_s=time.process_time()-cpu,errors=errors)
 Path(str(path)+'.stats').write_text(dump(summary)+'\n');print(dump(summary));return summary
if __name__=='__main__':
 from sample import study
 runset(study(),sys.argv[1],True)
