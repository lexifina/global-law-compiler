"""Read shared checks only, not prior cases."""
import ast,hashlib,json,re,itertools
from pathlib import Path as P
assert __debug__
def H(b):return hashlib.sha256(b).hexdigest()
def enc(o):return json.dumps(o,separators=(',',':'),sort_keys=True)
def data(f):return json.loads(P(f).read_bytes())
def lines(f):return [json.loads(b) for b in P(f).read_bytes().splitlines()]
def pin(f,h):
 b=P(f).read_bytes();assert H(b)==h,f;return b
old=P('../../z3-kit-circle-mixed-620aacac9972/validation-v1')
paths={p:h for h,p in (s.split() for s in pin(old/'SHA256SUMS','733821da5a3571dc3dc8f7e9c035aaa331bc1fbe0be02e5c9b7863cab41cb238').decode().splitlines())}
def prior(f):return pin(old/f,paths[f])
plain=prior('../../tools/plain_circle_a1.py')
assert plain==P('../../tools/plain_circle_a1.py').read_bytes()
program={'__name__':'plain_module'};exec(compile(plain,'plain_circle_a1.py','exec'),program)
# Load only specified reusable functions, without running an old group's entrypoint.
def functions(file,names,env):
 tree=ast.parse(prior(file));tree.body=[f for f in tree.body if isinstance(f,ast.FunctionDef) and f.name in names]
 assert {f.name for f in tree.body}==set(names)
 exec(compile(tree,file,'exec'),env);return env

def general():
 gen=prior('general.py');assert paths['../../tools/plain_circle_a1.py'].encode() in gen
 script=prior('induction.smt2');result=prior('induction.out').decode()
 assert re.findall(rb'^; (.+)',script,re.M)==[b'background',b'program',b'twin',b'no_first',b'ignore_flip']
 verdicts=re.findall('^(?:un)?sat$',result,re.M);assert verdicts==['sat','unsat','unsat','sat','sat']
 vals=functions('validate.py',['replay'],dict(result=result,itertools=itertools,re=re))['replay']()
 # Direct executable cross-check, independent of cached solver statuses.
 assert program['compute'](())==((0,1),(0,1))
 tests=0
 for d,o,y,n,inv in itertools.product(range(4),range(4),range(4),range(4),(0,3)):
  step=(y,n,inv);out=program['advance']((d,o),step)
  assert out==program['advance']((d,o),(y,n&~y,inv))
  for x,b in itertools.product(range(2),repeat=2):
   bit=lambda num:(num>>x)&1
   incoming=(bit(d)&b)^bit(o)
   ref=1 if bit(y) else 0 if bit(n) else incoming^bit(inv)
   assert (bit(out[0])&b)^bit(out[1])==ref
   assert (b in program['points'](out)[x])==(b==ref);tests+=1
 return dict(verdicts=verdicts,models=vals,checks=tests,pins={p:paths[p] for p in ['general.py','induction.smt2','induction.out','../../tools/plain_circle_a1.py','validate.py','cards.py','cores.json']})

def core_maps(plan):
 k=['lower','upper','no0_0_from','no0_0_to','yes0_0_from','yes0_0_to']
 env=dict(keys=k,product=itertools.product,combinations=itertools.combinations)
 base=functions('cards.py',['cores'],env)['cores']()
 assert base==json.loads(prior('cores.json'))['d817f333524b3ce3de7b1b18fe11ac048ed4d6e4d2b338c2ce614b7bce5e31d6']
 maps={}
 for m in lines('../manifest.jsonl'):
  key=m['variants']['original'];st=plan[key]['steps']
  if m['global_results']['original']=='sat':continue
  j=len(st)-1
  assert j in (0,1) and st[j]==dict(yes=[[1,1]],no=[[0,0]],otherwise='copy')
  assert all(a==dict(yes=[],no=[],otherwise='copy') for a in st[:j])
  renamed=[s.replace('0_0',f'{j}_0') for s in k];assert set(renamed)<=m['free'].keys()
  for core in base:
   for drop,(x,a,b,c,d) in core.items():
    assert a<=b and c<=d and not (a<=x<=b or c<=x<=d)
    facts=dict(zip(k,[x>=0,x<=1,a==0,b==0,c==1,d==1]))
    assert {s for s in core if not facts[s]}=={drop}
  maps[key]=[{renamed[k.index(s)]:w for s,w in core.items()} for core in base]
 assert len(maps)==1
 return maps
if __name__=='__main__':print(enc(dict(induction=general(),cores=core_maps(data('../plan.json')))))
