# cd work; after program emits popcert JSON lines. Compare to stored SMT, no producer imports.
import hashlib,json,re,z3,copy,sys
from pathlib import Path as P
b=P('proofs/register');h=lambda x:hashlib.sha256(x.encode()).hexdigest();fixtures=[]
certs=[json.loads(s) for s in (b/'pc48.jsonl').read_text().splitlines()];assert len(certs)==2
for i,x in enumerate(certs):
 p=(json.load(open('compose/p.test')) if not i else json.load(open('compose/switch.json'))[1])['projection'];c=p['steps']['core'];src=p['header']+''.join('(assert '+p['assertions'][s]+')\n'for s in c['terms']);assert h(src)==c['sha256']==x['core']
 names=re.findall(r'declare-fun (\w+) \(\) Int',src);v=list(map(z3.Int,names));assert len(set(names))==len(names)
 def leaves(z):
  if z3.is_and(z):
   for t in z.children():yield from leaves(t)
  elif z3.is_or(z):
   a,=[t for t in z.children() if not z3.is_false(t)];yield from leaves(a)
  else:yield z
 def val(row):return row[0]+sum(m*v[j]for j,m in row[1])
 # independent paired semantics check (equality becomes two adjacent rows)
 j=0
 for t,y in zip(c['terms'],z3.parse_smt2_string(src),strict=True):
  for z in leaves(y):
   n=1+int(z3.is_eq(z));assert x['labels'][j:j+n]==[t]*n
   s=z3.Solver();s.set(timeout=1500);s.add(z!=z3.And([val(r)<=0 for r in x['inputs'][j:j+n]]));assert s.check()==z3.unsat;j+=n
 assert j==len(x['inputs'])
 def sumw(xs,w):
  assert all(0<=j<len(xs)and m>0 for j,m in w);return sum(xs[j]*m for j,m in w)
 def const(e):return z3.simplify(e,som=True).as_long()
 xs=list(map(val,x['inputs']));cnt=0
 for claim,(cuts,last)in x['derivations']:
  r=val(claim);a=xs+[1-r]
  for t,(d,w) in cuts:
   y=val(t);assert d>=1 and const(sumw(a,w)-d*y)>=1-d;cnt+=1;a.append(y)
  assert const(sumw(a,last))>=1;xs.append(r)
 m=const(sumw(xs,x['final']));assert m>=1
 print(i,x['core'],j,'rows',cnt,'cuts',m,'margin')
 def add(tag,ok,mut=None):
  y=copy.deepcopy(x)
  if mut:mut(y)
  fixtures.append((tag,ok,y))
 add('original',1);add('swap',1,lambda y:y.update(core=certs[1-i]['core']));add('blanklabels',1,lambda y:y.pop('labels'));add('corestr',1,lambda y:y.update(core='OTHER'))
 add('empty',0,lambda y:y.update(inputs=[]));add('striphints',0,lambda y:y.update(final=[]));add('outofrange',0,lambda y:y['final'].append([10**9,1]));add('badsign',0,lambda y:y['final'].append([0,-1]));add('shift',0,lambda y:y.update(inputs=y['inputs'][::-1]));add('relax',0,lambda y:y.update(inputs=[[-10**9,r] for _,r in y['inputs']]))
 for j in range(len(x['derivations'])):
  for d in [0,1]:add('wrongdiv',0,lambda y:y['derivations'][j][1][0][0][1].__setitem__(0,d))
  add('wrongbound',0,lambda y:y['derivations'][j][0].__setitem__(0,10**6))
# d x - k<=0; -x+1<=0; try cut x<=0. sat for k>=d. extra local opposite x>=1.
for d in (1,2,99,10**22):
 for k in (-1,d-1,d,d+1):
  r=[0,[[0,1]]];fixtures.append(('limit',int(k<d),dict(core='control',inputs=[[-k,[[0,d]]],[1,[[0,-1]]]],derivations=[[r,[[[r,[d,[[0,1]]]]],[[2,1],[3,1]]]]],final=[[1,1],[2,1]])))
if 'read' not in sys.argv:(b/'pc48.in').write_text(''.join(json.dumps(x)+'\n'for _,_,x in fixtures))
else:
 from collections import Counter
 lines=[l for l in (b/'pc48.out').read_text().splitlines() if l.startswith(('CLOSED','UNVERIFIED'))];print(len(lines),Counter(l.split()[0] for l in lines));bad=[]
 for j,((tag,ok,x),s) in enumerate(zip(fixtures,lines,strict=True)):
  if ok!=s.startswith('CLOSED'):bad.append([j,tag,ok,s])
 print('mismatch',bad);print(lines[:4]);assert not bad
