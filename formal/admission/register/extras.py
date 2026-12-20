from pathlib import Path as P
import ast,z3 as z,json,collections,re,hashlib
assert z.get_version_string()=='4.15.4'
b=P('proofs/register');files=collections.Counter()
def put(f,i,path,label,bindings,formula,expected,reader):
 s=z.Solver();args=bindings+[formula];tags=[z.Bool('row'+str(j)) for j in range(len(args))];s.add([z.Implies(k,v) for k,v in zip(tags,args)])
 q=lambda hs:str(s.check(*hs));r=q(tags);assert r==('sat'if expected else'unsat');w=str(s.model()) if r=='sat'else None;core=list(map(str,s.unsat_core()));drops=[q(tags[:j]+tags[j+1:])for j in range(len(tags))];e=q(tags[-1:]);a=q(tags[:-1]);s.add(z.Not(formula));opp=q(tags[:-1]);assert a=='sat' and opp!=r
 files[f]+=1
 print(json.dumps(dict(family=f,id=str(i),file=path,sha=hashlib.sha256(P(path).read_bytes()).hexdigest(),label=label,formula=z.And(*args).sexpr(),r=r,w=w,core=core,drops=drops,goal=e,erased=e,box=a,opp=opp,reader=reader)),file=o)
o=(b/'extra-waves.jsonl').open('w')
for d in map(json.loads,open('waves/w07/controls.jsonl')):
 for typ in ['held','clean','one_change']:
  vs=d[typ];x=z.IntVector('p',len(vs));fact=[a==b for a,b in zip(x,vs)];ok=len(set(vs))==len(vs);lb=str(d['id'])+':'+typ
  put('w07:next',lb,'waves/w07/replay.py',typ,fact,z.And(x[0]==d['clean'][0],*[y-x==1 for x,y in zip(x,x[1:])]),vs==d['clean'],d)
  put('w07:distinct',lb,'waves/w07/replay.py',typ,fact,z.Distinct(x),ok,d)
p='waves/w01/replay.py';n=z.Int('n')
def parse(t):
 if isinstance(t,ast.BinOp) and isinstance(t.op,ast.Add):return parse(t.left)+parse(t.right)
 if isinstance(t,(ast.List,ast.Tuple)):return [parse(i) for i in t.elts]
 return ast.literal_eval(t)
for i,t,a,b,x,y in parse(next(a for a in ast.parse(P(p).read_text()).body if isinstance(a,ast.Assign) and a.targets[0].id=='rows').value):
 for j,v in enumerate([x,y]):
  f='replay'if i==37 else'equal';put('w01:'+f,str(i)+':'+str(j),p,'max and outside'if i==37 else 'match and difference',[n==v],z.And(n>=1,n<=x)if i==37 else n==x,not j,dict(text=t,a=a,b=b,x=x,y=y))
p='waves/w01/checkparts.py'
for i,parts,n in ast.literal_eval(next(a.iter for a in ast.parse(P(p).read_text()).body if isinstance(a,ast.For))):
 for j,v in enumerate([n,{30:14,46:5}.get(i,n+1)]):
  xs=z.IntVector('p',len(parts));put('w01:sum',str(i)+':'+str(j),p,'parts sum',[x==a for x,a in zip(xs,parts)],z.Sum(xs)==v,not j,dict(parts=parts,n=n))
items=json.load(open('waves/w06/places.json'));x=z.Real('x')
for k in json.load(open('waves/w06/formal/read.json')):
 r=items[k];b,a=r['lower'],r['higher'];
 if r['detail'][0]==None:continue
 l,h=z.RealVal(b['val'][0]),z.RealVal(a['val'][0]);mn=b['t']in('age','vote')or a['low'];put('w06:real',k,'waves/w06/discover.py','point at boundary vs higher',[x==l],z.And(x>=l,x<h)if mn else z.And(x<=l,x>h),True,dict(low=str(l),high=str(h),type=b['t'],minimum=mn))
print(files)
