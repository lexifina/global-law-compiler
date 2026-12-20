import ast,collections as C, datetime, re, json,hashlib,sys
from pathlib import Path
assert __debug__
def H(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def pins():
 assert H('pre35.sha')=='6ffd17e672011422d3169a3eeb8b1f3351d84e18dc3abf0ba6d187de98a29380'
 for l in open('pre35.sha'):
  h,p=l.split();assert H(p)==h

def dumps(a):return json.dumps(a,sort_keys=True,separators=(',',':'))+'\n'
def valid(y,m,d):
 try:datetime.date(y,m,d);return True
 except ValueError:return False
def check(k,a,b=None,c=None):
 if k=='limit':return a>b,False
 if k=='ages':return (a<=min(a,b))!=(b<=min(a,b)),a>b
 if k=='jump':return any(y>x+1 for x,y in zip(a,a[1:])),a[1]-a[0]>1
 if k=='compare':return a!=b,a[:1]!=b[:1]
 if k=='omission':return any(b[:i]+b[i+1:]==a for i in range(len(b))),len(b)==len(a)+1
 if k in ['duplicate','doubled']:
  rep=any(a[i] in a[:i] for i in range(len(a)));adj=any(x==y for x,y in zip(a,a[1:]));return (rep,adj) if k=='duplicate' else (adj,rep)
 if k=='calendar':return not valid(a,b,c),c>31
 assert k=='gap';l,h=a;assert h>=l
 # First uncovered must be l or follow a right endpoint. Endpoints removed via explicit second domain.
 def miss(l,h):return any(l<=x<=h and all(not lo<=x<=hi for lo,hi in b) for x in [l]+[hi+1 for _,hi in b])
 return miss(l,h),miss(l+1,h-1)
def legacy():
 import pyarrow.parquet as pq
 T=pq.read_table('base.parquet',columns=['family','id','statement'],use_threads=False).to_pylist();f=[r for r in T if r['family']=='tests' and r['id'].split(':')[0] in ('formal/Control.lean','formal/events/Results.lean','formal/validation/Approved.lean')];assert len(f)==177 and hashlib.sha256('\n'.join(sorted(r['id'] for r in f)).encode()).hexdigest()=='918a93fc41540451a3926a7c73803df49917de34886f178b1caea25255a5c39f'
 for r in f:
  if 'Control.lean:' in r['id']:continue
  k,t,s=re.fullmatch(r': verifiedClaim \(([a-z]+)_(?:spec|verified) (.*)\) (false|true)',r['statement']).groups();v=t.replace(' : List Nat','').replace(' : List (List Nat)','');assert re.fullmatch('[0-9, ()\\[\\]]+',v)
  if k in ['limit','ages','calendar']:xs=[int(w.strip('()'))for w in v.split()]
  elif k in ['duplicate','doubled','jump']:xs=[ast.literal_eval(v)]
  else:xs=list(map(ast.literal_eval,v.replace(') [',')@[').split('@')))
  assert check(k,*xs)[0]==(s=='true'),k
  yield r['id'],k,xs,s=='true'

def plants():
 for row,f in enumerate(map(json.loads,open('held14.jsonl'))):
  z=[o['token'] for o in f['spans']]
  if f['type']=='pair':
   x,y=[int(v[:-1])for v in z];assert y==x+1 and z[0][-1]==z[1][-1];q,r=y+1,y+2
   for k,hot in [('ages',[1,2]),('limit',[1])]:
    for i,v in enumerate(([y,y],[x,y] if k=='ages' else [q,y],[y,x] if k=='ages' else [x,y])):yield row,k,i,v,i in hot
   def num(n):return list(map(ord,str(n)))
   for i in range(2):yield row,'compare',i,[num(10*y),num(10*y+i)],i==1
   for i,v in enumerate([[x,y,q,r],[x,y,r],[y,x]]):yield row,'jump',i,[v],i==1
   for i,v in enumerate([[x,y,q],[x,y,x],[x,x,y]]):
    for k in ['duplicate','doubled']:yield row,k,i,[list(map(num,v))],i==2 or (k=='duplicate' and i==1)
   for i,v in enumerate([[x,y,q],[x,q],[q,x],[y,q]]):yield row,'omission',i,[list(map(num,v)),list(map(num,[x,y,q]))],i in [1,3]
   for i,rm in enumerate([None,x,r,y]):yield row,'gap',i,[[x,r],[[v,v]for v in range(x,r+1) if v!=rm]],i!=0
  elif f['type']=='date':
   d,m,y=z[0].split();y=int(y);d=int(d);m='stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia'.split().index(m)+1
   for i,v in enumerate([[y,m,d],[y,0,d],[y,m,0]]):yield row,'calendar',i,v,i!=0
def ident(k,v):return hashlib.sha256(dumps([k,v]).encode()).hexdigest()
def build():
 pins();ids={};ops={};pairs=[]
 for i,k,v,y in legacy():
  assert i not in ids;ids[i]=[k,ident(k,v),y,check(k,*v)[1]]
 for row,k,i,v,y in plants():
  assert check(k,*v)[0]==y and type(y)==bool
  a=ident(k,v);ops[a]=[k,v];pairs.append([row,k,i,a,y,check(k,*v)[1]])
 assert len(ids)==75 and len(pairs)==57*25+56*3
 return ops,[ids,pairs]
if __name__=='__main__':
 ops,key=build();print(len(ops),len(key[1]))
 for p,d in [('ops35.json',ops),('key35.json',key)]:
  if sys.argv[1]=='emit':Path(p+'.new').write_text(dumps(d));Path(p+'.new').rename(p)
  else:assert Path(p).read_text()==dumps(d)
