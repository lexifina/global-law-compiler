"""Produce kernel-checked witnesses or refutations for reach, cycle, diff."""
from kernel_vote import run, typecheck,extra,root,digest,canonical,Path,tempfile,time,os,subprocess
import networkx as nx,re

def lookup(d):
 return '(fun i => '+''.join(f'if i = ({k}) then ({v}) else ' for k,v in d.items() if v)+'0)'

def prop(op,r,tamper=False):
 a=typecheck(op,r);arg=extra(op,r)[1]
 es=a if op!='reach' else a[1]
 def ns(ids):return list(ids)+([len(es)] if tamper else [])
 p='(by decide +kernel)'
 if op=='diff':
  # Follow predecessors to extract the exact negative cycle, including parallel edges.
  d={v:0 for i,j,_ in es for v in (i,j)};prev={}
  for _ in d:
   v=None
   for k,(i,j,w) in enumerate(es):
    if d[i]>d[j]+w:d[i]=d[j]+w;prev[i]=k;v=i
   if v is None:break
  if v is None:
   cert=lookup(d) if not tamper else f'(fun i => if i = ({es[0][0]}) then 999999999999999 else 0)'
   return False,'possible '+arg,f'time_yes _ {cert} {p}'
  for _ in d:v=es[prev[v]][1]
  ids=[];j=v
  while True:
   k=prev[j];ids.append(k);j=es[k][1]
   if j==v:break
  assert sum(es[k][2] for k in ids)<0
  # insert bad first index, not at the end of a proof that could finish earlier
  return True,'¬possible '+arg,f'time_no _ ({v}) {ns(ids)} {p}'
 g=nx.DiGraph();g.add_edges_from(es);idx={e:i for i,e in enumerate(es)}
 if op=='cycle':
  field=f'∃ x y, (x,y) ∈ ({arg} : Links) ∧ Walk {arg} y x'
  try:
   first,*tail=nx.find_cycle(g);i,j=first
   return True,field,f'loop_yes _ ({i}) ({j}) {ns(map(idx.get,tail))} {p} {p}'
  except nx.NetworkXNoCycle:
   d={v:k for k,v in enumerate(nx.topological_sort(g))}
   return False,'¬'+field,f'loop_no _ {lookup({} if tamper else d)} {p}'
 i,j=a[0];g.add_nodes_from([i,j]);field=f'Walk {extra("cycle",[r[1]])[1]} ({i}) ({j})'
 try:
  path=nx.shortest_path(g,i,j);ids=ns(idx[e] for e in zip(path,path[1:]))
  return False,field,f'path_yes _ _ _ {ids} {p}'
 except nx.NetworkXNoPath:
  side=[] if tamper else sorted({i}|nx.descendants(g,i));s=f'(fun a => decide (a ∈ {side}))'
  return True,'¬'+field,f'path_no _ _ _ {s} {p}'

def vote(op,r,limit=10,tamper=False):
 start=time.process_time();b,target,body=prop(op,r,tamper);h='p_'+digest([op,r]);src=f'''import Juris.Paths
open Juris
set_option maxRecDepth 4096
set_option maxHeartbeats 2000000
theorem {h} : {target} := {body}
#print axioms {h}
'''
 with tempfile.TemporaryDirectory(dir=root) as td:
  p=Path(td)/'Proof.lean';p.write_text(src);txt,s=run(p,limit)
 ok=s['code']==0 and re.fullmatch("'"+h+"' (?:depends on axioms: \\[(?:propext|Classical.choice|Quot.sound|, )+\\]|does not depend on any axioms)",' '.join(txt.split()))
 if not ok and os.environ.get('TRACE_ERRORS'):print(txt[:300])
 return dict(bit=b if ok else None,stats=[s],cpu=round(time.process_time()-start+s['cpu'],6))

if __name__=='__main__':
 ts=[('diff',[[1,2,-1,2,1,0]]),('diff',[[1,2,-1,2,1,1]]),('cycle',[[1,2,2,1]]),('cycle',[[1,2,2,3]]),('reach',[[2,3],[3,2]]),('reach',[[1,3],[1,2,2,3]])]
 out=[vote(o,[list(map(str,row)) for row in x],tamper=t) for t in (False,True) for o,x in ts];print([x['bit'] for x in out],sum(x['cpu'] for x in out))
 assert [x['bit'] for x in out]==[True,False]*3+[None]*6;(root/'path_checks.json').write_text(canonical(out))
