"""Exercise existing Juris checks directly; private diagnostics, not proof emissions."""
from cert import *
import graphlib

def axes(intervals,step):
 step=Fraction(step);assert step>=0
 cuts=sorted({Fraction(x) for i,j in intervals for x in (i,j) if x is not None})
 if step:
  # Reject off-grid; converting a strict decimal by truncating it would change the set.
  if any(x%step for x in cuts):raise ValueError('off grid')
  ids={x:int(x/step) for x in cuts}
 else:
  # Dense line: every successive pair bounds a nonempty open cell (odd ranks).
  ids={x:2*i for i,x in enumerate(cuts)}
 a=min(ids.values(),default=0)-1;b=max(ids.values(),default=0)+1
 return [(ids[Fraction(i)] if i is not None else a,ids[Fraction(j)] if j is not None else b) for i,j in intervals]

def ident(xs):
 ids={x:i for i,x in enumerate(dict.fromkeys(xs))}
 return [ids[x] for x in xs]

def direct(op,z):
 step=z.get('step',1)
 if op=='bands':
  (a,b),*pairs=axes([(z['lo'],z['hi']),*z['bands']],step)
  clip=[(max(a,i),min(b,j)) for i,j in pairs]
  mode=['', 'gap','overlap','either'].index(z.get('test','either'))
  return [mode,a,b,*[x for u,v in clip if u<=v for x in (u,v)]]
 if op=='meaning' and len(z['need'])>1:return [4,len(z['need']),*ident(z['need']+z['provides'])]
 if op=='ladder':return [5,*scaled(z['values'])]
 if op=='wider':
  pairs=axes([z['basis'],z['child']],step)
  return [6,*[x for e in pairs for x in e]]
 if op=='clash':
  pairs=axes([z['left'],z['right']],step)
  return [7,*[x for e in pairs for x in e],*ident([z['a'],z['b']])]
 if op=='guard':
  pairs=axes([*z['ranges'],*z.get('unless',[])],step)
  return [8,len(z['ranges']),*[x for e in pairs for x in e]]
def check(q):
 p=q['args'];op=q['op'];st=q['status']
 if st=='unknown':return
 if op in ('cycle','order') and st=='clear':
  # Produce ranks independently by topological sort, verify every strict inequality in Lean.
  g=graphlib.TopologicalSorter();edges=p['edges'];ids={v:i for i,v in enumerate(dict.fromkeys(v for e in edges for v in e))}
  for a,b in edges:g.add(b,a)
  order={u:i for i,u in enumerate(g.static_order())}
  v=[0,len(ids),*[order[a] for a in ids],*[ids[a] for e in edges for a in e]]
  yield 'base',v,False;return
 for tag,update in [('base',{}),('control',q['answer'].get('control'))]:
  if update is None:continue
  v=direct(op,{**p,**update})
  if v:yield tag,v,tag=='control' or st=='candidate'
def project(roots):
 todo=collections.defaultdict(collections.Counter);stats=collections.Counter()
 for root in roots:
  for p in Path(root).glob('*/done.json'):
   if p.parent.name.endswith('.pending') or json.loads(p.read_text()).get('release')!='p2':continue
   if not json.loads(p.read_text())['counts'].get('asked_provisions'):continue
   for b in pq.ParquetFile(p.parent/'rules.parquet').iter_batches(use_threads=False):
    for r in b.to_pylist():
     if r['kind'] in ('rule','join'):continue
     q=json.loads(r['payload']);read=False
     for mode,gen in [('direct',check),('replay',emit)]:
      for tag,v,outcome in gen(q):
       key=(mode,' '.join(map(str,v)) if type(v)==list else v)
       todo[key][tag,q['op'],int(outcome)]+=1
       if tag=='base':read=True
     stats['base projected' if read else 'base skipped']+=1
 return todo,stats

def verify(roots):
 todo,stats=project(roots)
 for mode,cwd,driver in [('direct','.','direct.sh'),('replay','../formal-bulk','lean.sh')]:
  lines=[l for k,l in todo if k==mode]
  if not lines:continue
  prog=subprocess.run(['bash',driver],cwd=cwd,input='\n'.join(lines)+'\n',text=True,stdout=subprocess.PIPE,check=True,timeout=90)
  replies=prog.stdout.splitlines();assert len(lines)==len(replies)
  count=collections.Counter()
  for line,o in zip(lines,replies):
   for (tag,k,b),n in todo[mode,line].items():
    assert str(b)==o,(mode,line[:150],tag,k,b,o);count[tag+':'+k]+=n
  print(mode,len(lines),'distinct vectors',sum(count.values()),dict(count))
 print(dict(stats))
if __name__=='__main__':verify(sys.argv[1:] or ['run1','linked','run2'])
