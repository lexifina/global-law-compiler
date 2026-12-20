"""V3 frozen formula records plus the rest of each queried background.
No tree access for replay. Only --seal requires original trees in asked3/.
"""
from reviewv3 import saved,reconstructed,Counter,dump,gzip,sys
from solve import *
import copy

extra='background.jsonl.gz'

def sha(z):return digest(json.dumps(z,sort_keys=True,separators=(',',':')))

def restore(z,x):
 assert sha(z)==x['proof_sha256']
 b={**x['rest'],**z['component']};assert len(b)==len(x['rest'])+len(z['component'])
 a={**x['atoms'],**z['atoms']};assert len(a)==len(x['atoms'])+len(z['atoms'])
 return dict(program=dict(atoms=a,background=[b[str(i)] for i in range(len(b))]),background=z['background'],questions=z['answers'])

def seal():
 with gzip.open(extra,'xt') as f:
  for z,(i,d,p,r) in zip(saved(),reconstructed(),strict=True):
   a=d['program']['atoms'];b=d['program']['background'];rest={str(j):v for j,v in enumerate(b) if str(j) not in z['component']}
   keys={t for _,v,_ in rest.values() for t in leaves(v)}-z['atoms'].keys()
   x=dict(proof_sha256=sha(z),rest=rest,atoms={k:a[k] for k in sorted(keys)})
   t=restore(z,x);assert t['program']['background']==b and all(a[k]==v for k,v in t['program']['atoms'].items())
   assert d['background']==t['background'] and d['questions']==t['questions']
   f.write(dump(x)+'\n')
  assert i==104

def records():
 with gzip.open(extra,'rt') as f:
  for i,(z,x) in enumerate(zip(saved(),map(json.loads,f),strict=True)):
   yield i,z,restore(z,x)
  assert i==104

def hydrate(d):
 p=Program({'pp':[]});p.bg=d['program']['background']
 for k,x in d['program']['atoms'].items():
  a=Atom(**x);a.source=Span(**a.source)
  if a.var:a.var=Var(**a.var)
  if isinstance(a.value,dict):
   v=a.value
   if 'terms'in v:a.value=Linear(tuple((w,Var(**u)) for w,u in v['terms']),v['constant'])
   else:a.value=Var(**v)
  p.atoms[k]=a
 assert json.loads(dump(p.atoms))==d['program']['atoms']
 return p

def replay():
 n=0;c=Counter()
 for i,z,d in records():
  p=hydrate(d);e=Engine(p);bg=[f for l,f,o in p.bg]
  def check(r,js,ts):
   b=e.check(js,ts);s=b['result'];assert s==r['result'] and s in ['sat','unsat']
   assert cvc_check(p,[bg[j]for j in js]+[f for l,f in ts])==s;c[s]+=1
  check(d['background'],e.all,[])
  for r in d['questions']:
   n+=1;q=Ask(**r['question']);js=e.component(q);assert list(js)==r['background_indices']
   check(r['slice'],js,[]);check(r['positive'],js,q.test);check(r['negative'],js,[('negative',NOT(q.f))])
   for j,l in enumerate(q.remove):check(r[f'without_definition{j}'],tuple(t for t in js if p.bg[t][0]!=l),q.test)
   for k,v in [('contrast',q.contrast),('live',q.controls)]:
    for j,t in enumerate(v):check(r[k+str(j)],js,[t])
 print(i+1,n,c);assert n==168 and c=={'sat':1302,'unsat':10}

if __name__=='__main__':
 if sys.argv[1:]==['--seal']:seal()
 elif sys.argv[1:]==['--lean']:
  for i,z,d in records():print(dump(d))
 elif not sys.argv[1:]:replay()
 else:raise SystemExit('expected no options or --lean (JSONL)')
