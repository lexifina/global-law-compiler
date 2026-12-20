# • audit attachment. No credit or release.
import gzip,json,hashlib,re,collections,time,os
from pathlib import Path as P
import z3 as z,cvc5.pythonic as c
if not __debug__:raise SystemExit(2)
base=P('/data/lint');r=P('proofs/register');q=P('proofs/repair');H=lambda b:hashlib.sha256(b).hexdigest();start=time.process_time()
raw=q/'digits.gz';mini=r/'minimal58.gz'
assert H(raw.read_bytes())=='02a6262ec22fcc1a4b3d3235838a88ce469c12467477cbc3f8b198ab5ea000e7'
assert H(mini.read_bytes())=='63efa5e47236633264613b69fbd402a2e3e9f679f11edd4bcd0a9f78048a11d2'
m=json.load(gzip.open(mini));cases={i:m['cases'][h]for i,j,h in m['keys']};out={};memo={};cnt=collections.Counter();seen=set()

def query(l,t,b):
 key=f'{l}:{t}:{b}'
 if key in memo:return key
 assert 0<=l<=b and 0<=t<=b and b>1
 pos=l!=t; core=['left','right','query'];cert={}
 for api,solver in [(z,'z3'),(c,'cvc5')]:
  x,u,v=api.Ints('axis left_number right_number');a=api.And(x>=u,x<=u);d=api.And(x>=v,x<=v)
  # Domain and sort are protocol, not source; value per span reused twice.
  g=api.Or(api.And(a,api.Not(d)),api.And(d,api.Not(a)));A,B=u==l,v==t
  s=api.Solver();s.add(x>=0,x<=b)
  def ask(*fs,want=True):
   s.push();s.add(*fs);ans=str(s.check());cnt[solver]+=1;assert ans==('sat'if want else'unsat'),(key,ans)
   if want:
    model=s.model();w=[model.eval(k,model_completion=True).as_long() for k in [x,u,v]];assert 0<=w[0]<=b
   else:w=None
   s.pop();return w
  witness=ask(A,B,g,want=pos);w0=ask(A,B);assert w0[1:]==[l,t]
  def replay(w):
   n,i,j=w;return (i==n)!=(j==n)
  if pos:
   assert witness[1:]==[l,t] and witness[0]in (l,t) and replay(witness)
  else:
   # query alone feasible, dropping one complete span feasible, with concrete replay.
   p=ask(B,g);h=ask(A,g);q0=ask(g)
   assert p[2]==t and h[1]==l and all(map(replay,[p,h,q0])) and not replay(w0)
   if solver=='z3':
    for name,f in zip(core,[A,B,g]):s.assert_and_track(f,name)
    assert str(s.check())=='unsat' and set(map(str,s.unsat_core()))==set(core)
    cert.update(core=core,drop=dict(left=p,right=h,query=w0),goal=q0)
  cert[solver]=witness
 cert['sign']='sat'if pos else'unsat';memo[key]=cert;return key

def parse(data,i):
 text=data.decode('utf8');runs=list(re.finditer(r'\d+',text));k=runs[i];a=len(text[:k.start()].encode());b=a+len(k[0].encode());return (a,b,int(k[0]),tuple(int(j[0]) for j in runs))
for t in map(json.loads,gzip.open(raw)):
 i=t['id'];assert i not in out and len(t['sides'])==2;v=[s['original']for s in t['sides']];l,y=v;changes={};labels={}
 def bound(a,b):return max(a,b)+2+(a==b)
 b=bound(*v);assert t['domain']==[0,b] and t['different']==(l!=y)
 k=query(l,y,b);orig=cases[i];assert memo[k]['sign']==orig['result']
 if l==y:assert orig['core']==['a0_from','a0_to','b0_from','b0_to','test']
 assert t['sides'][0]['sha']!=t['sides'][1]['sha']
 for j,s in enumerate(t['sides']):
  assert s['file'].startswith('corpora/')and '..' not in s['file'];data=(base/s['file']).read_bytes();assert H(data)==s['sha']
  a,e,n,nums=parse(data,s['index']);assert n==v[j]==s['second']and a==s['start']and e==s['end']and H(data[a:e])==s['span']
  name=['left','right'][j];labels[name]=f"sha256:{s['sha']}:{a}:{e}";seen.add(labels[name]);edits={}
  # Flip agreement with a single decimal run, then independent representation-only edit.
  for what,token in [('flip',str(v[1-j]if l!=y else n+1).encode()),('zero',b'0'+data[a:e])]:
   new=data[:a]+token+data[e:];m0,m1,num2,nums2=parse(new,s['index']);assert new!=data and m0==a and m1==a+len(token)
   diff=[n0 for n0,(f,g)in enumerate(zip(nums,nums2,strict=True))if f!=g];assert diff==([s['index']]if what=='flip'else[])
   w=list(v);w[j]=num2;newk=query(*w,bound(*w));frozen=query(*w,b);assert (memo[newk]['sign']!=orig['result'])==(what=='flip');assert memo[frozen]['sign']==memo[newk]['sign']
   edits[what]=[newk,frozen,H(new)];cnt[what]+=1
  changes[name]=edits
 out[i]=dict(source=labels,base=k,edit=changes);cnt[orig['result']]+=1
assert len(out)==3181;cnt.update(cases=len(out),unique_spans=len(seen),unique_queries=len(memo));print(cnt, round(time.process_time()-start,2))
path=r/'clauses61.gz';tmp=path.with_suffix('.new')
with gzip.GzipFile(str(tmp),'wb',mtime=0)as g:g.write(json.dumps(dict(stats=cnt,proof=memo,cases=out),separators=(',',':')).encode())
assert json.load(gzip.open(tmp))['cases']==out;os.replace(tmp,path);print(H(path.read_bytes()))
