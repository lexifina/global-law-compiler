"""Annotate actual run.py output, without modifying it. Each pair on stdin
of Driver is (literal one-line answer record, optional hint map). Hints are
nonnegative weights and optional integer split; no formulas."""
import sys
from lia import tr,hints,rows,find
from ir import json,AND,NOT

def split(d):
 # One branch only. Generate trial cuts by substituting uniquely fixed
 # quantities into inequalities. A trial is not evidence: close both sides.
 [rs]=rows(d)
 bounds={(i,-k*w) for k,ts in rs if len(ts)==1 for i,w in ts if abs(w)==1 and (-k,((i,-w),)) in rs}
 fixed=dict(sorted(bounds));seen=set()
 for k,ts in rs:
  free=[(i,w) for i,w in ts if i not in fixed]
  if len(free)!=1:continue
  i,w=free[0];n=(-k-sum(fixed[j]*m for j,m in ts if j in fixed))//w
  if (i,n) in seen:continue
  seen.add((i,n))
  lo=find(rs+[(-n,((i,1),))]);hi=find(rs+[(n+1,((i,-1),))]) if lo else []
  if lo and hi:return dict(slot=d['vars'][i],value=n,lo=[lo],hi=[hi])

def annotate(d):
 p=d['program'];bg=p['background'];out={}
 for i,z in enumerate(d['questions']):
  q=z['question'];ts=q['test'];bs=z['background_indices']
  todo={'slice':[], 'positive':ts,'negative':[['negative',NOT(AND(*(f for k,f in ts)))]]}
  todo.update({f'contrast{j}':[c]for j,c in enumerate(q['contrast'])})
  todo.update({f'live{j}':[c]for j,c in enumerate(q['controls'])})
  todo.update({f'without_definition{j}':ts for j,_ in enumerate(q['remove'])})
  for k,tt in todo.items():
   if z.get(k,{}).get('result')!='unsat':continue
   js=bs
   if k.startswith('without_definition'):
    label=q['remove'][int(k[len('without_definition'):])];js=[j for j in bs if bg[j][0]!=label]
   rows={f'b{j}':bg[j][:2]for j in js};rows.update({f't{j}':t for j,t in enumerate(tt)})
   for post,fs in [('',rows.values()),(':core',(rows[t]for t in z[k]['core_ids']))]:
    try:
     dct=tr(p['atoms'],list(fs));h=hints(dct)
     if all(h):out[f'{i}:{k}{post}']=h
     elif len(h)==1 and (sp:=split(dct)):out[f'{i}:{k}{post}']=sp
    except (ValueError,RecursionError):pass
 return out

if __name__=='__main__':
 for line in sys.stdin:
  print(line,end='' if line.endswith('\n') else '\n');print(json.dumps(annotate(json.loads(line))))
