"""Reconstruct fixtures, never execute generators. NOT original source addresses."""
from receipts import *
import ast
W=ROOT/'work/waves'
files=dict(test='w02/tests.py',invented='w09/test.py',trial='w08/trial.py',unit='w12/control.py')

def generated(k,b):
 t=ast.parse(b); env={u.targets[0].id:u.value for u in t.body if isinstance(u,ast.Assign) and isinstance(u.targets[0],ast.Name)}
 literal=lambda name:ast.literal_eval(env[name])
 if k=='test':
  loop,=[v for v in ast.walk(t)if isinstance(v,ast.For)and isinstance(v.iter,ast.List)]
  a=ast.literal_eval(loop.iter)+['The financial year 2003/17.','See Regulation (EU) 2003/17.','Repealing Directive 2003/17/EC.']
  def side(neg='False',end='2020-01-01'):
   return f'32003L0017 | Directive 2003/17/EC\nAdopted: 2003-01-13 | In force: {neg} | Ended: {end}'
  for x in a:yield x,side()
  for x in a[:3]:
   yield x.replace('/17/','/117/'),side()
   for y in [side('True'),side(end='2026-12-16'),side(end='—')]:yield x,y
 elif k=='trial':
  for l,s in literal('tests'):
   m=re.search(r'\[(\w+)\] ',s)
   yield s.replace('[','').replace(']',''),None
   yield s[:m.start()]+s[m.end():],None
  for l,s,v,kind in literal('more'):
   token={'wrong':'sections','spelling':'government'}.get(kind,v.split()[0]);i=s.index(' '+token+' ')+1
   yield s,None
   yield s[:i]+v+s[i+len(token):],None
 elif k=='invented':
  u,w,l,a=map(literal,['t','e','loop','a']);y=a.replace('10','20')
  for x in [u,u.replace('subsection (2)','subsection (1)'),u.replace('subsection (2)','subsection (2) of section 5'),l.replace('subsection (3)','subsection (1)')]:yield x,None
  for x,y in [(w,w.replace('shall','shall not')),(w,w),(a,y),(a,y.replace('exactly','at most'))]:
   joined='(1) '+x+'\n(2) '+y;yield joined,joined
 elif k=='unit':
  def case(d):return '§1. Convention on International Civil Aviation, done at Chicago on '+str(d)+' December 1944.'
  for x in [case(7),case(6),case(8),case(7)+' Ratified on 9 December 1944.',*map(ast.literal_eval,env['ctrl'].elts[4:6]),case(7).replace('1944','1945'),case(6).replace('December','November'),case(7)+'\n'+case(8),case(7).replace('7 December','December 6,')]:yield x,literal('ref')
 else:raise Reject('case')

def match(q,pairs):
 dig=lambda ds:tuple(H(t.encode()) if t is not None else None for t in ds)
 keys=['doc','second'];key=tuple(q[d]['sha'] if q[d] else None for d in keys)
 matches=set(ds for ds in pairs if dig(ds)==key)
 need(len(matches)==1,'missing or ambiguous')
 return [dict(file=q[d]['file'],**anchor(q[d],t.encode()))for d,t in zip(keys,matches.pop(),strict=True) if t is not None]

def build():
 programs={};rows={};universe={};recon={}
 for k,file in files.items():
  b=(W/file).read_bytes();programs[k]=dict(file=file,**anchor(dict(sha=H(b),start=0,end=len(b)),b));recon[k]=list(generated(k,b))
 for ps,i,q,_ in targets():
  f=q['doc']['file'];k={'test':'test','invented.txt':'invented','unit/ie':'unit','trial/a':'trial'}.get(f)
  if not k:continue
  need(i not in rows,'duplicate'); m=match(q,recon[k]);rows[i]=dict(source=k,derived=m,register_paths=ps)
  key=tuple(r['sha']for r in m);universe[key]=k
 need(collections.Counter(r['source']for r in rows.values())==dict(test=26,invented=4,trial=7,unit=7),'inventory')
 return dict(programs=programs,rows=rows,distinct_inputs=len(universe))

if __name__=='__main__':
 d=build();s=json.dumps(d,sort_keys=True)+'\n';p=Path('controls15.json')
 if sys.argv[1:]==['write']:p.open('x').write(s)
 else:need(s==p.read_text(),'drift')
 print(len(d['rows']),d['distinct_inputs'])
